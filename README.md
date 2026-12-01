# Audionator

<div align="center">

<img src="assets/audionator-icon.png" alt="Audionator" width="128">

### Shared music and video, straight across your local network

![Windows](https://img.shields.io/badge/platform-Windows-7b2ff7?style=for-the-badge&logo=windows&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-7b2ff7?style=for-the-badge&logo=python&logoColor=white)
[![Protocol](https://img.shields.io/badge/transport-Reliable_UDP-9d4edd?style=for-the-badge)](#networking)

</div>

Audionator is a local-network media server and desktop receiver for Windows. A server shares MP3 audio and MP4 video, while clients browse the library, stream music, play video, and synchronize listening sessions.

It uses reliable UDP transfers for media and acknowledgements, no account system, and no public service. Use it only on a trusted LAN.

---

## Features

- Stream MP3 files as soon as enough of a track has downloaded
- Resume playback and seek through tracks
- Share adaptive MP4 video in 720p, 480p, and 360p
- Switch video quality automatically or lock it manually
- Browse and receive media through a native Windows desktop interface
- Create or join synchronized listening sessions with a four-character code
- Keep host playback controls synchronized for every session member
- Run a live traffic/developer simulation for testing network behavior
- Inspect download and connection history graphs
- Use standalone Windows executables without installing Python

## Quick start: Windows executables

The repository includes prebuilt applications:

| File | Purpose |
| --- | --- |
| `Audionator.exe` | Desktop client for receiving and playing media |
| `AudionatorServer.exe` | Media server console |

### Start the server

1. Place the server executable where you keep the media.
2. Create these folders beside `AudionatorServer.exe`:

   ```text
   AudionatorServer.exe
   music\
   videos\
   ```

3. Put `.mp3` files in `music\`.
4. Put `.mp4` files in `videos\`.
5. Double-click `AudionatorServer.exe`.

Windows may request firewall access. Allow the server on **Private networks** for UDP port `5005`.

The server prints its listening address and leaves a console window open. Close the window to stop it.

### Start the client

1. Copy `Audionator.exe` to the receiving Windows computer.
2. Double-click it.
3. Open **Connect** and enter the server computer's LAN IPv4 address.
4. Use port `5005`, then connect.

The client remembers the last host and port. Received MP3 files are stored at:

```text
%LOCALAPPDATA%\Audionator\received
```

Use **Open folder** in the client to view downloads.

## Run from Python

### Requirements

- Windows 10 or later
- Python 3.10+
- Microsoft Edge WebView2 Runtime
- FFmpeg support is supplied by `imageio-ffmpeg`

Create a virtual environment and install the runtime dependencies:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Start the server

Create `music` and `videos` folders in the project root, then run:

```powershell
python -m audionator.server --udp --host 0.0.0.0 --port 5005 --library .\music --video-library .\videos
```

From another terminal on the server computer, find the LAN address with:

```powershell
ipconfig
```

Then start the client:

```powershell
python -m audionator.client
```

For a local client/server test, enter `127.0.0.1`.

### Static UI preview

To view only the browser preview, with no UDP media server:

```powershell
python -m audionator.server
```

Open `http://127.0.0.1:8000/`.

The preview can also be hosted from the `docs` folder through GitHub Pages or any static web server.

## Listening sessions

Audionator can keep multiple clients synchronized:

- The host creates a session and receives a four-character code.
- Other clients enter that code to join.
- The host chooses and controls the active audio or video.
- Members follow host playback and leave the session at any time.

Session playback is separate from local connection settings and is intended for trusted participants on the same Audionator server.

## Audio behavior

MP3 requests are transferred in numbered UDP chunks. The receiver:

- Retries missing chunks
- Reassembles the transfer
- Verifies the downloaded file with SHA-256
- Starts playback after a short buffer
- Saves the track under the received-media directory
- Stores and restores playback position
- Supports pause, replay, resume, and seeking

Downloading or playing files is not supported while an active transfer is unfinished.

## Video behavior

The server prepares MP4 files as three adaptive levels:

| Level | Resolution | Approximate video ceiling |
| --- | --- | --- |
| 720p | 720 pixels tall | 3000 kbps |
| 480p | 480 pixels tall | 1200 kbps |
| 360p | 360 pixels tall | 700 kbps |

Each level uses six-second fragmented MP4 segments and H.264/AAC codecs. Preparation happens in the background when the server starts, while clients can begin playback during preparation.

The client:

- Requests segments through reliable UDP
- Automatically adapts between qualities
- Pauses to buffer when playback falls behind
- Allows manual Auto, 720p, 480p, or 360p selection
- Shows receive-rate and traffic information
- Retransmits lost video packets

MP4 sources remain on the server; prepared renditions are cached locally.

Windows cache location:

```text
%LOCALAPPDATA%\AudionatorServer\video_cache
```

Other environments cache prepared video beside the source code in `video_cache/`. Delete the cache to reclaim space; it will be rebuilt automatically.

## Networking

Audionator is designed for a trusted local network.

- Default UDP port: `5005`
- Audio, video, acknowledgements, heartbeat, and session controls use UDP
- The desktop client serves video fragments locally through a loopback HTTP server
- No authentication or encryption is provided
- Do not expose the server directly to the public internet

For a client on another device, enter the server computer's private IPv4 address. On Windows, find it with `ipconfig`.

If no connection appears:

1. Confirm both computers use the same LAN.
2. Confirm the server is listening on `0.0.0.0:5005`.
3. Allow the server through Windows Firewall on Private networks.
4. Confirm the client address and port.
5. Check that no VPN or network isolation setting is blocking UDP.

## Build standalone executables

On Windows, run:

```powershell
.\build-windows.bat
```

The build script:

1. Installs `requirements-build.txt`
2. Builds `Audionator.exe`
3. Builds `AudionatorServer.exe`
4. Places both executables in the repository root

You can also use PyInstaller directly from an activated build environment:

```powershell
python -m pip install -r requirements-build.txt
python -m PyInstaller --noconfirm --clean --distpath "." --workpath "build\pyinstaller-client" "build\Audionator.spec"
python -m PyInstaller --noconfirm --clean --distpath "." --workpath "build\pyinstaller-server" "build\AudionatorServer.spec"
```

The standalone executables require Edge WebView2 on the receiving Windows computer.

## Tests

Run the test suite from the project root:

```powershell
python -m unittest discover -s tests -v
```

The suite covers UDP transfers, audio streaming, video sessions and streams, playback progress, traffic simulation, download meters, and multi-client behavior.

## Project layout

```text
audionator/       Python server, client, UDP protocol, and media components
assets/           Icons and bundled easter-egg media
docs/             Static GitHub Pages UI preview
tests/            Python unittest suite
videos/           Optional source MP4 library
music/            Optional source MP3 library (source-run and server layouts)
```
