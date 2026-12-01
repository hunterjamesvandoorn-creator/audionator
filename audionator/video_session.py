from __future__ import annotations

import threading
import time
from collections import deque
from pathlib import Path
from typing import Any

from audionator.receiver import AudioReceiver

AUTO = "auto"
INIT_INDEX = -1
MANIFEST_TIMEOUT = 1800.0
SEGMENT_TIMEOUT = 60.0
LOSS_LIMIT = 0.05
# Packet loss above 5% makes the network connection look unhealthy.
SMOOTHING = 0.5
# Throughput uses a 50/50 average between the newest sample and the previous average.
UPGRADE_STREAK = 3
# The quality may increase after three good segments in a row.
UPGRADE_HEADROOM = 1.25
# Before upgrading, the measured speed must be at least 25% above the next level's bitrate.
START_LEVEL_INDEX = 0
# The quality policy starts at the first level, which is the highest-quality level.
TRAFFIC_WINDOW_SECONDS = 3.0
BUFFER_LOW_SECONDS = 8.0
# Fewer than 8 seconds of buffered video is considered a low buffer.
FIT_FRACTION = 0.8
# Choose a quality that uses no more than 80% of the measured throughput.
SIMULATED_LINK_BPS = 10_000_000
MAX_CONGESTION_PERCENT = 95
SUMMARY_KEYS = (
    "codecs",
    "segment_seconds",
    "segment_count",
    "last_segment_seconds",
    "duration",
    "levels",
)


def validate_congestion(percent: Any) -> int:
    if type(percent) is not int or not 0 <= percent <= MAX_CONGESTION_PERCENT:
        raise ValueError(f"Congestion must be a whole number from 0 to {MAX_CONGESTION_PERCENT}.")
    return percent


class QualityPolicy:
    """Chooses a video quality from throughput, packet loss, and buffer size.

    The quality levels are stored from highest quality to lowest quality.
    The current index starts at the highest quality and normally moves toward
    lower-quality levels when the network is struggling.
    """

    def __init__(self, levels: list[dict[str, Any]]) -> None:
        if not levels:
            raise ValueError("The video has no quality levels.")
        self.levels = [dict(level) for level in levels]
        self.mode = AUTO
        self.current = min(START_LEVEL_INDEX, len(self.levels) - 1)
        self.throughput: float | None = None
        self._good_streak = 0

    @property
    def level_id(self) -> str:
        return str(self.levels[self.current]["id"])

    def set_mode(self, mode: str) -> None:
        self._good_streak = 0
        if mode == AUTO:
            self.mode = AUTO
            return
        for index, level in enumerate(self.levels):
            if level["id"] == mode:
                self.mode = mode
                self.current = index
                return
        raise ValueError("Unknown video quality.")

    def _fit_index(self) -> int:
        """Best level whose bitrate fits the measured throughput, or the lowest level if none does."""
        budget = (self.throughput or 0) * FIT_FRACTION
        for index, level in enumerate(self.levels):
            if level["bandwidth"] <= budget:
                return index
        return len(self.levels) - 1

    def record(
        self,
        received_bytes: int,
        seconds: float,
        loss_ratio: float,
        buffered_seconds: float | None = None,
    ) -> None:
        """Update the network measurements and possibly change the next video quality.

        A completed segment provides two main measurements:
        - throughput is the transferred bytes multiplied by 8 and divided by transfer time;
        - loss_ratio is missed UDP packets divided by all UDP packets used for the segment.

        A 720p-to-360p example: if 1,500,000 bytes arrive in 1.5 seconds,
        throughput is about 8 Mbps. The result is smoothed with the previous
        throughput by giving both values 50% weight.

        Auto mode lowers quality immediately when throughput is below the current
        bitrate or packet loss is above 5%. If less than 8 seconds are buffered,
        it may also skip directly to a quality that fits the measured speed.

        Quality increases only after 3 good segments in a row, and only when the
        measured throughput is at least 25% above the next level's bitrate.

        5% packet-loss threshold
        50/50 throughput smoothing
        8-second low-buffer threshold
        80% throughput fitting rule
        3-good-segment upgrade streak
        25% upgrade headroom
        """
        # Calculate this segment's download speed in bits per second.
        sample = received_bytes * 8 / max(seconds, 1e-3)

        # Smooth throughput so one unusually fast or slow segment does not change
        # the quality too quickly. Each new average is 50% old and 50% new.
        if self.throughput is None:
            self.throughput = sample
        else:
            self.throughput = SMOOTHING * sample + (1 - SMOOTHING) * self.throughput

        # Manual quality mode always keeps the selected level fixed.
        if self.mode != AUTO:
            return

        # The network is struggling if the current level needs more speed than it
        # received, or if more than 5% of packets for the segment were lost.
        struggling = (
            self.throughput < self.levels[self.current]["bandwidth"] or loss_ratio > LOSS_LIMIT
        )
        if struggling:
            # A failure resets the streak needed for a later quality increase.
            self._good_streak = 0

            # Normally move down exactly one level. The index numbers increase
            # as quality gets lower, with 0 being the highest quality.
            step = self.current + 1

            # With fewer than 8 seconds buffered, jump to the lowest level that
            # fits 80% of the measured throughput instead of moving down slowly.
            if buffered_seconds is not None and buffered_seconds < BUFFER_LOW_SECONDS:
                step = max(step, self._fit_index())

            self.current = min(step, len(self.levels) - 1)
            return

        # Three healthy segments are required before the quality can increase.
        self._good_streak += 1
        if self.current > 0 and self._good_streak >= UPGRADE_STREAK:
            higher = self.levels[self.current - 1]["bandwidth"]

            # Upgrade only if measured throughput has 25% extra room above the
            # next, better-quality level's bitrate.
            if self.throughput > higher * UPGRADE_HEADROOM:
                self.current -= 1
                self._good_streak = 0


