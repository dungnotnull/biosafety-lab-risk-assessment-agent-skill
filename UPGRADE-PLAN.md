# UPGRADE-PLAN.md — Skill 186: biosafety-lab-risk-assessment

## Upgrade to Bulletproof Production-Grade Standard

### Executive Summary

This document outlines the comprehensive upgrade plan for `biosafety-lab-risk-assessment` from its current production-ready state (v1.0.0) to a bulletproof, production-grade, open-source standard with enhanced architecture, flexible agent system, and comprehensive testing.

---

## Current Status (v1.0.0)

**Strengths:**
- ✓ All 8-file contract requirements met
- ✓ Basic skill architecture with 5 sub-skills
- ✓ Knowledge pipeline functional with crawl
- ✓ Test validators passing (84/84 checks)
- ✓ MIT License for open-source distribution

**Limitations to Address:**
- Missing specialized directories (scripts/, references/, assets/, config/)
- No structured logging system
- Limited hook system for lifecycle management
- No SKILL.md registry documentation
- Basic test coverage could be enhanced
- No CI/CD configuration
- Limited evaluation harness

---

## Upgrade Architecture

### New Directory Structure

```
186-biosafety-lab-risk-assessment/
├── assets/                      # NEW: Static resources
│   ├── diagrams/               # System architecture diagrams
│   ├── templates/              # Output templates (Markdown, HTML)
│   └── schemas/                # JSON schemas for validation
├── config/                      # NEW: Configuration management
│   ├── default.json            # Default settings
│   ├── local.json.example      # Local config template
│   └── validation/             # Schema validation rules
├── references/                  # NEW: Domain knowledge base
│   ├── who-lbm4-summary.md     # WHO LBM4 reference summary
│   ├── cdc-bmbl-summary.md     # CDC BMBL reference summary
│   ├── risk-group-classification.md
│   └── bsl-standards-reference.md
├── scripts/                     # NEW: Automation scripts
│   ├── setup.sh                # Environment setup
│   ├── run_all_tests.sh        # Test orchestration
│   ├── generate_docs.py        # Documentation generation
│   └── eval_harness.py         # Evaluation harness
├── logs/                        # NEW: Structured logging
│   └── .gitkeep
├── skills/                      # EXISTING: Enhanced
│   ├── SKILL.md                # NEW: Skill registry
│   ├── main.md                 # Enhanced main harness
│   └── sub-*.md                # Enhanced sub-skills
├── tests/                       # EXISTING: Enhanced
│   ├── test-scenarios.md       # Existing
│   ├── TEST_RESULTS.md         # Existing
│   └── eval/                   # NEW: Evaluation framework
│       ├── test_cases.json     # Formal test definitions
│       └── assertions.json     # Test assertions
├── tools/                       # EXISTING: Enhanced
│   ├── knowledge_updater.py    # Existing
│   ├── test_knowledge_updater.py  # Existing
│   ├── run_test_scenarios.py   # Existing
│   └── NEW: logger.py          # NEW: Structured logging
├── .github/                     # NEW: CI/CD workflows
│   └── workflows/
│       └── test.yml            # GitHub Actions
├── CLAUDE.md                    # Existing
├── PROJECT-detail.md           # Existing
├── PROJECT-DEVELOPMENT-PHASE-TRACKING.md  # To be updated
├── README.md                    # To be updated
├── SECOND-KNOWLEDGE-BRAIN.md   # Existing
├── requirements.txt            # Existing
├── LICENSE                     # Existing
├── .gitignore                  # Existing
├── progression.json            # To be updated
└── UPGRADE-PLAN.md             # This file
```

---

## Upgrade Phases

### Phase A: Architecture & Structure (4-6 hours)

**A1. Create new directories**
- [ ] Create `assets/` with subdirectories
- [ ] Create `config/` with schema validation
- [ ] Create `references/` with domain summaries
- [ ] Create `scripts/` with automation
- [ ] Create `logs/` for structured logging
- [ ] Create `tests/eval/` for evaluation framework

**A2. SKILL.md registry**
- [ ] Create `skills/SKILL.md` documenting:
  - Skill registration protocol
  - Input/output JSON schemas
  - Skill resolution and execution
  - Validation rules

**A3. Configuration management**
- [ ] Create `config/default.json` with:
  - LLM parameters (temperature, max_tokens)
  - Source timeouts and retry limits
  - Feature flags
  - Domain-specific thresholds
- [ ] Create `config/local.json.example` template

**A4. References base**
- [ ] Write WHO LBM4 summary reference
- [ ] Write CDC BMBL summary reference
- [ ] Write risk-group classification guide
- [ ] Write BSL standards reference

**A5. Assets and templates**
- [ ] Create architecture diagrams
- [ ] Create output templates (Markdown, HTML)
- [ ] Create JSON schemas for validation

---

### Phase B: Enhanced Skill System (6-8 hours)

