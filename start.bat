@echo off
cd /d "%~dp0"
echo === Clone Attack Detection ===
echo.

where python >nul 2>&1
if errorlevel 1 (
  echo ERROR: Python not found. Install from https://www.python.org/downloads/
  echo During install, check "Add python.exe to PATH".
  pause
  exit /b 1
)

if not exist "venv\Scripts\python.exe" (
  echo Creating virtual environment...
  python -m venv venv
  if errorlevel 1 (
    echo ERROR: Could not create venv.
    pause
    exit /b 1
  )
)

call venv\Scripts\activate.bat
echo Installing dependencies (first run may take 1-2 min)...
pip install -r requirements.txt -q
if errorlevel 1 (
  echo ERROR: pip install failed.
  pause
  exit /b 1
)

echo.
echo Starting server at http://127.0.0.1:5000
echo Keep this window OPEN while using the browser.
echo Press Ctrl+C to stop.
echo.
python app.py
pause
