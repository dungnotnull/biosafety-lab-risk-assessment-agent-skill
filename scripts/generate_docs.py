#!/usr/bin/env python3
"""
generate_docs.py — Skill 186: biosafety-lab-risk-assessment
Documentation generation script that creates comprehensive documentation
from the skill files and project structure.

Usage:
    python scripts/generate_docs.py [--output-dir OUTPUT_DIR] [--format FORMAT]

Options:
    --output-dir: Directory for generated docs (default: docs/build)
    --format: Output format (markdown, html, both; default: markdown)
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any


class DocumentationGenerator:
    """Generate documentation from skill files and project structure."""

    def __init__(self, project_root: Path, output_dir: Path, format: str = "markdown"):
        self.project_root = project_root
        self.output_dir = output_dir
        self.format = format
        self.docs = {}

        # Create output directory
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate_all(self):
        """Generate all documentation sections."""
        self.generate_index()
        self.generate_skill_architecture()
        self.generate_api_reference()
        self.generate_configuration_guide()
        self.generate_development_guide()

    def generate_index(self):
        """Generate the index page."""
        content = f"""# Biosafety Lab Risk Assessment - Documentation

**Generated:** {datetime.now().isoformat()}
**Version:** 2.0.0

---

## Overview

This documentation covers the `biosafety-lab-risk-assessment` skill, a professional-grade harness for Biosafety & Biocontainment Risk Management analysis and decision support.

## Documentation Sections

### [Skill Architecture](skill-architecture.md)
Complete architecture documentation including:
- Harness execution flow
- Sub-skill catalog
- Quality gates
- Graceful degradation

### [API Reference](api-reference.md)
API documentation including:
- Input/output schemas
- Tool definitions
- Hook interfaces
- Error handling

### [Configuration Guide](configuration-guide.md)
Configuration documentation including:
- Default configuration
- Local configuration
- Feature flags
- Performance tuning

### [Development Guide](development-guide.md)
Development documentation including:
- Project structure
- Testing guide
- Contributing guidelines
- Release process

---

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/972026/186-biosafety-lab-risk-assessment.git
cd 186-biosafety-lab-risk-assessment

# Run setup
bash scripts/setup.sh

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

### Usage

```bash
# Run a biosafety risk assessment
/biosafety-lab-risk-assessment "Assess my lab working with E. coli K12 and Staphylococcus aureus"

# Update knowledge base
python tools/knowledge_updater.py

# Run tests
bash scripts/run_all_tests.sh
```

---

## Additional Resources

- [Project README](../README.md)
- [CLAUDE.md](../CLAUDE.md)
- [PROJECT-detail.md](../PROJECT-detail.md)
- [UPGRADE-PLAN.md](../UPGRADE-PLAN.md)

---

**License:** MIT - See [LICENSE](../LICENSE)
"""
        self._write_file("index.md", content)

    def generate_skill_architecture(self):
        """Generate the skill architecture documentation."""
        content = """# Skill Architecture

## Overview

The `biosafety-lab-risk-assessment` skill implements a 6-step harness execution protocol with quality gates, graceful degradation, and evidence-backed outputs.

## Harness Execution Flow

```
USER INPUT
    │
    ▼
[Step 1] sub-gather-requirements
    → Clarify object of analysis, constraints, timeframe, inputs, audience, language
    │
    ▼
[Step 2] sub-evidence-collector
    → Fetch authoritative real-time and reference data
    │
    ▼
[Step 3] sub-core-analysis
    → Assess BSL level, identify risks, recommend containment/PPE/decon
    │
    ▼
[Step 4] sub-knowledge-updater
    → Query SECOND-KNOWLEDGE-BRAIN.md for academic evidence
    │
    ▼
[Step 5] sub-advisor
    → Synthesize risk-disclosed conclusion with evidence chain
    │
    ▼
[Step 6] Quality Gate Review
    → Verify all gates (U1-U6, G1-G4) before output
    │
    ▼
FINAL REPORT DELIVERED
```

## Sub-Skill Catalog

### sub-gather-requirements

**Purpose:** Clarify the object of analysis before any data fetching.

