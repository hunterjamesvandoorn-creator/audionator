from __future__ import annotations

# Thread safety keeps byte counts and samples accurate during concurrent downloads.
import threading
# Monotonic time keeps measurements reliable even if the system clock changes.
import time
from collections import deque
from collections.abc import Callable

# Record at most one cumulative download total each second.
SAMPLE_INTERVAL_SECONDS = 1.0
# Keep enough history for an hour of download graph data.
RETAIN_SECONDS = 3600.0


class DownloadMeter:
    """Counts received bytes and keeps cumulative totals for the download graph."""

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        # Use the supplied clock in tests or the system monotonic clock in the app.
        self._clock = clock
        # Protect the total and sample history from simultaneous reader and writer access.
        self._lock = threading.Lock()
        # Track all bytes received since the meter was created.
        self._total = 0
        # Store timestamp and cumulative-byte pairs from newest to oldest only logically.
        self._samples: deque[tuple[float, int]] = deque()

    def add(self, byte_count: int) -> None:
        """Add newly received bytes to the cumulative download total."""
        with self._lock:
            self._total += byte_count

    def sample(self) -> None:
        """Record the current cumulative total once per sampling interval."""
        now = self._clock()
        with self._lock:
            # The latest sample is recent enough, so avoid adding a duplicate.
            if self._samples and now - self._samples[-1][0] < SAMPLE_INTERVAL_SECONDS:
                return
            # Save the timestamp together with the cumulative received-byte count.
            self._samples.append((now, self._total))
            # Remove old samples beyond the hour-long retention window.
            while now - self._samples[0][0] > RETAIN_SECONDS:
                self._samples.popleft()

    def history(self, window_seconds: float) -> list[tuple[float, float]]:
        """Return (seconds_ago, megabits_per_second) pairs inside the window, oldest first."""
        # Snapshots are taken relative to this moment so the graph moves naturally.
        now = self._clock()
        with self._lock:
            # Copy the sample list before calculating so later receiver updates cannot interfere.
            samples = list(self._samples)
        points: list[tuple[float, float]] = []
        # Compare each pair of adjacent samples to estimate throughput in that interval.
        for (previous_time, previous_total), (sample_time, total) in zip(samples, samples[1:]):
            # Skip intervals whose end point falls outside the requested display window.
            if now - sample_time > window_seconds:
                continue
            # Convert the byte difference to megabits and divide by elapsed seconds.
            megabits = (total - previous_total) * 8 / 1_000_000
            points.append((round(now - sample_time, 1), round(megabits / (sample_time - previous_time), 3)))
        return points
