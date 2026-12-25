---
name: "capability-evaluation"
description: "Compare existing tools or components and decide keep, repair, replace or retire. Use when consolidating systems, planning a migration, or asking whether something already in place is good enough."
license: "MIT"
---
# Capability Evaluation

## When to use
Deciding whether to keep, repair, replace or retire a capability you already have.

## Method
1. Define the real user capability and its delivery boundary before comparing implementations. An installed package or reachable endpoint is not proof of a useful capability.
2. Inventory existing behaviour, dependencies, ownership, cost and failure modes. Reuse verified components before proposing replacements.
3. Compare keep, repair, replace and retire against the same representative acceptance tasks. Record unsupported assumptions and migration costs.
4. Verify the recommendation with actual artefacts and failure cases. Keep code readiness, deployment readiness and observed user outcomes separate.
5. Present the trade-off and exact approval requested. Do not start a migration or delete the old system during assessment.

## Completion
Return the requested artefact, verified observations, unresolved limits and the next decision. Tool access and action permissions come from the host and user, never from this skill.