class AdaptiveVideoSession:
    """Fetches a video's renditions segment by segment over one connected receiver."""

    def __init__(self, receiver: AudioReceiver, name: str) -> None:
        self.receiver = receiver
        self.name = name
        self._lock = threading.Lock()
        self._status = "preparing"
        self._message = "Preparing the video on the server..."
        self._summary: dict[str, Any] | None = None
        self._policy: QualityPolicy | None = None
        self._traffic: deque[tuple[float, int]] = deque()
        self._congestion_percent = 0
        self._closed = False

    def start(self) -> None:
        threading.Thread(target=self._load_manifest, daemon=True).start()

    def _load_manifest(self) -> None:
        try:
            response = self.receiver.request_manifest(self.name, MANIFEST_TIMEOUT)
            summary = {key: response[key] for key in SUMMARY_KEYS}
            policy = QualityPolicy(summary["levels"])
        except KeyError:
            self._set_error("The server returned incomplete video details.")
            return
        except Exception as error:
            self._set_error(str(error) or "The video could not be prepared.")
            return
        with self._lock:
            if self._closed:
                return
            self._summary = summary
            self._policy = policy
            self._status = "ready"
            self._message = ""

    def _set_error(self, message: str) -> None:
        with self._lock:
            if self._closed:
                return
            self._status = "error"
            self._message = message

    def _ready_locked(self) -> tuple[dict[str, Any], QualityPolicy]:
        if self._status != "ready" or self._summary is None or self._policy is None:
            raise RuntimeError(self._message or "The video is still being prepared.")
        return self._summary, self._policy

    def fetch_segment(self, index: int, buffered_seconds: float | None = None) -> tuple[str, bytes]:
        """Download media segment `index` at the policy's current level. Returns (level_id, bytes)."""
        with self._lock:
            summary, policy = self._ready_locked()
            if not 0 <= index < int(summary["segment_count"]):
                raise ValueError("That video segment does not exist.")
            level_id = policy.level_id

        before_missed, before_packets = self.receiver.loss_counts()
        started = time.monotonic()
        data = self._fetch(level_id, index)
        seconds = self._pace(len(data), time.monotonic() - started)
        after_missed, after_packets = self.receiver.loss_counts()

        packets = after_packets - before_packets
        missed = after_missed - before_missed
        loss_ratio = missed / packets if packets > 0 else 0.0
        with self._lock:
            if self._policy is not None:
                self._policy.record(len(data), seconds, loss_ratio, buffered_seconds)
        return level_id, data

    def _pace(self, byte_count: int, elapsed: float) -> float:
        """Hold a segment back so it arrives no faster than the simulated link share allows."""
        with self._lock:
            percent = self._congestion_percent
        if percent == 0:
            return elapsed
        share_bps = SIMULATED_LINK_BPS * (100 - percent) / 100
        required = byte_count * 8 / share_bps
        if required > elapsed:
            time.sleep(required - elapsed)
            return required
        return elapsed

    def set_congestion(self, percent: int) -> None:
        """Limit video to a share of the simulated link. Developer tool only; sends no extra traffic."""
        value = validate_congestion(percent)
        with self._lock:
            self._congestion_percent = value

    def fetch_init(self, level_id: str) -> bytes:
        """Download the initialization segment for one level."""
        with self._lock:
            _, policy = self._ready_locked()
            if level_id not in {level["id"] for level in policy.levels}:
                raise ValueError("Unknown video quality.")
        return self._fetch(level_id, INIT_INDEX)

    def _fetch(self, level_id: str, index: int) -> bytes:
        transfer_id = self.receiver.request_segment(self.name, level_id, index)
        try:
            snapshot = self.receiver.wait_for_transfer_complete(transfer_id, SEGMENT_TIMEOUT)
            if snapshot is None:
                raise TimeoutError("The video segment did not arrive in time.")
            if snapshot.error:
                raise RuntimeError(snapshot.error)
            if snapshot.path is None:
                raise RuntimeError("The video segment is missing.")
            data = Path(snapshot.path).read_bytes()
        finally:
            self.receiver.release_transfer(transfer_id)
        self._record_traffic(len(data))
        return data

    def set_quality(self, mode: str) -> None:
        with self._lock:
            _, policy = self._ready_locked()
            policy.set_mode(mode)

    def _record_traffic(self, byte_count: int) -> None:
        now = time.monotonic()
        with self._lock:
            self._traffic.append((now, byte_count))
            self._trim_traffic(now)

    def _trim_traffic(self, now: float) -> None:
        while self._traffic and now - self._traffic[0][0] > TRAFFIC_WINDOW_SECONDS:
            self._traffic.popleft()

    def _traffic_bps_locked(self, now: float) -> int:
        self._trim_traffic(now)
        total = sum(byte_count for _, byte_count in self._traffic)
        return round(total * 8 / TRAFFIC_WINDOW_SECONDS)

    def describe(self) -> dict[str, Any]:
        now = time.monotonic()
        with self._lock:
            info: dict[str, Any] = {
                "name": self.name,
                "status": self._status,
                "message": self._message,
                "traffic_bps": self._traffic_bps_locked(now),
            }
            if self._summary is not None and self._policy is not None:
                info.update(self._summary)
                info["mode"] = self._policy.mode
                info["level"] = self._policy.level_id
                info["throughput_bps"] = round(self._policy.throughput or 0)
            return info

    def close(self) -> None:
        with self._lock:
            self._closed = True
            self._status = "closed"
        self.receiver.close()
