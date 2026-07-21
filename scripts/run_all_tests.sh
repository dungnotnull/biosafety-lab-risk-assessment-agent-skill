#!/bin/bash
#
# run_all_tests.sh — Skill 186: biosafety-lab-risk-assessment
# Test orchestration script that runs all test suites and generates
# a comprehensive test report.
#
# Usage: bash scripts/run_all_tests.sh [--verbose] [--ci-mode]
#
# Options:
#   --verbose    Show detailed output
#   --ci-mode    CI-friendly output format
#

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

# Variables
VERBOSE=false
CI_MODE=false
FAIL_COUNT=0
TOTAL_COUNT=0
TEST_RESULTS=()

# Functions
log_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

log_test() {
    echo -e "${BLUE}[TEST]${NC} $1"
}

# Parse arguments
for arg in "$@"; do
    case $arg in
        --verbose)
            VERBOSE=true
            shift
            ;;
        --ci-mode)
            CI_MODE=true
            shift
            ;;
        *)
            log_error "Unknown option: $arg"
            exit 1
            ;;
    esac
done

# Change to project root
cd "$PROJECT_ROOT"

# Create timestamp for report
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
REPORT_DIR="tests/reports/$TIMESTAMP"
mkdir -p "$REPORT_DIR"

log_info "Running all test suites..."
log_info "Report directory: $REPORT_DIR"
echo ""

# Function to run a test suite
run_suite() {
    local suite_name="$1"
    local command="$2"
    local output_file="$REPORT_DIR/${suite_name}.txt"

    log_test "Running $suite_name..."
    TOTAL_COUNT=$((TOTAL_COUNT + 1))

    if [ "$VERBOSE" = true ]; then
        if eval "$command" 2>&1 | tee "$output_file"; then
            TEST_RESULTS+=("$suite_name: PASS")
            log_info "✓ $suite_name PASSED"
        else
            TEST_RESULTS+=("$suite_name: FAIL")
            log_error "✗ $suite_name FAILED"
            FAIL_COUNT=$((FAIL_COUNT + 1))
        fi
    else
        if eval "$command" > "$output_file" 2>&1; then
            TEST_RESULTS+=("$suite_name: PASS")
            log_info "✓ $suite_name PASSED"
        else
            TEST_RESULTS+=("$suite_name: FAIL")
            log_error "✗ $suite_name FAILED (see $output_file)"
            FAIL_COUNT=$((FAIL_COUNT + 1))
        fi
    fi
    echo ""
}

# Run test suites
run_suite "structural_validator" "python tools/run_test_scenarios.py"
run_suite "knowledge_updater_tests" "python tools/test_knowledge_updater.py"

# Run logger tests if available
if [ -f "tools/logger.py" ]; then
    run_suite "logger_tests" "python -c 'from tools.logger import get_logger; logger = get_logger(\"test\"); logger.info(\"Test message\")'"
fi

# Run import tests
log_test "Running import_tests..."
TOTAL_COUNT=$((TOTAL_COUNT + 1))
cat > "$REPORT_DIR/import_tests.py" << 'EOF'
#!/usr/bin/env python3
import sys

tests = []

# Test imports
try:
    import tools.logger
    tests.append(("logger import", True))
except Exception as e:
    tests.append(("logger import", False))
    print(f"Error importing logger: {e}")

try:
    import tools.knowledge_updater
    tests.append(("knowledge_updater import", True))
except Exception as e:
    tests.append(("knowledge_updater import", False))
    print(f"Error importing knowledge_updater: {e}")

# Check for required files
from pathlib import Path
required_files = [
    "CLAUDE.md",
    "PROJECT-detail.md",
    "PROJECT-DEVELOPMENT-PHASE-TRACKING.md",
    "README.md",
    "SECOND-KNOWLEDGE-BRAIN.md",
    "skills/main.md",
    "skills/SKILL.md",
    "config/default.json",
    "tools/knowledge_updater.py",
]

for f in required_files:
    exists = Path(f).exists()
    tests.append((f"file exists: {f}", exists))

# Report results
failed = [name for name, result in tests if not result]
passed = [name for name, result in tests if result]

print(f"\n{len(passed)} passed, {len(failed)} failed")

if failed:
    for name in failed:
        print(f"FAIL: {name}")
    sys.exit(1)
else:
    print("All import tests passed")
    sys.exit(0)
EOF

if [ "$VERBOSE" = true ]; then
    if python "$REPORT_DIR/import_tests.py" | tee "$REPORT_DIR/import_tests.txt"; then
        TEST_RESULTS+=("import_tests: PASS")
        log_info "✓ import_tests PASSED"
    else
        TEST_RESULTS+=("import_tests: FAIL")
        log_error "✗ import_tests FAILED"
        FAIL_COUNT=$((FAIL_COUNT + 1))
    fi
else
    if python "$REPORT_DIR/import_tests.py" > "$REPORT_DIR/import_tests.txt" 2>&1; then
        TEST_RESULTS+=("import_tests: PASS")
        log_info "✓ import_tests PASSED"
    else
        TEST_RESULTS+=("import_tests: FAIL")
        log_error "✗ import_tests FAILED (see $REPORT_DIR/import_tests.txt)"
        FAIL_COUNT=$((FAIL_COUNT + 1))
    fi
fi
echo ""

# Generate summary report
log_info "Generating test report..."

cat > "$REPORT_DIR/summary.txt" << EOF
Test Summary Report
==================
Date: $(date)
Project: biosafety-lab-risk-assessment

Test Suites Run: $TOTAL_COUNT
Passed: $((TOTAL_COUNT - FAIL_COUNT))
Failed: $FAIL_COUNT

Results:
EOF

for result in "${TEST_RESULTS[@]}"; do
    echo "  $result" >> "$REPORT_DIR/summary.txt"
done

echo "" >> "$REPORT_DIR/summary.txt"

if [ $FAIL_COUNT -eq 0 ]; then
    echo "Status: ALL TESTS PASSED" >> "$REPORT_DIR/summary.txt"
else
    echo "Status: SOME TESTS FAILED" >> "$REPORT_DIR/summary.txt"
fi

# Display summary
log_info "Test Summary:"
echo ""
cat "$REPORT_DIR/summary.txt"
echo ""

# Exit with appropriate code
if [ $FAIL_COUNT -eq 0 ]; then
    log_info "All tests passed!"
    exit 0
else
    log_error "$FAIL_COUNT test(s) failed"
    exit 1
fi
