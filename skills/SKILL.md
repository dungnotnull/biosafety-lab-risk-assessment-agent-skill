---
name: biosafety-lab-risk-assessment-skill-registry
description: Complete skill registration documentation for biosafety-lab-risk-assessment, including skill resolution, execution protocols, input/output schemas, and validation rules.
---

# SKILL.md — Biosafety Lab Risk Assessment Skill Registry

## Purpose

This document serves as the authoritative registry for the `biosafety-lab-risk-assessment` skill system. It defines how skills are registered, resolved, executed, and validated within the harness architecture.

---

## Skill Registration Protocol

### Registration Format

Every skill in this system MUST declare itself using YAML frontmatter:

```yaml
---
name: <skill-identifier>
description: <when-to-trigger + what-it-does>
---
```

**Requirements:**
- `name` MUST be unique across the skill library
- `description` MUST include both triggering context and functional description
- `description` SHOULD be "pushy" to ensure proper triggering (see below)

### Triggering Optimization

Skills trigger based on description matching against user queries. To maximize trigger accuracy:

1. **Be Explicit About Context:** Include specific domain phrases and user scenarios
2. **Use Domain Keywords:** Include terminology that practitioners use
3. **Specify Use Cases:** List concrete situations where the skill applies
4. **Include Adjacent Domains:** Mention related fields that should route to this skill

**Example (Good):**
> Biosafety Risk Assessment for Small Microbiology Research Labs (BSL 1-4) — Biosafety & Biocontainment Risk Management analysis & decision-support harness. Use this skill when the user mentions: lab safety, pathogen risk groups, BSL levels, biosafety cabinet, containment, microbiology lab assessment, spill response, decontamination, biocontainment, WHO LBM, CDC BMBL, laboratory safety audit, or risk assessment for biological agents.

**Example (Too Vague):**
> Biosafety analysis tool.

---

## Skill Resolution & Execution

### Resolution Algorithm

When a query is received:

1. **Parse Query:** Extract key terms and intent from user message
2. **Match Descriptions:** Compare query terms against all skill descriptions
3. **Score Matches:** Calculate relevance score based on:
   - Domain keyword matches (weight: 0.4)
   - Contextual phrase matches (weight: 0.3)
   - Use case alignment (weight: 0.3)
4. **Select Winner:** Choose skill with highest score above threshold
5. **Execute:** Invoke selected skill with parsed inputs

### Execution Protocol

#### Sequential Execution (Default)

```python
execution_flow = [
    "sub-gather-requirements",
    "sub-evidence-collector",
    "sub-core-analysis",
    "sub-knowledge-updater",
    "sub-advisor"
]

for skill_name in execution_flow:
    result = invoke_skill(skill_name, accumulated_context)
    if not result.passed_quality_gate:
        handle_gate_failure(skill_name, result.failures)
    accumulated_context.update(result.outputs)
```

#### Parallel Execution (When Safe)

Some skills can execute in parallel when dependencies allow:

```python
# Example: If multiple independent analyses needed
parallel_skills = [
    ("sub-core-analysis", context_a),
    ("sub-core-analysis", context_b)
]

results = await asyncio.gather(*[
    invoke_skill(name, ctx)
    for name, ctx in parallel_skills
])
```

---

## Input/Output Schemas

### Standard Input Schema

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

### Standard Output Schema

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

---

## Skill-Specific Schemas

### sub-gather-requirements

**Input Schema:**
```json
{
  "raw_user_message": "string",
  "available_inputs": ["file references"],
  "language_hint": "string|null"
}
```

**Output Schema:**
```json
{
  "requirements": {
    "object_of_analysis": "string",
    "scope": "string",
    "timeframe": "string",
    "available_inputs": ["string"],
    "target_audience": "string",
    "language": "en|vi",
    "analysis_type": "standard|minimal|comparison|risk"
  },
  "confirmed": true,
  "questions_asked": ["string"],
  "assumptions_made": ["string"]
}
```

### sub-evidence-collector

**Input Schema:**
```json
{
  "requirements": {},
  "language": "en|vi"
}
```

**Output Schema:**
```json
{
  "evidence_bundle": {
    "current_data": {
      "items": [{"source": "string", "data": "object", "timestamp": "ISO8601"}]
    },
    "authoritative_docs": {
      "items": [{"title": "string", "url": "string", "tier": 1-4}]
    },
    "recent_news": {
      "items": [{"headline": "string", "url": "string", "date": "ISO8601"}]
    },
    "reference_benchmarks": {
      "items": [{"name": "string", "value": "number", "source": "string"}]
    }
  },
  "sources_unavailable": ["string"],
  "degradation_level": 0-4
}
```

### sub-core-analysis

**Input Schema:**
```json
{
  "lab_inventory": {
    "pathogens": [{"name": "string", "activities": ["string"]}],
    "equipment": ["string"],
    "facility_features": ["string"]
  },
  "staff_training": "string",
  "language": "en|vi"
}
```

**Output Schema:**
```json
{
  "risk_assessment": {
    "pathogen_classification": [{"name": "string", "risk_group": 1-4, "rationale": "string"}],
    "containment_level": {"required": 1-4, "current": 1-4, "gap": "string"},
    "primary_barriers": {"bsc_class": "string", "ppe": ["string"], "gaps": ["string"]},
    "secondary_barriers": {"ventilation": "string", "autoclave": "boolean", "gaps": ["string"]},
    "gaps_and_fixes": [{"gap": "string", "fix": "string", "priority": "high|medium|low"}],
    "decontamination": {"autoclave_cycle": "string", "chemicals": ["string"]},
    "incident_response": {"spill": ["string"], "exposure": ["string"]},
    "scenarios": {
      "best": {"description": "string", "probability": "string"},
      "base": {"description": "string", "probability": "string"},
      "worst": {"description": "string", "probability": "string"}
    }
  },
  "sources_used": ["string"]
}
```