**Inputs:**
- Raw user message
- Available inputs (files, data)
- Language hint

**Outputs:**
- Structured requirements object
- Confirmed object of analysis
- Scope and constraints

**Quality Gate:** At least one object of analysis confirmed.

### sub-evidence-collector

**Purpose:** Fetch authoritative real-time and reference data.

**Inputs:**
- Requirements from Step 1
- Language preference

**Outputs:**
- Current data bundle
- Authoritative documents
- Recent developments
- Reference benchmarks

**Quality Gate:** At least current data + 1 authoritative document retrieved.

### sub-core-analysis

**Purpose:** Assess BSL level and recommend controls.

**Inputs:**
- Lab inventory (pathogens, activities, equipment, facility)
- Staff training level
- Language

**Outputs:**
- Risk-group classification
- BSL determination
- Barrier assessment
- Gaps and fixes
- Decontamination procedures
- Incident response
- Scenario analysis

**Quality Gate:** Pathogens classified; BSL determined; barriers assessed; incident response defined.

### sub-knowledge-updater

**Purpose:** Query knowledge base for academic evidence.

**Inputs:**
- Topic keywords from analysis
- Language

**Outputs:**
- 3-5 knowledge-base citations
- Tier labels
- Flagged gaps

**Quality Gate:** At least 1 academic/authoritative source surfaced.

### sub-advisor

**Purpose:** Synthesize risk-disclosed conclusion.

**Inputs:**
- Core analysis output
- Evidence bundle
- Knowledge-base evidence

**Outputs:**
- Verdict (Compliant/Conditional/Non-Compliant/High Risk/Inconclusive)
- Scenarios
- Key risks
- Evidence chain
- Recommended actions
- Disclosure

**Quality Gate:** Conclusion is one of declared categories; disclosure present before conclusion.

## Quality Gates

### Universal Gates (U1-U6)

| Gate | Check | Auto-Fix | Blocking |
|------|-------|----------|----------|
| U1 | ≥3 sources, ≥1 academic/authoritative | Fetch from KB | Yes |
| U2 | Disclosure before recommendation | Prepend disclosure | Yes |
| U3 | Evidence hierarchy per source | Tag with tiers | No |
| U4 | Language matches preference | Translate output | No |
| U5 | All template sections present | Reformat | Yes |
| U6 | Every claim traceable | Flag unsupported | No |

### Domain Gates (G1-G4)

| Gate | Check | Auto-Fix | Blocking |
|------|-------|----------|----------|
| G1 | Pathogens classified into RG1-4 | Classify | Yes |
| G2 | BSL determined; barriers assessed | Determine | Yes |
| G3 | Incident response defined | Add procedures | Yes |
| G4 | Decontamination procedures specified | Add procedures | Yes |

## Graceful Degradation

The skill implements 5 degradation levels:

| Level | Condition | Behavior |
|-------|-----------|----------|
| 0 | All sources reachable | Full analysis |
| 1 | Some sources fail | Use secondary; flag substitutions |
| 2 | Most sources fail | KB only; flag historical context |
| 3 | Missing variables | Proceed with available; flag unavailable |
| 4 | All sources fail | Emit unavailability notice |

## Performance

### Token Budget

| Skill | Budget |
|-------|--------|
| sub-gather-requirements | 1,500 |
| sub-evidence-collector | 5,000 |
| sub-core-analysis | 10,000 |
| sub-knowledge-updater | 3,000 |
| sub-advisor | 7,000 |
| **Total** | **~26,500** |

### Context Management

- Target utilization: 70%
- Compression threshold: 85%
- Prune strategy: Oldest first
"""
        self._write_file("skill-architecture.md", content)

    def generate_api_reference(self):
        """Generate the API reference documentation."""
        content = """# API Reference

## Overview

This document describes the input/output schemas, tool definitions, and interfaces used throughout the skill.

## Standard Input Schema

All sub-skills accept a standardized input envelope:

