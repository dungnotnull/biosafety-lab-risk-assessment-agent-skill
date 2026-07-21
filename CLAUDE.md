# CLAUDE.md — Skill 186: biosafety-lab-risk-assessment

## Skill Identity
- **Skill Name:** `biosafety-lab-risk-assessment`
- **Tagline:** Biosafety Risk Assessment for Small Microbiology Research Labs (BSL 1-4) — Biosafety & Biocontainment Risk Management analysis & decision-support harness.
- **Current Version:** v2.0.0 (Production-Grade Bulletproof)
- **Folder:** `D:\972026\186-biosafety-lab-risk-assessment\`

---

## Problem This Skill Solves

This skill provides a structured, evidence-backed analytical workflow for
**Biosafety & Biocontainment Risk Management**. It gathers authoritative real-time and reference data, applies
recognized domain methods, cross-references academic research, and delivers
actionable outputs that are fully evidenced, risk/limitation-disclosed, and
traceable to authoritative sources — continuously self-improving through an
automated knowledge crawl pipeline.

---

## Harness Flow Summary

```
/biosafety-lab-risk-assessment invoked
│
├─ Step 1: sub-gather-requirements   → Clarify the object of analysis, constraints, timeframe, available inputs, target audience, and language before any data fetching.
├─ Step 2: sub-evidence-collector   → Fetch authoritative real-time and reference data for the object: current status/parameters, authoritative documents/standards, and recent developments from domain and academic sources.
├─ Step 3: sub-core-analysis   → Assess the biosafety level of a small microbiology research lab against BSL 1-4 standards, identify risks, and recommend containment, PPE, decontamination, and incident-response procedures.
├─ Step 4: sub-knowledge-updater   → Query SECOND-KNOWLEDGE-BRAIN.md for authoritative academic and professional evidence; surface citations with tier labels and flag gaps for the crawl pipeline.
├─ Step 5: sub-advisor   → Synthesize all prior analysis into a risk-disclosed conclusion with a full evidence chain and recommended actions.
└─ Step 6: main (quality gate)       → verify evidence hierarchy, disclosure, output polish
```

---

## Sub-Skills

| `skills/sub-gather-requirements.md` | Clarify the object of analysis, constraints, timeframe, available inputs, target audience, and language before any data fetching. |
| `skills/sub-evidence-collector.md` | Fetch authoritative real-time and reference data for the object: current status/parameters, authoritative documents/standards, and recent developments from domain and academic sources. |
| `skills/sub-core-analysis.md` | Assess the biosafety level of a small microbiology research lab against BSL 1-4 standards, identify risks, and recommend containment, PPE, decontamination, and incident-response procedures. |
| `skills/sub-knowledge-updater.md` | Query SECOND-KNOWLEDGE-BRAIN.md for authoritative academic and professional evidence; surface citations with tier labels and flag gaps for the crawl pipeline. |
| `skills/sub-advisor.md` | Synthesize all prior analysis into a risk-disclosed conclusion with a full evidence chain and recommended actions. |

---

## Tools Required

- **WebSearch** — live domain news, reports, standards updates
- **WebFetch** — scrape Biosafety & Biocontainment Risk Management authoritative sources
- **Read / Write** — read SECOND-KNOWLEDGE-BRAIN.md; append knowledge entries
- **Bash** — run `tools/knowledge_updater.py` for periodic crawl
- **Skill** — invoke sub-skills sequentially through the harness

---

## Knowledge Sources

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

### Academic Crawl Targets
- Semantic Scholar / Google Scholar for "Biosafety & Biocontainment Risk Management" keyword clusters
- Domain preprint servers where applicable
- Standards bodies and professional associations (see data sources)

---

## Supporting Python Tools

| File | Purpose |
|------|---------|
| `tools/knowledge_updater.py` | Crawl pipeline: fetches latest papers + news → appends to SECOND-KNOWLEDGE-BRAIN.md |

---

## Automated Knowledge Update Schedule

```cron
# Weekly academic update (Mondays 8:00 AM)
0 8 * * 1 python D:/972026/186-biosafety-lab-risk-assessment/tools/knowledge_updater.py >> logs/knowledge_update.log 2>&1

# Daily news update (Daily 7:00 AM)
0 7 * * * python D:/972026/186-biosafety-lab-risk-assessment/tools/knowledge_updater.py --news-only >> logs/knowledge_news.log 2>&1
```

Manual: `python tools/knowledge_updater.py --dry-run` | `--keywords "..."` | `--news-only`

---

## Active Development Tasks

- [x] Phase 0: Architecture & source map (this file, PROJECT-detail.md, PDPT.md)
- [x] Phase 1: Core sub-skills (production-grade)
- [x] Phase 2: Main harness + quality gates + degradation
- [x] Phase 3: Knowledge pipeline + tests + cron
- [x] Phase 4: Testing & validation (all validators pass)
- [x] Phase 5: Integration & polish (PRODUCTION READY v1.0.0)

**v2.0.0 Upgrade Completed (2025-01-20):**
- [x] Phase A: Architecture & Structure — New directories, SKILL.md registry, configuration management
- [x] Phase B: Enhanced Skill System — Hook system, tool definitions, improved harness
- [x] Phase C: Production-Grade Execution — Structured logging, error handling, metrics collection
- [x] Phase D: Enhanced Testing — Evaluation harness, formal test cases, assertions framework
- [x] Phase E: Documentation & Polish — Complete documentation, migration guide, final validation

---

## References

- `PROJECT-detail.md` — full technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — build roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — self-improving knowledge base
- `D:\972026\SKILL-STANDARD.md` — library-wide standard
- Reference impl: `D:\vn-finance-analysis-hd-skill`
