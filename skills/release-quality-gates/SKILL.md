---
name: "release-quality-gates"
description: "Decide whether a change is ready to ship by checking evidence against each release promise. Use when asked if an app, feature or automation is ready to release, or to define its quality gates."
license: "MIT"
---
# Release Quality Gates

## When to use
Deciding whether an app, feature or automation is ready to release, or defining the gates it must pass.

## Method
1. Choose verification depth from consequence and reversibility. Separate instruction review, implementation checks, deployment readiness and post-deploy verification.
2. Require traceable acceptance criteria and evidence at the actual delivery boundary: tests, executable artefacts, installed loader behaviour or exact remote readback as appropriate.
3. Report gates as pass, fail, blocked, not-run or not-applicable with reasons. Do not silently convert missing evidence into pass.
4. Fix verified defects and rerun affected checks. Distinguish independent review from author self-review and preserve unresolved risks.
5. Approval to build is not approval to deploy. Release only the exact reviewed version with a rollback path and explicitly authorised activation.

## Requirement traceability
For each release promise, link its source, the requirement, what implements it, and which
check verified it at the release boundary. An implemented requirement with no test is
`unverified`, not passed. A passing test of an unrelated requirement does not count. Only a
matching check at the reviewed revision counts. The traceability table is evidence, not
merge authority.

## Completion
Return the requested artefact, verified observations, unresolved limits and the next decision. Tool access and action permissions come from the host and user, never from this skill.
