---
name: "audit-engine"
description: "Run a systematic, read-only audit of workflows, services, skills or automations and rank evidenced findings. Use when asked to audit, health-check or find what is broken across a set of components."
license: "MIT"
---
# Audit Engine

## When to use
Auditing a set of workflows, services, skills or automations and returning ranked, evidenced findings.

## Method
1. State the decision the audit supports, approved read scope and time window. Inventory actual components and dependencies before sampling.
2. Compare documented intent, runtime configuration and observed behaviour. Treat earlier reports as leads to verify, not current proof.
3. For each finding record exact source, reproducible evidence, severity rationale, affected scope and a minimal corrective action. Separate observation from inference.
4. Prioritise failures by user impact, likelihood and reversibility, not by the number of warnings. Include counterevidence and unexamined areas.
5. Do not mutate audited targets without separate approval. Finish with an actionable verdict, ownership and explicit limits on coverage.

## Completion
Return the requested artefact, verified observations, unresolved limits and the next decision. Tool access and action permissions come from the host and user, never from this skill.
