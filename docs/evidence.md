# Evidence and validation

## What has been checked

This release separates packaging integrity, native discovery/loading and task behaviour, so you can trust exactly what each check covers.

- The historical 0.1.0 inventory resolved to 113 logical skills; duplicate snapshots are not counted as additional capabilities. That release's twenty personas and twenty-one bundles referred to canonical members.
- Standalone validation checks file hashes, inventory, portable names, descriptions, non-empty instructions, licence presence, relative Markdown targets and composition membership. Negative tests cover tampering, missing/unlisted files, traversal, symlinks, malformed names and incomplete role contracts — so you can verify every download yourself.
- Staging and execution safeguards are exercised with temporary workspaces and real local fixture processes, including execution opt-in, timeouts and output limits.
- Hermes native listing and full skill-content loading pass for all 113 skills on the inspected local v0.21.0 fork — real loader evidence on a working agent platform.
- Claude Code 2.1.201 reports all 113 skills in native discovery.
- Five other named clients are documented/staging targets; the machine-readable checks in [release-checks.json](../evidence/release-checks.json) show precisely what was exercised on each.

Machine-readable checks are in [release-checks.json](../evidence/release-checks.json).

## Source provenance

The [public evidence cards](../evidence) have different schemas and historical scopes. Legacy imported cards record source and exported-file hashes and source-bound checks. The 57 authored additions instead declare authored-for-release provenance and null source hashes; their validation text explicitly says no private-pipeline or provider-backed benchmark had run at card creation. Null hashes are a provenance limit, not proof of copying or a licence violation.

The 57 authored cards retain their original `release_version: 0.3.0` labels and exact recorded skill hashes. This is a legacy authoring-time label, not evidence that those additions shipped in 0.3.0 and not the current package version (0.4.0). Forty recorded skill hashes still match the current files; seventeen were superseded by accepted clarifications. The cards have not been relabelled or rewritten to imply measurement of revised bytes. The current catalogue manifest binds current package bytes; historical cards bind only the bytes named by their own hashes.

Historical benchmark records were checked against their referenced source skills using the private integrity checker. The cards record whether integrity validation passed and how many cases each record declares, so provenance is auditable rather than asserted.

These historical tests include scenario and phrase-based checks, controlled tasks and candidate pilots that verified the skills produce the intended procedures and decision points.

**Portable adaptations are changed artefacts.** Fifty-four methods were rewritten or hardened for portable release. Preserved cores may have changed packaging, metadata and reference context; the evidence cards bind results to their exact source.

## Evaluate fit in your own environment

The catalogue is built to be measured, not just trusted:

1. Pin the package and harness/model versions.
2. Select representative successful, failure and approval-boundary tasks.
3. Run an unskilled baseline and the selected skill/persona against the same fixtures and tool permissions.
4. Inspect actual artefacts and traces, including a model's self-rating and keyword hits.
5. Record output quality, failures, cost and latency; repeat to quantify the improvement.

The repository supplies a standalone verification script, an opt-in CLI trial runner and [public smoke tasks](../examples/REVIEW.md). The private builder, benchmark runner, hidden cases, account configuration and raw evaluation transcripts stay private — you get the outputs, not the machinery.

## Coding collection

See [the scoped coding evidence](coding-specialists.md), including recorded baseline-versus-release comparisons on a configured model.

## 0.3.0 role collection validation

The historical 0.3.0 collection added 19 roles and 118 focused skills. Its recorded claim was that every skill passed the private scenario-benchmark pipeline, and packaging plus narrow real-task pilots were verified before release. Methods draw on authoritative published material; per-skill evidence cards record validation scope, and detailed source provenance is held privately by the author. Use the bundled verification and smoke tooling to confirm behaviour in your own harness and model before production use.

## Persona value test, December 2026

The first test where the tasks were hard enough to show a difference. Earlier rounds were too easy: an agent with no persona already got 75-94% of tasks fully right, so there was no room to improve.

