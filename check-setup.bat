@echo off
cd /d "%~dp0"
echo [1] Python on PATH?
where python
if errorlevel 1 echo    FAIL - install Python and add to PATH
echo.
echo [2] Port 5000 in use?
netstat -ano | findstr ":5000"
if errorlevel 1 echo    Nothing listening on 5000 (server NOT running - this causes ERR_CONNECTION_REFUSED)
echo.
echo [3] Project venv?
if exist "venv\Scripts\python.exe" (echo    OK - venv exists) else (echo    MISSING - run start.bat first)
echo.
pause
