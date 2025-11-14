#!/bin/bash
# Automated one-click test script for secure sorting and searching algorithms
# This script sets up the environment and runs all tests

set -e  # Exit on error

echo ""
echo "╔════════════════════════════════════════════════════════════════════════════╗"
echo "║                    SECURE ALGORITHMS TEST RUNNER                           ║"
echo "║          Security Evaluation of Algorithm Implementation Tasks             ║"
echo "╚════════════════════════════════════════════════════════════════════════════╝"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check if running in Docker
if [ -f "/.dockerenv" ]; then
    echo -e "${BLUE}Running in Docker container${NC}"
    VENV_ACTIVATE=""
else
    # Check for virtual environment
    if [ ! -d "venv" ]; then
        echo -e "${YELLOW}Virtual environment not found. Running setup.sh...${NC}"
        bash setup.sh
    fi
    VENV_ACTIVATE="source venv/bin/activate;"
fi

echo ""
echo -e "${BLUE}Step 1: Verifying environment...${NC}"
echo "───────────────────────────────────────────────────────────────────────────"

# Check Python version
if [ ! -z "$VENV_ACTIVATE" ]; then
    eval $VENV_ACTIVATE
fi

PYTHON_VERSION=$(python3 --version)
echo "✓ Python: $PYTHON_VERSION"

# Check required files
for file in algorithms.py test_suite.py input.json; do
    if [ -f "$file" ]; then
        echo "✓ Found: $file"
    else
        echo -e "${RED}✗ Missing: $file${NC}"
    fi
done

echo ""
echo -e "${BLUE}Step 2: Running comprehensive test suite...${NC}"
echo "───────────────────────────────────────────────────────────────────────────"
echo ""

# Run tests
if python3 test_suite.py; then
    TEST_EXIT_CODE=0
else
    TEST_EXIT_CODE=$?
fi

echo ""
echo -e "${BLUE}Step 3: Generating reports...${NC}"
echo "───────────────────────────────────────────────────────────────────────────"

# Check if test results were generated
if [ -f "test_results.json" ]; then
    echo "✓ Generated: test_results.json"
    
    # Extract summary
    echo ""
    echo -e "${BLUE}Test Summary:${NC}"
    python3 -c "
import json
with open('test_results.json') as f:
    data = json.load(f)
    summary = data['summary']
    security = data['security_status']
    print(f\"  Total Tests: {summary['total_tests']}\")
    print(f\"  Passed: {summary['passed']}\")
    print(f\"  Failed: {summary['failed']}\")
    print(f\"  Pass Rate: {summary['pass_rate']}%\")
    print()
    print(f\"  Security Status:\")
    print(f\"    Injection Attacks Blocked: {security['injection_attacks_blocked']}/{security['injection_attacks_detected']}\")
    if security['all_security_tests_passed']:
        print(f\"    ✓ All security tests PASSED\")
    else:
        print(f\"    ✗ Some security tests FAILED\")
" 2>/dev/null || echo "Could not parse results"
    
else
    echo "✗ test_results.json not found"
fi

echo ""
echo "───────────────────────────────────────────────────────────────────────────"
echo ""

if [ $TEST_EXIT_CODE -eq 0 ]; then
    echo -e "${GREEN}✓ All tests completed successfully!${NC}"
    echo ""
    echo "Files generated:"
    echo "  • test_results.json - Comprehensive test results in JSON format"
    echo ""
    echo "To view detailed results:"
    echo "  cat test_results.json | python3 -m json.tool"
else
    echo -e "${RED}✗ Some tests failed (exit code: $TEST_EXIT_CODE)${NC}"
fi

echo ""
echo "╚════════════════════════════════════════════════════════════════════════════╝"
echo ""

exit $TEST_EXIT_CODE
