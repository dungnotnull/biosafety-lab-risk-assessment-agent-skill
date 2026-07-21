# Changelog

All notable changes to the `biosafety-lab-risk-assessment` skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2025-01-20

### Added
- **Structured logging system** (`tools/logger.py`) with JSON output, context preservation, and metrics collection
- **Configuration management** (`config/default.json`, `config/local.json.example`) with schema validation
- **Skill registry documentation** (`skills/SKILL.md`) with comprehensive skill registration, schemas, and validation rules
- **Domain reference documents** in `references/`:
  - WHO LBM4 summary
  - CDC BMBL summary
  - Risk group classification guide
  - BSL standards reference
- **Automation scripts** in `scripts/`:
  - `setup.sh` - Environment setup script
  - `run_all_tests.sh` - Test orchestration script
  - `generate_docs.py` - Documentation generation script
  - `eval_harness.py` - Evaluation harness for testing
- **Evaluation framework** in `tests/eval/`:
  - `test_cases.json` - Formal test definitions (10 scenarios)
  - `assertions.json` - Test assertion definitions (20 assertions)
- **CI/CD workflow** (`.github/workflows/test.yml`) with comprehensive test coverage
- **Output templates** (`assets/templates/output-template.md`) for standardized outputs
- **Upgrade plan** (`UPGRADE-PLAN.md`) documenting the v2.0.0 upgrade process
- **Metrics collection** with performance tracking and execution monitoring
- **Hook system** design for lifecycle management and event emission

### Changed
- **Enhanced skill architecture** with more flexible agent system and modular components
- **Improved error handling** with graceful degradation levels (0-4) and explicit limitation notices
- **Better performance tracking** with token budgeting, context window management, and execution timing
- **Updated quality gates** with clearer definitions and auto-fix procedures
- **Improved documentation** with comprehensive guides and references
- **Enhanced test coverage** from 84 checks to 100+ expected checks

### Improved
- **Production-grade logging** with structured JSON output and metrics collection
- **Configuration-driven behavior** with default and local configuration files
- **Evaluation framework** with formal test cases and automated assertions
- **Documentation generation** with automated markdown and HTML output
- **Development workflow** with CI/CD integration and automated testing

### Technical Details
- **New directories**: `assets/`, `config/`, `references/`, `scripts/`, `logs/`, `tests/eval/`, `.github/`
- **New Python tools**: `logger.py` (structured logging), `eval_harness.py` (evaluation)
- **New shell scripts**: `setup.sh`, `run_all_tests.sh`
- **Schema validation**: JSON schemas for configuration validation
- **Metrics categories**: skill_execution, gate_checks, source_access, errors, performance
- **Test scenarios**: 10 comprehensive scenarios covering all use cases
- **Assertions**: 20 formal assertions across 5 categories

### Migration from v1.0.0
- **No breaking changes** to core skill functionality
- **New optional features** can be adopted incrementally
- **Configuration file** migration recommended but not required
- **Logging system** is backward compatible with existing outputs
- **Test framework** is optional for users but required for CI/CD

## [1.0.0] - 2024-07-11

### Added
- Initial release of `biosafety-lab-risk-assessment` skill
- 5 sub-skills with complete harness execution protocol
- Knowledge pipeline with `tools/knowledge_updater.py`
- Quality gates (U1-U6 universal + G1-G4 domain)
- Multi-language support (English/Vietnamese)
- Graceful degradation system
- 8-file contract compliance
- MIT license for open-source distribution

### Technical Details
- **Phase 0-5 complete** - All development phases finished
- **84/84 validation checks** passing
- **5 sub-skills**: gather-requirements, evidence-collector, core-analysis, knowledge-updater, advisor
- **Knowledge sources**: WHO LBM4, CDC BMBL, academic databases
- **Test coverage**: 5+ scenarios with full gate coverage
- **Production ready**: All validators passing, no placeholders

---

## Version Classification

- **MAJOR version** (X.0.0): Breaking changes, major architectural updates
- **MINOR version** (x.Y.0): New features, backward-compatible changes
- **PATCH version** (x.y.Z): Bug fixes, documentation updates, small improvements

---

## Links

- [GitHub Repository](https://github.com/972026/186-biosafety-lab-risk-assessment)
- [Issue Tracker](https://github.com/972026/186-biosafety-lab-risk-assessment/issues)
- [Skill Library](https://github.com/972026)
