---
title: Pathogen Risk Group Classification Reference
source: WHO CDC NIH
tier: 1
---

# Pathogen Risk Group Classification Reference

## Overview

Pathogen risk groups (RG) are a classification system that categorizes infectious agents based on their relative risk to the individual and the community. This classification system is used globally, with variations between WHO, CDC/NIH, and other national authorities.

---

## WHO Risk Group Classification

### Risk Group 1 (RG1)
**Definition:** No or low individual and community risk

A microorganism that is unlikely to cause human or animal disease.

**Characteristics:**
- Not associated with disease in healthy adult humans
- No risk of community spread
- No requirement for special containment

**Examples:**
- *Bacillus subtilis*
- *Escherichia coli* K-12 strains
- *Saccharomyces cerevisiae* (baker's yeast)
- *Micrococcus luteus*
- *Lactobacillus* spp.

**Containment Level:** BSL-1

---

### Risk Group 2 (RG2)
**Definition:** Moderate individual risk, low community risk

A pathogen that can cause human or animal disease but is unlikely to be a serious hazard to laboratory personnel, the community, livestock, or the environment. Laboratory exposures may cause serious infection, but effective treatment and preventive measures are available, and the risk of spread is limited.

**Characteristics:**
- Can cause disease but is rarely serious
- Effective treatment and prevention available
- Low risk of community transmission
- Moderate individual risk

**Examples:**

| Pathogen | Disease | Notes |
|----------|---------|-------|
| *Staphylococcus aureus* | Skin infections, pneumonia | Common pathogen; antibiotic-resistant strains require additional precautions |
| *Streptococcus pyogenes* | Strep throat, skin infections | Common; treatable with antibiotics |
| *Streptococcus pneumoniae* | Pneumonia, meningitis | Vaccine available |
| Adenovirus | Respiratory illness | Multiple serotypes |
| Hepatitis B virus | Hepatitis | Vaccine available |
| Hepatitis C virus | Hepatitis | No vaccine; treatment available |
| HIV | AIDS | Antiretroviral therapy available |
| Influenza virus (non-avian) | Influenza | Seasonal strains |
| *Salmonella* spp. | Gastroenteritis | Foodborne |
| *Listeria monocytogenes* | Listeriosis | Foodborne |

**Containment Level:** BSL-2

---

### Risk Group 3 (RG3)
**Definition:** High individual risk, low community risk

A pathogen that usually causes serious human or animal disease but does not ordinarily spread from one individual to another. Effective treatment and preventive measures are available.

**Characteristics:**
- Can cause serious or fatal disease
- Low risk of community transmission
- Treatment and prevention usually available
- High individual risk

**Examples:**

| Pathogen | Disease | Notes |
|----------|---------|-------|
| *Mycobacterium tuberculosis* | Tuberculosis | Airborne transmission within lab |
| *Brucella* spp. | Brucellosis | Aerosol transmission risk |
| *Coccidioides* spp. | Coccidioidomycosis | Fungal pathogen; spores are infectious |
| *Blastomyces dermatitidis* | Blastomycosis | Fungal pathogen |
| *Histoplasma capsulatum* | Histoplasmosis | Fungal pathogen |
| *Chlamydia psittaci* | Psittacosis | Avian origin |
| *Rickettsia rickettsii* | Rocky Mountain spotted fever | Tick-borne |
| *Francisella tularensis* | Tularemia | Highly infectious |
| SARS-CoV-2 (culture) | COVID-19 | Virus culture requires BSL-3 |
| MERS-CoV (culture) | MERS | Virus culture requires BSL-3 |
| *Cryptococcus neoformans* | Cryptococcosis | Fungal pathogen |
| *Leptospira interrogans* | Leptospirosis | Zoonotic |

**Containment Level:** BSL-3

---

### Risk Group 4 (RG4)
**Definition:** High individual and community risk

A pathogen that usually causes serious human or animal disease and that can be readily transmitted from one individual to another, directly or indirectly. Effective treatment and preventive measures are not usually available.

**Characteristics:**
- High risk of serious or fatal disease
- Readily transmissible
- No effective treatment or prevention
- High individual AND community risk

**Examples:**

| Pathogen | Disease | Notes |
|----------|---------|-------|
| Ebola virus | Ebola hemorrhagic fever | High fatality rate; no vaccine |
| Marburg virus | Marburg hemorrhagic fever | High fatality rate |
| Lassa virus | Lassa fever | Endemic in West Africa |
| Junin virus | Argentine hemorrhagic fever | Endemic in South America |
| Machupo virus | Bolivian hemorrhagic fever | Endemic in South America |
| Guanarito virus | Venezuelan hemorrhagic fever | Endemic in Venezuela |
| Sabiá virus | Brazilian hemorrhagic fever | Endemic in Brazil |
| Chapare virus | Chapare hemorrhagic fever | Endemic in Bolivia |
| Nipah virus | Nipah virus encephalitis | Zoonotic; high mortality |
| Hendra virus | Hendra virus disease | Zoonotic |
| Crimean-Congo hemorrhagic fever virus | CCHF | Tick-borne; hemorrhagic fever |
| Variola virus (smallpox) | Smallpox | Eradicated; bioterrorism concern |

**Containment Level:** BSL-4

---

## Classification Factors

### Primary Factors for Risk Group Assignment

**1. Pathogenicity**
- Ability to cause disease
- Severity of disease
- Infectious dose

**2. Transmissibility**
- Route of transmission (airborne, droplet, contact, vector)
- R0 (basic reproduction number)
- Environmental stability

**3. Availability of Countermeasures**
- Effective treatment
- Preventive vaccines
- Prophylactic measures

**4. Host Range**
- Human-only vs. zoonotic
- Animal reservoirs
- Vector competence

**5. Genetic Stability**
- Mutation rate
- Antigenic variation
- Potential for recombination

---

## Risk Group Assignment Decision Tree

```
START: Identify the pathogen
│
├─ Can it cause human/animal disease?
│  ├─ NO → RG1
│  └─ YES → Continue
│
├─ Is the disease usually serious or fatal?
│  ├─ NO → RG2
│  └─ YES → Continue
│
├─ Is it readily transmissible between humans?
│  ├─ YES → Check countermeasures
│  │        ├─ Effective treatment/prevention available? → RG3 (with special precautions)
│  │        └─ NO → RG4
│  └─ NO → RG3
```

---

## Special Cases and Considerations

### Modified Organisms

Recombinant or modified organisms may have different risk groups than the wild-type parent:

**Factors to consider:**
- Added virulence factors
- Altered host range
- Antibiotic resistance markers
- Increased environmental stability
- Potential for recombination

**Guideline:** Assign to the higher risk group when uncertainty exists.

### Animal Pathogens

Pathogens that primarily affect animals may still be assigned to risk groups based on:

- Zoonotic potential
- Economic importance
- Veterinary countermeasures
- Presence in the country

### Plant Pathogens

Plant pathogens are generally handled at lower containment unless:

- The organism is a regulated pest
- It produces dangerous toxins
- It has significant economic impact
- No effective control measures exist

---

## International Harmonization

### Comparison of Classification Systems

| Classification System | Risk Groups | Use Cases |
|----------------------|-------------|------------|
| WHO | 4 groups (RG1-4) | International standard |
| CDC/NIH (US) | 4 groups (RG1-4) | United States |
| EU Directive 2000/54/EC | 4 groups (RG1-4) | European Union |
| Australia/NZ | 4 groups (RG1-4) | Australia, New Zealand |
| Singapore | 4 groups (RG1-4) | Singapore |
| Japan | 4 classes (1-4) | Japan |

**Note:** While all systems use 4 groups, the assignment of specific agents may vary between countries. Always follow local regulations.

---

## Risk Group Change Procedures

### Reassessment Criteria

A risk group assignment may be reconsidered when:

- New information about pathogenicity emerges
- Enhanced virulence is documented
- Resistance to treatment develops
- New routes of transmission are identified
- Countermeasures become available (or are lost)

### Process for Reassignment

1. **Gather evidence:** Compile relevant scientific literature
2. **Risk assessment:** Evaluate against classification factors
3. **Expert consultation:** Seek input from biosafety committees
4. **Regulatory review:** Follow national regulatory procedures
5. **Documentation:** Record the rationale for the change

---

## Practical Applications

### For Risk Assessment

When conducting a risk assessment:

1. **Identify the agent:** Determine exact species and strain
2. **Check risk group:** Reference authoritative sources (WHO, CDC)
3. **Verify locally:** Confirm classification with local regulations
4. **Assess procedures:** Consider whether procedures increase risk
5. **Select containment:** Choose appropriate BSL level
6. **Document rationale:** Record the basis for decisions

### For Containment Level Selection

The risk group is the starting point, but other factors may modify the required containment:

**Factors that may increase containment:**
- Large volumes (>100 mL)
- High concentrations of infectious material
- Aerosol-generating procedures
- Animal infections
- Immunocompromised personnel
- Lack of effective countermeasures

**Factors that may allow reduced containment:**
- Attenuated strains
- Safe derivatives (e.g., non-pathogenic mutants)
- Small volumes
- Limited procedures
- Strong evidence of reduced risk

---

## Key Resources

### Authoritative Sources

- **WHO Laboratory Biosafety Manual (LBM4):** https://www.who.int/publications/i/item/9789240011311
- **CDC BMBL 6th Edition:** https://www.cdc.gov/labs/BMBL.html
- **NIH Guidelines:** https://osp.od.nih.gov/biotechnology/research-guidelines

### Agent-Specific Resources

- **CDC Emergency Preparedness & Response:** Agent-specific information
- **Public Health Agency of Canada:** Pathogen safety data sheets
- **European Biosafety Association:** Risk group resources

---

## Quick Reference Card

```
┌─────────┬─────────────────────┬──────────────────────┬────────┐
│   RG    │ Individual Risk     │ Community Risk       │ BSL    │
├─────────┼─────────────────────┼──────────────────────┼────────┤
│ RG1     │ No or low           │ No or low            │ BSL-1  │
│ RG2     │ Moderate            │ Low                  │ BSL-2  │
│ RG3     │ High                │ Low                  │ BSL-3  │
│ RG4     │ High                │ High                 │ BSL-4  │
└─────────┴─────────────────────┴──────────────────────┴────────┘
```

---

**Last Updated:** 2025-01-20
**Version:** 2.0.0
