from __future__ import annotations

import json
import struct
import time
from typing import Any


# ADN3 identifies Audionator packets and helps reject unrelated UDP traffic.
MAGIC = b"ADN3"
# The 1200-byte limit keeps one packet small enough for typical LAN networks.
HEADER = struct.Struct("!4sB16sIQ")
MAX_DATAGRAM_SIZE = 1200
# One chunk is 1200 bytes minus the protocol header, usually 1172 bytes.
CHUNK_SIZE = MAX_DATAGRAM_SIZE - HEADER.size
# The sender keeps at most 32 unacknowledged chunks in flight.
WINDOW_SIZE = 32

# The server and client use these values to identify packet purposes.
CONTROL = 1
DATA = 2
ACK = 3
FIN = 4
CONTROL_ACK = 5
HEARTBEAT = 6
HEARTBEAT_ACK = 7
FINAL_ACK_SEQUENCE = 0xFFFFFFFF

# Reliable control messages retry every 0.35 seconds, up to 30 times.
CONTROL_RETRY_INTERVAL = 0.35
CONTROL_MAX_RETRIES = 30
# Heartbeats are sent every second and a connection is lost after 5 seconds
# without a matching heartbeat acknowledgement.
HEARTBEAT_INTERVAL = 1.0
HEARTBEAT_TIMEOUT = 5.0


def pack_message(
    kind: int,
    transfer_id: bytes = bytes(16),
    sequence: int = 0,
    payload: bytes = b"",
    timestamp_us: int | None = None,
) -> bytes:
    """Build one Audionator UDP packet with a fixed header and JSON or media payload."""
    if len(transfer_id) != 16:
        raise ValueError("Transfer IDs must be exactly 16 bytes.")
    if not 0 <= sequence <= FINAL_ACK_SEQUENCE:
        raise ValueError("Sequence number is outside the supported range.")

    # Timestamps use wall-clock microseconds for heartbeat timing and diagnostics.
    if timestamp_us is None:
        timestamp_us = time.time_ns() // 1000
    if not 0 <= timestamp_us < 2**64:
        raise ValueError("Timestamp is outside the supported range.")
    return HEADER.pack(MAGIC, kind, transfer_id, sequence, timestamp_us) + payload


def unpack_message(packet: bytes) -> tuple[int, bytes, int, int, bytes]:
    """Validate and read the fixed header plus any payload from a received packet."""
    if len(packet) < HEADER.size:
        raise ValueError("Packet is shorter than the protocol header.")
    magic, kind, transfer_id, sequence, timestamp_us = HEADER.unpack_from(packet)
    if magic != MAGIC:
        raise ValueError("Packet has an unknown protocol signature.")
    if kind not in {CONTROL, DATA, ACK, FIN, CONTROL_ACK, HEARTBEAT, HEARTBEAT_ACK}:
        raise ValueError("Packet has an unknown message type.")
    return kind, transfer_id, sequence, timestamp_us, packet[HEADER.size:]


def encode_control(message: dict[str, Any]) -> bytes:
    """Convert a control dictionary into compact JSON for a UDP payload."""
    return json.dumps(message, separators=(",", ":")).encode("utf-8")


def decode_control(payload: bytes) -> dict[str, Any]:
    """Read and validate a JSON control payload received over UDP."""
    message = json.loads(payload.decode("utf-8"))
    if not isinstance(message, dict):
        raise ValueError("Control message must be a JSON object.")
    return message
