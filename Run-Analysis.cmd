@echo off
setlocal
cd /d "%~dp0"
set "py=.venv\python.exe"
if not exist "%py%" set "py=python"
"%py%" run_analysis.py
if errorlevel 1 echo Check the error above and install requirements.txt if needed.
pause
