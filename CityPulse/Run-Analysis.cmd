@echo off
setlocal
cd /d "%~dp0"
set "py=python"
if exist ".venv\Scripts\python.exe" set "py=.venv\Scripts\python.exe"
if exist ".venv\python.exe" set "py=.venv\python.exe"
"%py%" run.py
set "result=%errorlevel%"
if not "%result%"=="0" echo Check the setup steps in README.md.
if /i not "%~1"=="--test" pause
exit /b %result%
