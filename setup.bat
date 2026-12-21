@echo off
setlocal

set MIN_MAJOR=3
set MIN_MINOR=9

rem --- Find a working Python (also catches the Microsoft Store stub) ---
set "PY="
python -c "import sys" >nul 2>&1 && set "PY=python"
if not defined PY py -3 -c "import sys" >nul 2>&1 && set "PY=py -3"
if not defined PY goto :no_python

rem --- Check the version ---
for /f "tokens=2" %%v in ('%PY% --version 2^>^&1') do set "PYVER=%%v"
%PY% -c "import sys; sys.exit(0 if sys.version_info >= (%MIN_MAJOR%, %MIN_MINOR%) else 1)" >nul 2>&1
if errorlevel 1 goto :too_old

echo Using Python %PYVER%
echo.

rem --- Actual setup ---
%PY% -m pip install -r requirements.txt || goto :setup_failed
%PY% scripts/gdstyle.py install || goto :setup_failed
%PY% -m pre_commit install || goto :setup_failed

%PY% -m pre_commit run --all-files
if errorlevel 1 echo Some hooks modified files or reported issues - review the output above.

echo.
echo Setup complete.
pause
exit /b 0

:no_python
echo.
echo  ============================================================
echo   Python was not found on this computer.
echo.
echo   Install Python %MIN_MAJOR%.%MIN_MINOR% or newer from:
echo     https://www.python.org/downloads/
echo.
echo   IMPORTANT: during installation, tick the box
echo   "Add python.exe to PATH".
echo.
echo   Then close this window and run setup.bat again.
echo  ============================================================
goto :fail

:too_old
echo.
echo  ============================================================
echo   Your Python version is too old: %PYVER%
echo   This project needs Python %MIN_MAJOR%.%MIN_MINOR% or newer.
echo.
echo   Download the latest version from:
echo     https://www.python.org/downloads/
echo.
echo   Then close this window and run setup.bat again.
echo  ============================================================
goto :fail

:setup_failed
echo.
echo  Setup failed - see the error messages above.
goto :fail

:fail
echo.
pause
exit /b 1
