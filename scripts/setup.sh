#!/bin/bash
#
# setup.sh — Skill 186: biosafety-lab-risk-assessment
# Environment setup script for the biosafety-lab-risk-assessment skill.
# Sets up Python virtual environment, installs dependencies, and
# validates the installation.
#
# Usage: bash scripts/setup.sh [--dev] [--skip-venv]
#
# Options:
#   --dev        Install development dependencies
#   --skip-venv   Skip virtual environment creation
#

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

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

# Parse arguments
DEV_MODE=false
SKIP_VENV=false

for arg in "$@"; do
    case $arg in
        --dev)
            DEV_MODE=true
            shift
            ;;
        --skip-venv)
            SKIP_VENV=true
            shift
            ;;
        *)
            log_error "Unknown option: $arg"
            exit 1
            ;;
    esac
done

log_info "Starting setup for biosafety-lab-risk-assessment..."
log_info "Project root: $PROJECT_ROOT"

# Change to project root
cd "$PROJECT_ROOT"

# Check Python version
log_info "Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
PYTHON_MAJOR=$(echo "$PYTHON_VERSION" | cut -d. -f1)
PYTHON_MINOR=$(echo "$PYTHON_VERSION" | cut -d. -f2)

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 11 ]); then
    log_error "Python 3.11+ required. Found: $PYTHON_VERSION"
    exit 1
fi

log_info "Python version: $PYTHON_VERSION (OK)"

# Create virtual environment
if [ "$SKIP_VENV" = false ]; then
    log_info "Creating virtual environment..."

    if [ -d "venv" ]; then
        log_warn "Virtual environment already exists. Recreating..."
        rm -rf venv
    fi

    python3 -m venv venv
    source venv/bin/activate

    log_info "Virtual environment created and activated"
else
    log_info "Skipping virtual environment creation"

    # Check if venv exists and activate if it does
    if [ -d "venv" ]; then
        source venv/bin/activate
        log_info "Activated existing virtual environment"
    fi
fi

# Upgrade pip
log_info "Upgrading pip..."
pip install --upgrade pip setuptools wheel

# Install dependencies
log_info "Installing dependencies from requirements.txt..."
pip install -r requirements.txt

if [ "$DEV_MODE" = true ]; then
    log_info "Installing development dependencies..."
    pip install pytest pytest-cov black flake8 mypy
fi

# Create logs directory
log_info "Creating logs directory..."
mkdir -p logs

# Create local config if it doesn't exist
if [ ! -f "config/local.json" ]; then
    log_info "Creating local config from example..."
    cp config/local.json.example config/local.json
    log_warn "Please edit config/local.json with your local settings"
fi

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    log_info "Creating .env file..."
    cat > .env << EOF
# Environment variables for biosafety-lab-risk-assessment
# Copy this file to .env.local and configure your settings

# API Keys
ANTHROPIC_API_KEY=your_api_key_here

# Logging
LOG_LEVEL=INFO

# Feature Flags
DEBUG=false
CACHE_ENABLED=true
EOF
    log_warn "Please configure .env with your API keys and settings"
fi

# Run validators
log_info "Running project validators..."

if [ -f "tools/run_test_scenarios.py" ]; then
    log_info "Running structural validator..."
    python tools/run_test_scenarios.py
fi

if [ -f "tools/test_knowledge_updater.py" ]; then
    log_info "Running knowledge updater tests..."
    python tools/test_knowledge_updater.py
fi

# Setup complete
log_info "Setup complete!"
log_info ""
log_info "Next steps:"
log_info "1. Configure config/local.json with your settings"
log_info "2. Set up your API keys in .env"
log_info "3. Run tests: python tools/run_test_scenarios.py"
log_info "4. Run a dry-run knowledge update: python tools/knowledge_updater.py --dry-run"
log_info ""

if [ "$SKIP_VENV" = false ]; then
    log_info "To activate the virtual environment in the future, run:"
    log_info "  source venv/bin/activate"
fi

exit 0
