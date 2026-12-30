@echo off
setlocal
cd /d "%~dp0.."
set "PYTHON=.venv\Scripts\python.exe"
if not exist "%PYTHON%" set "PYTHON=python"
"%PYTHON%" analysis/lesson_01.py || goto failed

if /i not "%~1"=="--test" pause
exit /b 0
:failed
echo Run failed. Check the error above and use Python 3.12 if the local runtime is unavailable.
if /i not "%~1"=="--test" pause
exit /b 1
