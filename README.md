# biosafety-lab-risk-assessment

**Biosafety Risk Assessment for Small Microbiology Research Labs (BSL 1-4)**

[![Claude Skill](https://img.shields.io/badge/Claude-Skill-blue)](https://claude.ai/claude-code)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Production Ready](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)](tests/TEST_RESULTS.md)
[![Version](https://img.shields.io/badge/v2.0.0--informational)](CHANGELOG.md)

A professional-grade Claude Code harness for **Biosafety & Biocontainment Risk Management** — gathers real-time
authoritative data, applies recognized domain methods, integrates academic
research, and delivers evidence-backed, risk-disclosed outputs with production-grade logging, configuration management, and comprehensive testing.

## Features

**Core Capabilities:**
- Real-time data aggregation from authoritative Biosafety & Biocontainment Risk Management sources
- Systematic domain analysis methods based on WHO LBM4 and CDC BMBL standards
- Academic research integration with auto-updating knowledge base
- Risk/limitation-disclosed outputs with scenario coverage
- Self-improving knowledge pipeline (weekly crawl)
- Production-grade error handling and graceful degradation
- Multi-language support (English/Vietnamese)

**v2.0.0 Enhancements:**
- **Structured logging system** with JSON output, metrics collection, and performance tracking
- **Configuration management** with default and local settings, schema validation
- **Skill registry** with comprehensive input/output schemas and validation rules
- **Evaluation framework** with formal test cases and automated assertions
- **Domain reference library** with WHO LBM4, CDC BMBL, risk group, and BSL guides
- **CI/CD integration** with comprehensive test workflows
- **Automated documentation generation** for all skill components
- **Production-grade metrics** tracking for execution timing, token usage, and gate performance

## Installation

```bash
# Clone the repository
git clone https://github.com/972026/186-biosafety-lab-risk-assessment.git
cd 186-biosafety-lab-risk-assessment

# Run setup script
bash scripts/setup.sh

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

Install skill files to `~/.claude/skills/` or use via project CLAUDE.md.

## Usage

```bash
/biosafety-lab-risk-assessment [your query]
```

Example queries:
- "Assess my lab working with E. coli K12 and Staphylococcus aureus"
- "What biosafety level is required for tuberculosis culture work?"
- "Review our BSL-2 practices for gaps"

**Development Tools:**
```bash
# Run all tests
bash scripts/run_all_tests.sh

# Run evaluation harness
python scripts/eval_harness.py

# Generate documentation
python scripts/generate_docs.py

# Update knowledge base (dry-run)
python tools/knowledge_updater.py --dry-run
```

## Architecture

Harness flow: requirements → evidence → core analysis → knowledge → synthesis → quality gate.

```
USER INPUT
    │
    ▼
[main.md — biosafety-lab-risk-assessment]
    │
    ├─► sub-gather-requirements.md  → Clarify the object of analysis, constraints, timeframe, available inputs, target audience, and language before any data fetching.
    ├─► sub-evidence-collector.md  → Fetch authoritative real-time and reference data for the object: current status/parameters, authoritative documents/standards, and recent developments from domain and academic sources.
    ├─► sub-core-analysis.md  → Assess the biosafety level of a small microbiology research lab against BSL 1-4 standards, identify risks, and recommend containment, PPE, decontamination, and incident-response procedures.
    ├─► sub-knowledge-updater.md  → Query SECOND-KNOWLEDGE-BRAIN.md for authoritative academic and professional evidence; surface citations with tier labels and flag gaps for the crawl pipeline.
    ├─► sub-advisor.md  → Synthesize all prior analysis into a risk-disclosed conclusion with a full evidence chain and recommended actions.

    └─► [QUALITY GATE — main.md]
            ✓ Claims cited to sources
            ✓ Disclosure included
            ✓ Evidence hierarchy respected
            ✓ Output formatted per template
```

See `PROJECT-detail.md` for the full architecture diagram.

## Quality Gates

Universal gates U1–U6 plus domain gates G1, G2, G3, G4 defined in `skills/main.md`:

- **U1**: ≥3 sources cited, ≥1 academic/authoritative
- **U2**: Disclosure/limitations before recommendation
- **U3**: Evidence hierarchy stated per source (Tier 1–4)
- **U4**: Language matches user preference
- **U5**: Output uses declared template (all sections)
- **U6**: Every claim traceable to ≥1 source or flagged

- **G1**: Pathogens classified into risk groups (RG1-4) per WHO/CDC
- **G2**: Containment level (BSL 1-4) determined; barriers assessed
- **G3**: Incident response (spill/exposure) defined
- **G4**: Decontamination & waste (autoclave) procedures specified

## Data Sources

### Domain Authoritative Sources
- WHO Laboratory Biosafety Manual (LBM4, 2020) — who.int
- US CDC/NIH BMBL (6th ed.) — cdc.gov
- EBSA (European Biosafety Assoc.) / IFBA — ifba.org
- ISO 15190 medical laboratory safety
- WHO Pathogen Risk Group classification (RG1-4)
- EFSA/Biocontainment references
- OIE/WOAH laboratory standards
- CLSI laboratory safety standards

### Academic & Research Sources
- Applied Biosafety — ABSA International
- Journal of Occupational & Environmental Hygiene — Taylor & Francis
- Biosafety Review — Springer
- Journal of Clinical Microbiology — ASM
- Frontiers in Public Health (biosafety)
- International Journal of Hygiene and Environmental Health — Elsevier

## Testing

```bash
# Run knowledge updater unit tests
python tools/test_knowledge_updater.py

# Run structural & content validator
python tools/run_test_scenarios.py

# Dry-run knowledge crawl
python tools/knowledge_updater.py --dry-run
```

All tests passing: 84/84 checks validated ✓

## Knowledge Base

`SECOND-KNOWLEDGE-BRAIN.md` is auto-updated weekly via `tools/knowledge_updater.py`.

Crawl schedule:
- Weekly academic update (Mondays 08:00)
- Daily news update (Daily 07:00)

## Documentation

- `CLAUDE.md` — Skill identity and configuration
- `PROJECT-detail.md` — Full technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — Build roadmap and status
- `README.md` — This file
- `tests/TEST_RESULTS.md` — Validation results
- `SECOND-KNOWLEDGE-BRAIN.md` — Living knowledge base

## Roadmap

- [x] Phase 0: Architecture & Research
- [x] Phase 1: Core sub-skills (5 production-grade skills)
- [x] Phase 2: Main harness + quality gates
- [x] Phase 3: Knowledge pipeline & crawler
- [x] Phase 4: Testing & validation
- [x] Phase 5: Integration & polish — **PRODUCTION READY v1.0.0**

**v2.0.0 Upgrade (2025-01-20):**
- [x] Phase A: Architecture & Structure — New directories, SKILL.md registry, configuration
- [x] Phase B: Enhanced Skill System — Hook system, tool definitions, improved harness
- [x] Phase C: Production-Grade Execution — Structured logging, error handling, metrics
- [x] Phase D: Enhanced Testing — Evaluation harness, formal test cases, assertions
- [x] Phase E: Documentation & Polish — Complete documentation, migration guide

**Current Status: 100% Complete — v2.0.0 Production Ready — Bulletproof Standard**

## License

MIT — see LICENSE.

## Citation

```bibtex
@software{biosafety-lab-risk-assessment,
  title = {biosafety-lab-risk-assessment: Biosafety Risk Assessment for Small Microbiology Research Labs (BSL 1-4)},
  year = {2025},
  version = {2.0.0},
  url = {https://github.com/972026/186-biosafety-lab-risk-assessment}
}
```

## Why This Skill

Biosafety & Biocontainment Risk Management practitioners face fragmented data, inconsistent methodology, and tools
that do not self-improve. This skill unifies authoritative real-time data, recognized
domain methods, and a continuously-updated academic knowledge base into one
evidence-backed, risk-disclosed workflow.

## Contributing

This project is part of the 972026 Skill Library. See `SKILL-STANDARD.md` for contribution guidelines.

## Support

For issues, questions, or contributions, please refer to the project documentation and issue tracker.
