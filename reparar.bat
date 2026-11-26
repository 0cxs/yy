@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" python -m venv .venv
".venv\Scripts\python.exe" -m pip install --force-reinstall -r requirements.txt
if errorlevel 1 exit /b 1
".venv\Scripts\python.exe" launcher.py --check-dependencies
pause
