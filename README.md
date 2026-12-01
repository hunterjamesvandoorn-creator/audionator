# Audionator

<div align="center">

<img src="assets/audionator-icon.png" alt="Audionator" width="112">

### Shared music and video over a local network

![Windows](https://img.shields.io/badge/platform-Windows-7b2ff7?style=for-the-badge&logo=windows&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-7b2ff7?style=for-the-badge&logo=python&logoColor=white)
![Transport](https://img.shields.io/badge/UDP-9d4edd?style=for-the-badge)

</div>

## (i) Team and topic

- **Team name:** The Audionator
- **Members:** Adam Goffinet, Dylan Lynch, Hunter Van Doorn
- **Topic:** Video and Audio Streaming
- **Moto:** "Dis rip toon"
- **Demo video:** [Watch the Audionator team demonstration](https://youtu.be/977WCdGAaoI)

## (ii) How to run it

### Install on the server and each client

Use Python 3.10 or later on every computer. The desktop client also requires the Microsoft Edge WebView2 Runtime. FFmpeg is supplied through the `imageio-ffmpeg` package.

From the project root on **each** computer, create a virtual environment and install the dependencies:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell prevents environment activation, run the commands below in a new terminal after creating the environment:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Start the server first

On the computer that has the media files, create the library folders in the project root and add MP3 and MP4 files:

```powershell
New-Item -ItemType Directory -Force .\music, .\videos
```

- Put `.mp3` files in `.\music`.
- Put `.mp4` files in `.\videos`.

With the virtual environment active, start the UDP server:

```powershell
python -m audionator.server --udp --host 0.0.0.0 --port 5005 --library .\music --video-library .\videos
```

Leave this terminal open while using Audionator. `--host 0.0.0.0` tells the server to listen on all network interfaces; it is **not** the address clients should enter.

### Start each client after the server

On every client computer, open the project root, activate that computer's virtual environment, then run:

```powershell
.\.venv\Scripts\Activate.ps1
python -m audionator.client
```

In the client, open **Connect** and enter:

- **Server IP address:** `[SERVER_LAN_IPV4]` — the server computer's private IPv4 address, which you can find by running `ipconfig` on that computer.
- **Port:** `5005`

For a client running on the **same computer** as the server, use `127.0.0.1` instead of `[SERVER_LAN_IPV4]`. The server and all clients must use the same UDP port. If Windows Firewall prompts, allow the server on **Private networks** for UDP port `5005`.

| Setting | Where it is set | Value for this setup |
| --- | --- | --- |
| Server bind address | Server command's `--host` option | `0.0.0.0` (listen on all interfaces) |
| Server UDP port | Server command's `--port` option | `5005` |
| Destination server address | Client's **Connect** screen | `[SERVER_LAN_IPV4]` or `127.0.0.1` for same-computer testing |
| Destination server port | Client's **Connect** screen | `5005` |
| Client's local video-player address | Started automatically by the client | `127.0.0.1` with an available local port |

### Stop

Close the client window to stop a client. Press `Ctrl+C` in the server terminal to stop the server.

### Build the Windows executables

To create the standalone Windows client and server executables, open PowerShell or Command Prompt in the project root and run:

```powershell
.\build-windows.bat
```

The script changes to the project directory, installs `requirements-build.txt`, and uses PyInstaller to build:

- `Audionator.exe` — the desktop client
- `AudionatorServer.exe` — the server

The executable files are created in the project root. Run `AudionatorServer.exe` on the server computer first, then run `Audionator.exe` on each client computer.

## (iii) Modules

Each application module is in `audionator/`.

| File | What it does |
| --- | --- |
| [`__init__.py`](audionator/__init__.py) | Marks `audionator` as a Python package and provides its package docstring. |
| [`server.py`](audionator/server.py) | Implements the UDP server, media-library requests, listening-session state, control messages, and reliable file transfers. It also provides the static browser-preview server when run without `--udp`. |
| [`server_app.py`](audionator/server_app.py) | Provides the standalone server entry point and defaults for the server bind address, port, and media folders. |
| [`client.py`](audionator/client.py) | Implements the desktop client's application logic and Python-to-UI API, including connections, playback, sessions, downloads, and settings. |
| [`client_ui.py`](audionator/client_ui.py) | Defines the desktop web interface and its JavaScript behavior for navigation, library browsing, audio/video controls, sessions, and diagnostics. |
| [`udp_protocol.py`](audionator/udp_protocol.py) | Defines the UDP packet header, message-type constants, packet encoding/decoding, and JSON control-message encoding. |
| [`receiver.py`](audionator/receiver.py) | Connects to the server, sends control requests and heartbeats, receives media chunks, acknowledges packets, and assembles completed downloads. |
| [`audio_stream.py`](audionator/audio_stream.py) | Makes an in-progress audio download available to the audio player as it arrives. |
| [`video_service.py`](audionator/video_service.py) | Uses FFmpeg to prepare MP4 files as cached, six-second adaptive video segments in multiple quality levels. |
| [`video_session.py`](audionator/video_session.py) | Manages adaptive video playback decisions and simulated network congestion for a video session. |
| [`video_stream.py`](audionator/video_stream.py) | Runs the client's loopback HTTP server, which supplies the desktop video player with video session data. |
| [`download_meter.py`](audionator/download_meter.py) | Measures and retains recent download-rate samples for the UI. |
| [`traffic_simulator.py`](audionator/traffic_simulator.py) | Generates simulated client traffic for developer-mode demonstrations and testing. |

Other project code and supporting files:

| File | What it does |
| --- | --- |
| [`docs/index.html`](docs/index.html) | Static browser-only UI preview; its sample values and buttons are not connected to the live server. |
| [`.github/workflows/pages.yml`](.github/workflows/pages.yml) | Publishes the static preview and its assets to GitHub Pages. |
| [`build-windows.bat`](build-windows.bat) | Installs build requirements and invokes PyInstaller to produce the Windows client and server executables. |
| [`requirements.txt`](requirements.txt) | Lists runtime Python dependencies. |
| [`requirements-build.txt`](requirements-build.txt) | Adds the PyInstaller build dependency to the runtime requirements. |

The test modules in `tests/` cover the corresponding behavior:

| Test file | What it covers |
| --- | --- |
| [`__init__.py`](tests/__init__.py) | Marks `tests` as a Python package. |
| [`test_audio_stream.py`](tests/test_audio_stream.py) | Streaming audio while a file is being received. |
| [`test_buffer_indicator.py`](tests/test_buffer_indicator.py) | Video buffer and playback indicators. |
| [`test_download_meter.py`](tests/test_download_meter.py) | Download-rate measurement. |
| [`test_multi_client.py`](tests/test_multi_client.py) | Multiple clients connected to the server. |
| [`test_playback_progress.py`](tests/test_playback_progress.py) | Audio playback position and progress behavior. |
| [`test_traffic_simulator.py`](tests/test_traffic_simulator.py) | Simulated traffic behavior. |
| [`test_udp_transfer.py`](tests/test_udp_transfer.py) | Reliable UDP media transfers. |
| [`test_video_session.py`](tests/test_video_session.py) | Adaptive video-session behavior. |
| [`test_video_stream.py`](tests/test_video_stream.py) | Local video-stream serving. |

Run the tests from the project root with:

```powershell
python -m unittest discover -s tests -v
```

## (iv) Logic: requesting and playing a song

Here is one typical action: a connected client selects an MP3 from the library.

1. **The client asks for a track.** The client UI calls the Python client API. `receiver.py` creates a transfer ID and sends a JSON control message with command `GET` and the selected filename. `udp_protocol.py` wraps it in a `CONTROL` UDP packet.
2. **The server acknowledges the request.** `server.py` receives the `CONTROL` packet and replies with `CONTROL_ACK`. It checks that the requested file is in the server's MP3 library.
3. **The server announces the transfer.** It sends a reliable `CONTROL` packet whose JSON type is `START`. The message includes the filename, file size, chunk size and count, and SHA-256 digest.
4. **The server sends the file.** The MP3 is split into numbered `DATA` packets. The client writes each chunk and returns an `ACK` packet with that chunk's sequence number. If an acknowledgement does not arrive, the server retries the chunk.
5. **The server marks the end.** After all chunks are acknowledged, it sends a `FIN` packet containing the digest. The client checks the completed file against the SHA-256 digest, saves it, and replies with a final `ACK`. Playback can already have started after the client receives its initial 64 KiB buffer; the UI also shows transfer progress and completion.

The protocol's UDP packet types are `CONTROL`, `CONTROL_ACK`, `DATA`, `ACK`, `FIN`, `HEARTBEAT`, and `HEARTBEAT_ACK`. Their numeric definitions and packet structure are in `audionator/udp_protocol.py`. JSON control types used for requests and replies include `CONNECT`/`ACCEPT`, `LIST`, `GET`/`START`, `CREATE_SESSION`/`SESSION`, `JOIN_SESSION`, `SESSION_CONTROL`/`SESSION_PLAYBACK`, `MANIFEST`, `SEGMENT`, and `ERROR`.

Video follows a related but distinct flow: the client requests a `MANIFEST`, then requests adaptive `SEGMENT`s. The server prepares/caches the requested MP4 segments, and the client's local video player appends them for playback.

## (v) Features shown in the presentation

Use this same list as the team's presentation checklist.

### Adam Goffinet

- **Desktop app and media library:** the pywebview-based desktop interface with HTML, CSS, JavaScript, music, video, and session views.
- **Packet-loss display:** Connect shows missing and duplicate chunk tracking in the packet-loss graph.
- **Average and maximum latency display:** Connect shows heartbeat round-trip latency using a 60-sample latency window.
- **Visible latency and packet graphs:** the connection-history panel shows packet loss and latency over time.
- **Pleasing UI:** the desktop interface includes the logo, boot screen, graphs, audio dock, video player, and mini players.
- **README and project cleanup:** the project documentation and repository folders are organized and can be used to run or inspect the system.

### Dylan Lynch

- **Audio streaming:** select an MP3 in Music to receive it over UDP, start after the initial buffer, seek, and continue downloading.
- **Video streaming:** select an MP4 in Videos to receive adaptive 720p, 480p, and 360p fragmented-MP4 segments.
- **Join and leave sessions:** create or join a four-character session code and leave an existing listening session.
- **Multiple simultaneous clients:** the UDP server supports multiple receivers connected at the same time.
- **Listening-session playback:** the host controls the current track or video while joined clients mirror host playback.
- **Adaptive stream quality:** throughput, packet loss, congestion, and buffered video are used to choose the next quality level.
- **Network interruption handling:** the client reports lost and restored server connections and handles transfer recovery.

### Hunter Van Doorn

- **Packet retransmission:** unacknowledged control and media packets are retried until acknowledged or exhausted.
- **Heartbeat and disconnect detection:** heartbeat and heartbeat-acknowledgment packets generate lost and recovered connection events.
- **Download-speed graph:** download history can be viewed across 30-second to one-hour time windows.
- **Audio and video buffering:** MP3 playback waits for an initial audio buffer, while video buffers receive additional media segments.
- **Visible buffer position:** the browser and audio timelines show downloaded or buffered playback position.

## (vi) Things that don't work or aren't perfect.

The listening party can be buggy from time to time and the individual who joined is often a little behind.