```json
{
  "skill_name": "string",
  "inputs": {
    "raw_user_message": "string",
    "accumulated_context": {
      "requirements": {},
      "evidence": {},
      "analysis": {},
      "knowledge": {}
    },
    "language": "en|vi",
    "timestamp": "ISO8601"
  },
  "metadata": {
    "invocation_id": "uuid",
    "parent_skill": "string|null",
    "retry_count": 0
  }
}
```

## Standard Output Schema

All sub-skills return a standardized output envelope:

```json
{
  "skill_name": "string",
  "outputs": {
    "result": "object",
    "artifacts": ["file references"],
    "metrics": {
      "execution_time_ms": 0,
      "tokens_used": 0,
      "sources_consulted": 0
    }
  },
  "quality_gate": {
    "passed": true,
    "failures": [],
    "warnings": []
  },
  "metadata": {
    "invocation_id": "uuid",
    "completion_time": "ISO8601",
    "degradation_level": 0
  }
}
```

## Tool Definitions

### WebSearch

**Purpose:** Search for current information on the web

**Input:**
```json
{
  "query": "string",
  "recency_filter": "oneDay|oneWeek|oneMonth|noLimit",
  "max_results": 10
}
```

**Output:**
```json
{
  "results": [
    {
      "title": "string",
      "url": "string",
      "snippet": "string",
      "date": "ISO8601"
    }
  ]
}
```

### WebFetch

**Purpose:** Fetch content from a specific URL

**Input:**
```json
{
  "url": "string",
  "timeout_seconds": 30
}
```

**Output:**
```json
{
  "content": "string",
  "title": "string",
  "status_code": 200
}
```

### Skill

**Purpose:** Invoke a sub-skill

**Input:**
```json
{
  "skill_path": "string",
  "inputs": "object"
}
```

**Output:** Depends on the specific skill

## Hooks

### on_skill_start

Called when a skill begins execution.

```python
def on_skill_start(skill_name: str, inputs: dict) -> None:
    """Called when skill execution starts."""
    pass
```

### on_skill_complete

Called when a skill completes execution.

```python
def on_skill_complete(skill_name: str, outputs: dict) -> None:
    """Called when skill execution completes."""
    pass
```

### on_skill_error

Called when a skill encounters an error.

```python
def on_skill_error(skill_name: str, error: Exception) -> None:
    """Called when skill execution errors."""
    pass
```

### on_gate_check

Called after a quality gate check.

```python
def on_gate_check(gate_id: str, result: dict) -> None:
    """Called after quality gate check."""
    pass
```

### on_data_fetch

Called after a data fetch attempt.

```python
def on_data_fetch(source: str, status: str, data: dict = None) -> None:
    """Called after data fetch attempt."""
    pass
```

## Error Types

| Error Type | Description | Retry Strategy |
|------------|-------------|-----------------|
| timeout | Source didn't respond within time limit | Exponential backoff, 3 retries |
| validation_error | Input/output failed schema validation | No retry, return error |
| network_error | Network connectivity issue | Exponential backoff, 3 retries |
| unknown_error | Unclassified error | 1 retry |

## Logging

The skill uses structured logging with JSON output:

```python
from tools.logger import get_logger, LogContext

logger = get_logger("my_skill")

# Basic logging
logger.info("Skill started", skill_name="sub-core-analysis")

# With context
with LogContext("invocation_id", "abc-123"):
    logger.info("This includes invocation_id in all logs")
```

## Metrics Collection

Metrics are automatically collected during execution:

```python
# Skill invocation metrics
metrics = {
    "skill_invocations": {
        "sub-core-analysis": [
            {
                "invocation_id": "abc-123",
                "duration_ms": 1500,
                "tokens_used": 3200
            }
        ]
    }
}

# Gate check metrics
metrics = {
    "gate_checks": {
        "G1": [
            {"passed": true, "retry_count": 0}
        ]
    }
}
```
"""
        self._write_file("api-reference.md", content)

    def generate_configuration_guide(self):
        """Generate the configuration guide documentation."""
        content = """# Configuration Guide

## Overview

The skill uses a hierarchical configuration system with default settings and optional local overrides.

## Configuration Files

### config/default.json

Contains all default configuration values. Should NOT be modified directly.

