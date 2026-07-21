# SECOND-KNOWLEDGE-BRAIN.md — Skill 186: biosafety-lab-risk-assessment

> **Living Knowledge Base** — updated by `tools/knowledge_updater.py` on a weekly
> schedule. All entries date-stamped; new entries appended at the bottom.
> Evidence hierarchy: Systematic Review > Meta-Analysis > Guideline/RCT > Cohort > Expert Consensus > News.

---

## 1. Core Concepts & Frameworks

### 1.1 Biosafety & Biocontainment Risk Management — Foundational Methods

### 1.1 Risk groups & BSL
RG1 no/low risk (BSL1); RG2 moderate (BSL2, e.g. E. coli K12, S. aureus); RG3 high (BSL3, e.g. M. tuberculosis, SARS-CoV-2 cultures); RG4 extreme (BSL4, e.g. Ebola). WHO/CDC alignment.
### 1.2 Barriers
Primary: BSC (Class I/II/III), PPE (gloves, lab coat, respirators), safe sharps. Secondary: facility ventilation (directional airflow), negative pressure, sealed penetrations, autoclave, eyewash, doors, pest control.
### 1.3 Risk assessment
WHO LBM4 (evidence- & risk-based, prokaryotic/host/animal); CDC BMBL 5-step; LBM4 flex vs rigid; biorisk management CWA 15793.
### 1.4 Decon & incident
Decon: 70% ethanol, bleach, autoclave (121 C, 15+ min, validation). Spill response: contain, PPE, absorb, disinfect, report. Exposure: first aid, prophylaxis, reporting, sharps injury.

Knowledge categories covered:
- Pathogen risk groups (RG1-4) & containment levels (BSL 1-4)
- Containment principles (primary barriers BSC, PPE; secondary barriers facility)
- Risk assessment methodology (bionavigator approach, LBM4)
- Spill/exposure incident response
- Decontamination & waste management (autoclave)
- Lab design & commissioning

### 1.2 Evidence Hierarchy (this domain)
- **Tier 1**: Systematic review / meta-analysis / official standard (ISO, IAWA, CITES, FSC, WHO, UNESCO…)
- **Tier 2**: Peer-reviewed academic paper / RCT
- **Tier 3**: Industry report / professional association guideline
- **Tier 4**: News / blog / vendor material

---

## 2. Key Research Papers & Standards

| Title | Authors | Year | Venue | DOI/URL | Tier |
|------|---------|------|-------|---------|------|
| WHO Laboratory Biosafety Manual (LBM4) | WHO | 2020 | WHO | who.int/publications/i/item/9789240011311 | 1 |
| Biosafety in Microbiological & Biomedical Labs (BMBL) | CDC/NIH | 2020 | 6th ed. | cdc.gov/bmbl | 1 |
| CWA 15793 biorisk management | CEN | 2011 | CEN | 10.3403/30276789U? | 1 |
| Lab-acquired infections review | Singh | 2011 | J. Occup. Environ. Hyg. | 10.1080/15459624.2011.620577? | 2 |

Authoritative sources registered:
- Applied Biosafety — ABSA International
- Journal of Occupational & Environmental Hygiene — Taylor & Francis
- Biosafety Review — Springer
- Journal of Clinical Microbiology — ASM
- Frontiers in Public Health (biosafety)
- International Journal of Hygiene and Environmental Health — Elsevier

---

## 3. State-of-the-Art Methods & Tools

State of the art: risk-based biosafety (LBM4), molecular pathogen characterization for RG assignment, computational fluid dynamics for lab airflow, real-time BSC certification, automated decon, digital biorisk registries. Crawl targets: Appl. Biosafety, J. Occup. Environ. Hyg., Biosafety Rev., J. Clin. Microbiol.

---

## 4. Authoritative Data Sources

### 4.1 Domain authoritative sources
- WHO Laboratory Biosafety Manual (LBM4, 2020) — who.int
- US CDC/NIH BMBL (6th ed.) — cdc.gov
- EBSA (European Biosafety Assoc.) / IFBA — ifba.org
- ISO 15190 medical laboratory safety
- WHO Pathogen Risk Group classification (RG1-4)
- EFSA/Biocontainment references
- OIE/WOAH laboratory standards
- CLSI laboratory safety standards

### 4.2 Academic & research sources
- Applied Biosafety — ABSA International
- Journal of Occupational & Environmental Hygiene — Taylor & Francis
- Biosafety Review — Springer
- Journal of Clinical Microbiology — ASM
- Frontiers in Public Health (biosafety)
- International Journal of Hygiene and Environmental Health — Elsevier

---

## 5. Analytical Frameworks

Knowledge categories covered:
- Pathogen risk groups (RG1-4) & containment levels (BSL 1-4)
- Containment principles (primary barriers BSC, PPE; secondary barriers facility)
- Risk assessment methodology (bionavigator approach, LBM4)
- Spill/exposure incident response
- Decontamination & waste management (autoclave)
- Lab design & commissioning

Cross-reference the sub-skill workflows in `skills/*.md` for the domain methods applied at each step. The fixed bookends (requirements â†’ evidence â†’ knowledge â†’ synthesis â†’ quality gate) are mandatory; the core analysis sub-skills implement the domain-specific methods.

---

## 6. Self-Update Protocol

- **Crawl pipeline:** `tools/knowledge_updater.py`
- **Schedule:** weekly academic (Mondays 08:00) + daily news (07:00); documented in `CLAUDE.md`
- **Dedup:** SHA256 of DOI/URL (case/whitespace-insensitive)
- **Scoring:** composite 0â€“10 = recency(0.4) + keyword_relevance(0.4) + citation_count(0.2)
- **Crawl targets:** ArXiv categories []; Semantic Scholar keyword clusters; RSS feeds []
- **Gap-fill:** sub-knowledge-updater flags missing values as crawl queries
- **Append rule:** new entries appended under Section 7 with date stamp + relevance score

---

## 7. Knowledge Update Log

_(Appended automatically by the crawl pipeline. Baseline seeded with the references in Section 2.)_
