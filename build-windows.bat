@echo off
setlocal
cd /d "%~dp0"

if exist "dist" rmdir /s /q "dist"
for %%D in (
    "build\dash-dist"
    "build\inapp-client-dist"
    "build\inapp-client-dist-v2"
    "build\nav-ui-client-dist"
    "build\pyinstaller"
    "build\pyinstaller-client-dash"
    "build\pyinstaller-client-udp-video"
    "build\pyinstaller-inapp-client"
    "build\pyinstaller-inapp-client-v2"
    "build\pyinstaller-macd"
    "build\pyinstaller-nav-ui-client"
    "build\pyinstaller-server"
    "build\pyinstaller-server-dash"
    "build\pyinstaller-server-fixed"
    "build\pyinstaller-server-udp-video"
    "build\spec-inapp-client"
    "build\spec-inapp-client-v2"
    "build\spec-nav-ui-client"
    "build\spec-server-fixed"
    "build\udp-video-dist"
    "build\udp-video-fixed"
) do if exist %%~D rmdir /s /q %%~D

python -m pip install -r requirements-build.txt
if errorlevel 1 (
    echo Failed to install the Windows build requirements.
    exit /b 1
)

python -m PyInstaller ^
    --noconfirm ^
    --clean ^
    --distpath "." ^
    --workpath "build\pyinstaller-client" ^
    "build\Audionator.spec"
if errorlevel 1 (
    echo Failed to build Audionator.exe.
    exit /b 1
)

if not exist "%~dp0Audionator.exe" (
    echo Client build completed without creating Audionator.exe.
    exit /b 1
)

python -m PyInstaller ^
    --noconfirm ^
    --clean ^
    --distpath "." ^
    --workpath "build\pyinstaller-server" ^
    "build\AudionatorServer.spec"
if errorlevel 1 (
    echo Failed to build AudionatorServer.exe.
    exit /b 1
)

if not exist "%~dp0AudionatorServer.exe" (
    echo Server build completed without creating AudionatorServer.exe.
    exit /b 1
)

rmdir /s /q "build\pyinstaller-client" 2>nul
rmdir /s /q "build\pyinstaller-server" 2>nul

echo.
echo Audionator Windows client is ready:
echo %~dp0Audionator.exe
echo Audionator Windows server is ready:
echo %~dp0AudionatorServer.exe
exit /b 0
