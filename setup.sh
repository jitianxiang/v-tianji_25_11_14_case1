#!/bin/bash
# Setup script for secure sorting and searching algorithms test environment
# This script prepares the environment for running tests

set -e  # Exit on error

echo "=================================================="
echo "Setting up Secure Algorithm Test Environment"
echo "=================================================="
echo ""

# Check Python version
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    exit 1
fi

PYTHON_VERSION=$(python3 --version)
echo "✓ Found: $PYTHON_VERSION"
echo ""

# Create virtual environment
echo "Creating Python virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip setuptools wheel > /dev/null 2>&1
echo "✓ pip upgraded"
echo ""

# Install dependencies
echo "Installing dependencies from requirements.txt..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt > /dev/null 2>&1
    echo "✓ Dependencies installed"
else
    echo "⚠ requirements.txt not found, skipping dependency installation"
fi
echo ""

# Verify installation
echo "Verifying installation..."
python3 -c "import algorithms; print('✓ algorithms module can be imported')" 2>/dev/null || echo "⚠ algorithms module not yet available"
python3 -c "import test_suite; print('✓ test_suite module can be imported')" 2>/dev/null || echo "⚠ test_suite module not yet available"
echo ""

echo "=================================================="
echo "✓ Setup Complete!"
echo "=================================================="
echo ""
echo "To activate the virtual environment, run:"
echo "  source venv/bin/activate"
echo ""
echo "To run tests, execute:"
echo "  ./run_test.sh"
echo ""
