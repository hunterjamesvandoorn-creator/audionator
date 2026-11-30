from __future__ import annotations

# Required for SEEK_SET, SEEK_CUR, and SEEK_END seek modes.
import os
# Protocol lets this module accept any transfer source that provides the required
# wait method without introducing a concrete dependency on AudioReceiver.
from typing import Protocol

# TransferSnapshot carries the downloaded file path and current transfer state.
from audionator.receiver import TransferSnapshot

# A read waits up to 30 seconds for at least the next requested byte to arrive.
# Retried reads handle a brief window where the partial file is renamed to a
# final MP3 path while this streaming reader already has a snapshot.
STREAM_WAIT_SECONDS = 30.0
MAX_READ_ATTEMPTS = 3


class TransferSource(Protocol):
    """Minimum interface required from the download receiver."""

    def wait_for_transfer_bytes(
        self, transfer_id: bytes, minimum_bytes: int, timeout: float | None = None
    ) -> TransferSnapshot | None: ...


class StreamingAudioFile:
    """File-like, read-only view of an MP3 that may still be downloading.

    Reads block until the requested bytes have been received. A read that
    returns b"" means the track ended, the transfer failed, or no data
    arrived within STREAM_WAIT_SECONDS.
    """

    def __init__(self, source: TransferSource, transfer_id: bytes, size: int) -> None:
        # self._source -> Store the receiver used to wait for downloaded data.
        # self._transfer_id -> Identify this stream's specific transfer within the receiver.
        # self._size -> Keep the expected total MP3 size supplied by the transfer metadata.
        # self._position -> Track the next unread byte, matching normal file cursor behavior.
        self._source = source
        self._transfer_id = transfer_id
        self._size = size
        self._position = 0

    @property
    def size(self) -> int:
        """Return the complete track size reported when the download began."""
        return self._size

    def read(self, size: int | None = -1) -> bytes:
        # Stop immediately once the logical end of the known track is reached.
        remaining = self._size - self._position
        if remaining <= 0:
            return b""

        # A negative or omitted size reads to the track end; a positive size
        # reads at most that many bytes and never exceeds the expected size.
        wanted = remaining if size is None or size < 0 else min(size, remaining)

        # Retrying also covers the short rename race between .part and final MP3.
        for _ in range(MAX_READ_ATTEMPTS):
            # Wait for at least one byte at or after the current cursor position.
            snapshot = self._source.wait_for_transfer_bytes(
                self._transfer_id, self._position + 1, timeout=STREAM_WAIT_SECONDS
            )
            # A missing snapshot, receiver error, or missing path ends this read.
            if snapshot is None or snapshot.error or snapshot.path is None:
                return b""

            # Never expose more than the transfer metadata says belongs to this track.
            available = min(snapshot.available_bytes, self._size)
            try:
                # Open per read and close immediately so the receiver can safely
                # rename the partial file or replace it with the final MP3 path.
                with snapshot.path.open("rb") as source:
                    source.seek(self._position) # Start reading exactly at the logical stream cursor.

                    # Read only currently available bytes and never the caller's
                    # full requested range if it extends beyond the download.
                    data = source.read(min(wanted, available - self._position))
            except (FileNotFoundError, PermissionError):
                continue

            # Advance the cursor by the number of bytes actually delivered.
            self._position += len(data)
            return data

        # Give up after the bounded rename/read retry window.
        return b""

    # SEEK_SET interprets offset relative to the beginning of the track.
    # SEEK_CUR interprets offset relative to the current cursor position.
    # SEEK_END interprets offset relative to the expected total track size.
    def seek(self, offset: int, whence: int = os.SEEK_SET) -> int: 
        if whence == os.SEEK_SET:
            target = offset

        elif whence == os.SEEK_CUR:
            target = self._position + offset

        elif whence == os.SEEK_END:
            target = self._size + offset

        else: # Reject seek modes other than the standard three os.SEEK constants.
            raise ValueError(f"Invalid whence: {whence}")

        # This read-only stream cannot seek before byte zero.
        if target < 0:
            raise ValueError("Cannot seek before the start of the track.")

        # Store and return the new absolute cursor position.
        self._position = target
        return target

    def tell(self) -> int:
        """Return the current absolute read cursor position."""
        return self._position

    def readable(self) -> bool:
        """Report that read operations are supported."""
        return True

    def seekable(self) -> bool:
        """Report that seek and tell operations are supported."""
        return True

    def close(self) -> None:
        # No file handle or stream resource is retained between reads, so there
        # is nothing to close; ownership of the downloaded file stays with the
        # receiver.
        pass