**B1. Hook system**
- [ ] Design hook interfaces:
  - `on_skill_start(skill_name, inputs)`
  - `on_skill_complete(skill_name, outputs)`
  - `on_skill_error(skill_name, error)`
  - `on_gate_check(gate_id, result)`
  - `on_data_fetch(source, status)`
- [ ] Implement hook registry
- [ ] Create hook examples in `references/hooks.md`

**B2. Tool definitions**
- [ ] Define JSON schemas for all tools:
  - WebSearch input/output
  - WebFetch input/output
  - Skill invocation
  - Read/Write operations
- [ ] Document tool execution handlers
- [ ] Create tool validation tests

**B3. Enhanced main harness**
- [ ] Improve `skills/main.md` with:
  - Better error recovery
  - Enhanced graceful degradation
  - Performance tracking
  - Token optimization

**B4. Sub-skill improvements**
- [ ] Enhance all 5 sub-skills with:
  - More specific output formats
  - Better error handling
  - Enhanced quality gates
  - Performance hints

---

### Phase C: Production-Grade Execution (6-8 hours)

**C1. Structured logging**
- [ ] Create `tools/logger.py` with:
  - Log levels (DEBUG, INFO, WARN, ERROR)
  - Structured JSON output
  - Context preservation
  - Performance metrics
- [ ] Integrate logging into all tools
- [ ] Create log rotation config

**C2. Error handling enhancement**
- [ ] Implement error classification:
  - Recoverable vs non-recoverable
  - User-visible vs internal
  - Timeout vs validation vs execution
- [ ] Add retry logic with exponential backoff
- [ ] Implement circuit breaker for external calls

**C3. Performance optimization**
- [ ] Token usage tracking
- [ ] Context window management
- [ ] Caching strategy for repeated calls
- [ ] Parallel execution where safe

**C4. Monitoring & metrics**
- [ ] Add execution time tracking
- [ ] Add source success/failure rates
- [ ] Add gate pass/fail rates
- [ ] Create metrics dashboard schema

---

### Phase D: Enhanced Testing (8-10 hours)

**D1. Evaluation harness**
- [ ] Create `scripts/eval_harness.py`:
  - Load test cases from JSON
  - Execute with and without skill
  - Generate comparison reports
  - Calculate metrics (accuracy, completeness)

**D2. Formal test definitions**
- [ ] Create `tests/eval/test_cases.json`:
  - 10+ realistic scenarios
  - Input/output pairs
  - Expected verdicts
  - Gate coverage matrix

**D3. Assertion framework**
- [ ] Create `tests/eval/assertions.json`:
  - Output structure assertions
  - Content quality assertions
  - Evidence citation assertions
  - Disclosure presence assertions

**D4. CI/CD integration**
- [ ] Create `.github/workflows/test.yml`:
  - Run on push and PR
  - Execute all tests
  - Validate 8-file contract
  - Check documentation coverage

**D5. Test documentation**
- [ ] Document test execution procedure
- [ ] Create test coverage report
- [ ] Update TEST_RESULTS.md with new metrics

---

### Phase E: Documentation & Polish (4-6 hours)

**E1. Documentation updates**
- [ ] Update README.md with new features
- [ ] Update CLAUDE.md with new architecture
- [ ] Update PROJECT-detail.md with enhanced design
- [ ] Create CONTRIBUTING.md

**E2. Migration guide**
- [ ] Create MIGRATION.md for v1.0 to v2.0
- [ ] Document breaking changes
- [ ] Provide migration examples

**E3. Final validation**
- [ ] Run all validators
- [ ] Execute evaluation harness
- [ ] Generate test coverage report
- [ ] Update progression.json to v2.0.0

---

## Success Criteria

- [ ] All new directories created with proper structure
- [ ] SKILL.md registry complete with schemas
- [ ] Hook system functional and documented
- [ ] Structured logging integrated everywhere
- [ ] Evaluation harness passing with >90% scores
- [ ] CI/CD workflow functional
- [ ] All documentation updated
- [ ] All tests passing (100+ checks)
- [ ] Zero placeholders, 100% functional code

---

## Version Target

**Target Version:** v2.0.0 (Production-Grade Bulletproof)

**Release Criteria:**
- All phases A-E complete
- All success criteria met
- Documentation complete
- Tests passing at 100%
- Ready for open-source release

---

## Implementation Priority

1. **High Priority:** Phase A (structure), Phase C (logging)
2. **Medium Priority:** Phase B (skill system), Phase D (testing)
3. **Standard Priority:** Phase E (documentation)

---

## Notes

- Focus on production-grade quality over speed
- Maintain backward compatibility where possible
- Document all breaking changes
- Ensure all code is functional (no placeholders)
- Follow the 972026 skill library standards

---

**Last Updated:** 2025-01-20
**Status:** In Planning
**Next Phase:** Phase A - Architecture & Structure
