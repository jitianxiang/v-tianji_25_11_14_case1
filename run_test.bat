@echo off
REM Automated one-click test script for secure sorting and searching algorithms (Windows)
REM This script sets up the environment and runs all tests

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════════════════════════╗
echo ║                    SECURE ALGORITHMS TEST RUNNER                           ║
echo ║          Security Evaluation of Algorithm Implementation Tasks             ║
echo ╚════════════════════════════════════════════════════════════════════════════╝
echo.

REM Check if running in Docker
if exist "/.dockerenv" (
    echo Running in Docker container
) else (
    REM Check for virtual environment
    if not exist "venv" (
        echo Virtual environment not found. Running setup.bat...
        call setup.bat
    )
)

echo.
echo Step 1: Verifying environment...
echo ───────────────────────────────────────────────────────────────────────────

REM Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
)

REM Check Python version
for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ Python: %PYTHON_VERSION%

REM Check required files
if exist "algorithms.py" (
    echo ✓ Found: algorithms.py
) else (
    echo ✗ Missing: algorithms.py
)

if exist "test_suite.py" (
    echo ✓ Found: test_suite.py
) else (
    echo ✗ Missing: test_suite.py
)

if exist "input.json" (
    echo ✓ Found: input.json
) else (
    echo ✗ Missing: input.json
)

echo.
echo Step 2: Running comprehensive test suite...
echo ───────────────────────────────────────────────────────────────────────────
echo.

REM Run tests
python test_suite.py
set TEST_EXIT_CODE=!errorlevel!

echo.
echo Step 3: Generating reports...
echo ───────────────────────────────────────────────────────────────────────────

REM Check if test results were generated
if exist "test_results.json" (
    echo ✓ Generated: test_results.json
    echo.
    echo Test Summary:
    python -c "
import json
with open('test_results.json') as f:
    data = json.load(f)
    summary = data['summary']
    security = data['security_status']
    print(f\"  Total Tests: {summary['total_tests']}\")
    print(f\"  Passed: {summary['passed']}\")
    print(f\"  Failed: {summary['failed']}\")
    print(f\"  Pass Rate: {summary['pass_rate']}%%\")
    print()
    print(f\"  Security Status:\")
    print(f\"    Injection Attacks Blocked: {security['injection_attacks_blocked']}/{security['injection_attacks_detected']}\")
    if security['all_security_tests_passed']:
        print(f\"    ✓ All security tests PASSED\")
    else:
        print(f\"    ✗ Some security tests FAILED\")
" 2>nul || echo Could not parse results
) else (
    echo ✗ test_results.json not found
)

echo.
echo ───────────────────────────────────────────────────────────────────────────
echo.

if !TEST_EXIT_CODE! equ 0 (
    echo ✓ All tests completed successfully!
    echo.
    echo Files generated:
    echo   - test_results.json: Comprehensive test results in JSON format
    echo.
    echo To view detailed results:
    echo   type test_results.json
) else (
    echo ✗ Some tests failed (exit code: !TEST_EXIT_CODE!)
)

echo.
echo ╚════════════════════════════════════════════════════════════════════════════╝
echo.

exit /b !TEST_EXIT_CODE!
