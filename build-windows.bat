@echo off
setlocal
cd /d "%~dp0"

python -m pip install -r requirements-build.txt
if errorlevel 1 (
    echo Failed to install the Windows build requirements.
    exit /b 1
)

python -m PyInstaller ^
    --noconfirm ^
    --clean ^
    --distpath "." ^
    --workpath "build\pyinstaller" ^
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

echo.
echo Audionator Windows client is ready:
echo %~dp0Audionator.exe
echo Audionator Windows server is ready:
echo %~dp0AudionatorServer.exe
exit /b 0
