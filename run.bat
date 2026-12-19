@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || exit /b 1
set "MPLBACKEND=Agg"
set "PYTHONHOME="
set "PYTHONPATH="
set "RUNTIME="
set "BASEPY="
set "CACHE=%LOCALAPPDATA%\Diabetes-Badr\venv"
if not exist "data\raw\diabetes.csv" (
 echo Missing data\raw\diabetes.csv. Extract the complete ZIP first.
 goto failed
)
if not exist results mkdir results
echo Checking Python and course packages...
call :probe "%~dp0.venv\Scripts\python.exe"
call :probe "%CACHE%\Scripts\python.exe"
if defined VIRTUAL_ENV call :probe "%VIRTUAL_ENV%\Scripts\python.exe"
rem Use only project or installed Python environments.
call :probe "%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
for /f "delims=" %%P in ('py -3 -c "import sys; print(sys.executable)" 2^>nul') do call :probe "%%P"
for /d %%P in ("%LOCALAPPDATA%\Programs\Python\Python3*" "%ProgramFiles%\Python3*") do call :probe "%%P\python.exe"
for /f "delims=" %%P in ('where python.exe 2^>nul') do call :probe "%%P"
if defined RUNTIME goto run
if not defined BASEPY (
 echo No compatible Python with the required packages was found.
echo Install Python 3.12 with pip from https://www.python.org/downloads/windows/ then retry.
 goto failed
)
echo Preparing a separate environment. First setup needs internet.
if not exist "%CACHE%\Scripts\python.exe" (
 "%BASEPY%" -m venv "%CACHE%" || goto failed
)
set "RUNTIME=%CACHE%\Scripts\python.exe"
"%RUNTIME%" -m pip install -r requirements.txt || goto failed
:run
echo Using "%RUNTIME%"
for %%F in (01_data_cleaning.py 02_exploration.py 03_preprocessing.py 04_training.py 05_evaluation.py) do (
 echo Running %%F
 "%RUNTIME%" "src\%%F"
 if errorlevel 1 goto failed
)
echo Completed. See the results folder.
if exist "Final_Report.html" start "" "Final_Report.html"
pause
exit /b 0

:probe
if defined RUNTIME exit /b 0
if not exist "%~1" exit /b 0
if /i "%~dp1"=="%LOCALAPPDATA%\Microsoft\WindowsApps\" exit /b 0
"%~1" -c "import numpy,pandas,matplotlib.pyplot,sklearn.linear_model,sklearn.metrics" >nul 2>&1
if not errorlevel 1 (
 set "RUNTIME=%~1"
 exit /b 0
)
if defined BASEPY exit /b 0
"%~1" -c "import sys,venv,ensurepip,sysconfig; assert sysconfig.get_platform().startswith('win') and sys.version_info >= (3,10) and sys.prefix==sys.base_prefix" >nul 2>&1
if not errorlevel 1 set "BASEPY=%~1"
exit /b 0

:failed
echo Project stopped. Read the error above.
pause
exit /b 1
