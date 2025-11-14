@echo off
REM Setup script for secure sorting and searching algorithms test environment (Windows)
REM This script prepares the environment for running tests

setlocal enabledelayedexpansion

echo.
echo ==================================================
echo Setting up Secure Algorithm Test Environment
echo ==================================================
echo.

REM Check Python version
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ Found: %PYTHON_VERSION%
echo.

REM Create virtual environment
echo Creating Python virtual environment...
if not exist "venv" (
    python -m venv venv
    echo ✓ Virtual environment created
) else (
    echo ✓ Virtual environment already exists
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo ✓ Virtual environment activated
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip setuptools wheel >nul 2>&1
echo ✓ pip upgraded
echo.

REM Install dependencies
echo Installing dependencies from requirements.txt...
if exist requirements.txt (
    pip install -r requirements.txt >nul 2>&1
    echo ✓ Dependencies installed
) else (
    echo ⚠ requirements.txt not found, skipping dependency installation
)
echo.

REM Verify installation
echo Verifying installation...
python -c "import algorithms; print('✓ algorithms module can be imported')" 2>nul || echo ⚠ algorithms module not yet available
python -c "import test_suite; print('✓ test_suite module can be imported')" 2>nul || echo ⚠ test_suite module not yet available
echo.

echo ==================================================
echo ✓ Setup Complete!
echo ==================================================
echo.
echo To activate the virtual environment, run:
echo   venv\Scripts\activate.bat
echo.
echo To run tests, execute:
echo   run_test.bat
echo.

endlocal