### sub-knowledge-updater

**Input Schema:**
```json
{
  "topic_keywords": ["string"],
  "language": "en|vi"
}
```

**Output Schema:**
```json
{
  "knowledge_entries": [
    {
      "title": "string",
      "authors": ["string"],
      "year": 0,
      "venue": "string",
      "doi_url": "string",
      "tier": 1-4,
      "relevance_score": 0.0-10.0,
      "key_finding": "string"
    }
  ],
  "coverage_rating": "comprehensive|partial|minimal",
  "gaps_flagged": ["string"]
}
```

### sub-advisor

**Input Schema:**
```json
{
  "core_analysis": {},
  "evidence_bundle": {},
  "knowledge_entries": [],
  "language": "en|vi"
}
```

**Output Schema:**
```json
{
  "conclusion": {
    "verdict": "Compliant|Conditional|Non-Compliant|High Risk|Inconclusive",
    "confidence": "high|medium|low",
    "rationale": "string"
  },
  "scenarios": {
    "best": {"outcome": "string", "actions": ["string"]},
    "base": {"outcome": "string", "actions": ["string"]},
    "worst": {"outcome": "string", "actions": ["string"]}
  },
  "key_risks": [{"risk": "string", "mitigation": "string", "priority": "high|medium|low"}],
  "evidence_chain": [{"claim": "string", "source": "string", "tier": 1-4}],
  "recommended_actions": [{"action": "string", "urgency": "immediate|short-term|long-term"}],
  "disclosure": {
    "limitations": ["string"],
    "assumptions": ["string"],
    "data_gaps": ["string"]
  }
}
```

---

## Validation Rules

### Schema Validation

All inputs MUST be validated against their schemas before skill execution:

```python
def validate_skill_input(skill_name, input_data):
    schema = get_schema(skill_name, "input")
    errors = validate_json(input_data, schema)
    if errors:
        raise ValidationError(f"Invalid input for {skill_name}: {errors}")
    return True
```

### Quality Gate Validation

Each skill's output MUST pass its quality gate before proceeding:

```python
def validate_quality_gate(skill_name, output_data):
    gate_definitions = get_quality_gates(skill_name)
    failures = []

    for gate in gate_definitions:
        if not gate.check(output_data):
            if gate.auto_fix:
                output_data = gate.auto_fix(output_data)
                if not gate.check(output_data):
                    failures.append(gate.id)
            else:
                failures.append(gate.id)

    return {
        "passed": len(failures) == 0,
        "failures": failures,
        "output": output_data
    }
```

### Output Format Validation

Final outputs MUST match the declared template:

```python
def validate_output_format(output_text, template_sections):
    missing = []
    for section in template_sections:
        if section not in output_text:
            missing.append(section)

    return {
        "valid": len(missing) == 0,
        "missing": missing
    }
```

---

## Skill Interdependencies

### Dependency Graph

```
sub-gather-requirements (no dependencies)
    ↓
sub-evidence-collector (depends on: sub-gather-requirements)
    ↓
sub-core-analysis (depends on: sub-evidence-collector)
    ↓
sub-knowledge-updater (depends on: sub-core-analysis)
    ↓
sub-advisor (depends on: sub-core-analysis, sub-knowledge-updater)
    ↓
main harness quality gate (depends on: all previous)
```

### Circular Dependency Prevention

Skills MUST NOT form circular dependencies. The execution engine will detect and reject:

```
FORBIDDEN:
skill_a → skill_b → skill_a
```

---

## Performance Considerations

### Token Budgeting

Each skill has a recommended token budget:

| Skill | Input Budget | Output Budget | Total Budget |
|-------|-------------|--------------|-------------|
| sub-gather-requirements | 1,000 | 500 | 1,500 |
| sub-evidence-collector | 2,000 | 3,000 | 5,000 |
| sub-core-analysis | 4,000 | 6,000 | 10,000 |
| sub-knowledge-updater | 1,000 | 2,000 | 3,000 |
| sub-advisor | 3,000 | 4,000 | 7,000 |
| **TOTAL** | - | - | **~26,500** |

### Context Window Management

When context approaches limits:
1. Prune older conversation turns
2. Compress accumulated context
3. Maintain quality gate states
4. Preserve essential outputs

---

## Error Recovery

### Retry Strategy

```python
RETRY_LIMITS = {
    "network_error": 3,
    "validation_error": 2,
    "timeout_error": 2,
    "unknown_error": 1
}

def execute_with_retry(skill_name, inputs, max_retries=None):
    retry_count = 0
    last_error = None

    while retry_count < (max_retries or RETRY_LIMITS.get("unknown_error", 1)):
        try:
            return invoke_skill(skill_name, inputs)
        except Exception as e:
            last_error = e
            error_type = classify_error(e)
            max_allowed = RETRY_LIMITS.get(error_type, 1)

            if retry_count >= max_allowed:
                break

            retry_count += 1
            wait_time = 2 ** retry_count  # Exponential backoff
            time.sleep(wait_time)

    raise last_error
```

---

## Versioning

Skill versions follow semantic versioning:

- **MAJOR:** Breaking changes to schemas or execution protocol
- **MINOR:** New features, backward-compatible changes
- **PATCH:** Bug fixes, documentation updates

**Current Version:** 2.0.0

---

## References

- Main harness: `skills/main.md`
- Sub-skills: `skills/sub-*.md`
- Quality gates: Defined in each skill's file
- Evaluation: `tests/eval/test_cases.json`

---

**Last Updated:** 2025-01-20
**Schema Version:** 2.0.0