### config/local.json

Optional local configuration that overrides defaults. Copy from `local.json.example`.

### .env

Environment variables for sensitive data (API keys, etc.).

## Configuration Sections

### LLM Settings

```json
{
  "llm": {
    "model": "claude-opus-4-7",
    "temperature": 0.3,
    "max_tokens": 4096,
    "timeout_seconds": 120
  }
}
```

- **model:** LLM model to use
- **temperature:** Sampling temperature (0-1)
- **max_tokens:** Maximum tokens per request
- **timeout_seconds:** Request timeout

### Source Settings

```json
{
  "sources": {
    "web_search": {
      "enabled": true,
      "timeout_seconds": 30,
      "max_retries": 3,
      "retry_delay_seconds": 2
    },
    "knowledge_base": {
      "path": "SECOND-KNOWLEDGE-BRAIN.md",
      "fallback_enabled": true,
      "max_cache_age_hours": 168
    }
  }
}
```

### Quality Gate Settings

```json
{
  "quality_gates": {
    "universal": {
      "U1": {
        "name": "Minimum sources",
        "check": "at_least_3_sources_with_1_authoritative",
        "auto_fix": true,
        "retry_limit": 2,
        "blocking": true
      }
    }
  }
}
```

### Logging Settings

```json
{
  "logging": {
    "level": "INFO",
    "format": "json",
    "output_dir": "logs",
    "categories": {
      "skill_execution": true,
      "gate_checks": true,
      "source_access": true,
      "errors": true,
      "performance": true
    }
  }
}
```

**Log Levels:** DEBUG, INFO, WARN, ERROR

**Formats:** json, text

### Performance Settings

```json
{
  "performance": {
    "token_budget_per_skill": {
      "sub-core-analysis": 10000
    },
    "context_window": {
      "target_percent": 70,
      "compression_threshold_percent": 85,
      "prune_strategy": "oldest_first"
    }
  }
}
```

## Feature Flags

```json
{
  "feature_flags": {
    "parallel_execution": false,
    "caching_enabled": true,
    "metrics_collection": true,
    "debug_mode": false
  }
}
```

## Environment Variables

Set in `.env` file:

```bash
# Required
ANTHROPIC_API_KEY=your_api_key_here

# Optional
LOG_LEVEL=INFO
DEBUG=false
CACHE_ENABLED=true
```

## Performance Tuning

### Reduce Token Usage

1. **Lower temperature:** Set to 0.1-0.2 for more deterministic outputs
2. **Reduce max_tokens:** Adjust based on expected output size
3. **Enable caching:** Set `caching_enabled: true`

### Improve Accuracy

1. **Increase temperature:** Set to 0.4-0.5 for more nuanced analysis
2. **Increase retry limits:** Allow more gate check retries
3. **Enable debug mode:** Set `debug_mode: true` for detailed logging

### Speed Up Execution

1. **Enable parallel execution:** Set `parallel_execution: true`
2. **Reduce timeouts:** Lower timeout values for faster failures
3. **Disable metrics:** Set `metrics_collection: false`
"""
        self._write_file("configuration-guide.md", content)

    def generate_development_guide(self):
        """Generate the development guide documentation."""
        content = """# Development Guide

## Overview

This guide covers development practices for contributing to the `biosafety-lab-risk-assessment` skill.

## Project Structure

```
186-biosafety-lab-risk-assessment/
├── assets/              # Static resources, templates
├── config/              # Configuration files
├── references/          # Domain reference documents
├── scripts/             # Automation scripts
├── skills/              # Skill definitions
├── tests/               # Test files
├── tools/               # Python tools
├── logs/                # Log files (gitignored)
└── docs/                # Generated documentation
```

## Development Setup

### Initial Setup

```bash
# Clone repository
git clone https://github.com/972026/186-biosafety-lab-risk-assessment.git
cd 186-biosafety-lab-risk-assessment

# Run setup
bash scripts/setup.sh --dev

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

### Development Dependencies

```bash
# Install development tools
pip install pytest pytest-cov black flake8 mypy
```

## Testing

### Run All Tests

```bash
bash scripts/run_all_tests.sh
```

### Run Specific Test

```bash
# Structural validator
python tools/run_test_scenarios.py

