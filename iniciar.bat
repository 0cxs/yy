@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%LOCALAPPDATA%\RinoTrigger\abrir.ps1"
if errorlevel 1 pause