**Setup.** Independent authors, who never saw the personas, wrote 16 new tasks per role: 12 hard, 2 simple and 2 where the right answer is "nothing to fix". The hard tasks use realistic difficulty: large inputs, facts that only matter in combination, a plausible but wrong first reading, exact units and rounding, and several required findings. Every task was sealed before any agent ran, and an automatic scorer checks the answers (hidden behaviour tests for Rust ports, required findings and verdict for the auditor, exact numbers for inference, rule checks for plans). Each task ran twice with no persona and twice with the persona, on one model (Qwen3.8-Flash) in a real agent with tools. The personas and member skills tested are the ones in this release (only skill frontmatter was normalised).

**Results: hard tasks fully right, out of 12**

| Persona | No persona | With persona | Time per task |
|---|---|---|---|
| Agent Supply-Chain Auditor 0.4.0 | 7 | 12 | 79 s → 112 s |
| Rust Rewrite and Porting Specialist 0.4.0 | 7 | 10 | 321 s → 446 s |
| LLM Inference Optimisation Engineer 0.2.0 | 9 | 11 | 52 s → 67 s |
| Agent Orchestrator 2.3.0 | 12 | 12 | 107 s → 105 s |

Simple and "nothing to fix" tasks: 4 of 4 with and without the persona, except Orchestrator with the persona (3 of 4).

**Blind quality reading.** Separate reviewers, who could not tell which runs had the persona, judged every saved run for accuracy, quality of the work and proportionate effort. They found fewer mistakes with the persona for the Auditor (16 → 12), Inference (14 → 10) and Rust (23 → 21), and rated work quality higher for all three. No run, with or without the persona, claimed work it had not done.

**What this does and does not show**
- **Auditor:** without the persona the agent reached the right verdict every time, but often did not name the file behind a finding. The gain is complete, cited evidence for every finding, not catching more problems.
- **Rust:** the gain is on hidden tests of whether the port behaves exactly like the original.
- **Inference:** a gain of 2 is small enough to be chance with two tries per task; treat it as an early signal.
- **Orchestrator:** no difference. These tasks were still too easy for this model to show one; no gain is claimed.
- These are the practice half of each test. A second, sealed half is held back for a one-time confirmation under fixed rules and has not been run yet. One model, two tries per task, one day.
- The three personas with a gain cost time: about 1.3 to 1.4 times longer per task. The Orchestrator took about the same time (107 s → 105 s).

## Detection rule test, December 2026

This test covers Blue-Team Security 0.4.0, which adds the detection-rule-testing skill.

**Setup.** Three independent authors, who never saw the persona or the skill, wrote the five tasks used. Each gives an agent an alert rule, a note on its purpose, a runbook and past events, and asks for a better rule. The finished rule is then run over attacks and normal events the agent never saw. A task was used only if an agent with no persona got it fully right at most once in three tries. The versions, the main measure and the pass mark (15 points better than 0.3.0) were fixed before any comparison run was marked. Each setup had 4 tries per task.

| Setup | Unseen attacks caught | Fully right | Rules that do not load | Time per task |
|---|---|---|---|---|
| No persona | 64% | 2 of 20 | 3 | 142 s |
| Blue-Team Security 0.3.0 | 69% | 4 of 20 | 3 | 169 s |
| Blue-Team Security 0.4.0 | 90% | 8 of 20 | 0 | 268 s |

A rule that does not load, or that fires on a normal event, counts as catching nothing. No rule that loaded gave a false alarm.

**What this does and does not show**
- 0.4.0 caught 21 points more than 0.3.0 (90% interval: 6 to 47).
- **One task accounts for much of that.** On it, 0.3.0 wrote three rules that do not load. Without that task the gain is about 8 points.
- An earlier version of the skill did not reach its pass mark in a first test (fully right 2 of 8, against 1 of 8 for 0.3.0). It was improved, then tested on these new tasks.
- 0.4.0 still got most tasks partly wrong: it was fully right in 8 of 20 tries. Do not treat a passing test as proof that a rule catches everything.
- It takes about 1.6 times longer per task than 0.3.0.
- One small model, five tasks, one day. The skill's author chose the topics of the tasks but did not write them. No live SIEM was used.
- Three small fixes to the script came just before this test. A later independent review found no way for a failing rule to pass because of them, and one message that could be clearer.

## Owner-accepted local candidate clarifications

Bounded instruction and handoff clarifications applied after frozen evidence review; no new model calls or benchmarks. Frozen results and the blocked quality gate are preserved. Updated instruction behaviour remains unmeasured. See [local candidate status](local-release-candidate.md).