# Knowledge updater tests
python tools/test_knowledge_updater.py
```

### Test Coverage

```bash
pytest --cov=tools --cov-report=html
```

## Code Quality

### Formatting

```bash
# Format Python code
black tools/ tests/

# Check formatting
black --check tools/ tests/
```

### Linting

```bash
# Run flake8
flake8 tools/ tests/

# Run mypy for type checking
mypy tools/
```

## Adding a New Sub-Skill

### 1. Create Skill File

Create `skills/sub-new-skill.md`:

```markdown
---
name: sub-new-skill
description: Brief description of what the skill does
---

## Role & Persona

You are a [role] in the Biosafety & Biocontainment Risk Management domain.

## Workflow

1. Step 1
2. Step 2
3. Step 3

## Tools

- Tool1
- Tool2

## Output Format

```
[Output template]
```

## Quality Gates

- [ ] Gate 1
- [ ] Gate 2
```

### 2. Update Registry

Add to `skills/SKILL.md`:

```markdown
### sub-new-skill

**Input Schema:**
\`\`\`json
{...}
\`\`\`

**Output Schema:**
\`\`\`json
{...}
\`\`\`
```

### 3. Update Configuration

Add to `config/default.json`:

```json
{
  "performance": {
    "token_budget_per_skill": {
      "sub-new-skill": 5000
    }
  }
}
```

### 4. Add Tests

Create test cases in `tests/test-scenarios.md`.

### 5. Update Documentation

Update relevant documentation files.

## Release Process

### Version Bump

1. Update `config/default.json` version
2. Update `README.md` version
3. Update `progression.json` version

### Changelog

Create entry in `CHANGELOG.md`:

```markdown
## [2.0.0] - 2025-01-20

### Added
- New sub-skill: sub-new-skill
- Structured logging system
- Configuration management

### Changed
- Enhanced quality gates
- Improved error handling

### Fixed
- Fixed issue with source timeout
```

### Release

```bash
# Tag release
git tag v2.0.0
git push origin v2.0.0

# Build release
python scripts/build_release.py v2.0.0
```

## Contributing Guidelines

### Pull Request Process

1. Fork repository
2. Create feature branch
3. Make changes with tests
4. Run all tests
5. Submit pull request

### Code Review Checklist

- [ ] Tests pass
- [ ] Code formatted with black
- [ ] No linting errors
- [ ] Documentation updated
- [ ] CHANGELOG updated

### Coding Standards

- Follow PEP 8 for Python code
- Use type hints where appropriate
- Add docstrings to functions
- Keep functions focused and small
- Write tests for new features
"""
        self._write_file("development-guide.md", content)

    def _write_file(self, filename: str, content: str):
        """Write content to a file in the output directory."""
        if self.format in ("markdown", "both"):
            output_path = self.output_dir / f"{filename}"
            output_path.write_text(content, encoding="utf-8")
            print(f"Generated: {output_path}")

        if self.format in ("html", "both"):
            # Convert markdown to HTML (requires markdown library)
            try:
                import markdown
                md = markdown.Markdown(extensions=["tables", "fenced_code"])
                html_content = md.convert(content)
                html_path = self.output_dir / f"{filename.replace('.md', '.html')}"
                html_path.write_text(html_content, encoding="utf-8")
                print(f"Generated: {html_path}")
            except ImportError:
                print("Warning: markdown library not installed, skipping HTML generation")


def main():
    parser = argparse.ArgumentParser(description="Generate documentation")
    parser.add_argument("--output-dir", default="docs/build", help="Output directory")
    parser.add_argument("--format", choices=["markdown", "html", "both"], default="markdown")
    parser.add_argument("--project-root", default=".", help="Project root directory")
    args = parser.parse_args()

    project_root = Path(args.project_root)
    output_dir = Path(args.output_dir)

    generator = DocumentationGenerator(project_root, output_dir, args.format)
    generator.generate_all()

    print(f"\nDocumentation generated in: {output_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
