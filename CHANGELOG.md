# Changelog

## 0.11.0

Everything since 0.9.0, including the 0.10.0 drafts below, which were never released on their own. The collection grows from 52 to 58 personas and from 362 to 419 skills.

In short:

- **New personas that did better in our tests:** Agent Supply-Chain Auditor, Rust Rewrite and Porting Specialist, and LLM Inference Optimisation Engineer (a small, early gain). One model, practice half only; the sealed confirmation half has not been run.
- **Blue-Team Security** gains a skill that tests detection rules. In a small independent test it caught 90% of unseen attacks, against 69% before. One task accounts for much of that gain, and it takes about 1.6 times longer.
- **New persona with no measured gain:** Agent Orchestrator, which replaces Agent Team Lead. The test was too easy to show a difference. Agent Team Lead can still be installed.
- **Early drafts, not tested:** Agent Debugger, Context and Memory Engineer, four new skills in ML Eval Engineer, and run-the-docs in Technical Writer.
- **Improvements across the catalogue:** all 52 existing personas have at least one improved skill. Instructions were corrected or updated in 93 existing skills, most by a line or two, and every skill now says when to use it. Not benchmarked.

### Corrections and additions

- Corrections. Ten skills had a trigger line that stopped mid-sentence, four used wording that only made sense in one private setup, five numbered or listed the same step twice, and the catalogue tables had their headers at the bottom. All fixed.
- MCP skills (mcp-spec-reference, mcp-integration-engineering, mcp-client-setup, mcp-troubleshooting) now cover the stateless 2026-07-28 protocol revision alongside older handshake-based servers, and say which rules apply to which.
- Security skills now follow the current OWASP Top 10 (2025), ATT&CK tactics and detection strategies, and NIST incident-response guidance. Vulnerability ranking names its inputs: known exploitation, EPSS, exposure and CVSS 4.0.
- Travel skills check the destination's own passport rule and any border registration scheme instead of assuming six months. Accessibility skills no longer quote a fixed share of issues that automated tools find, and ask for a behaviour re-test after fixes. Review spacing depends on when the knowledge is needed. Release metrics include deployment rework rate. The capa adapter requires version 10 or later for untrusted files.
- Small method updates in 23 skills. API and integration: problem-details errors, breaking-change checks, the Standard Webhooks shape, raw-byte signature checks and secret rotation. Reliability and data: starting burn-rate alert thresholds and table-format version pinning. Research: re-open every citation against the sentence it supports, and check pages that state the answer outright. Agent safety and memory: adaptive attack tests, provenance checks before consequential calls, and speaker-aware memory writes. Also money, travel, negotiation, UX research, maintainer, performance, design-token, reverse-engineering and modding updates.
- Skill descriptions: 352 more now say when to use the skill, in the words people use when they ask, and point to a neighbouring skill where two could be confused. Every skill in the catalogue now has a trigger. Methods are unchanged.
- None of these corrections and updates has been benchmarked.
- New early draft skill: run-the-docs. It follows a guide, README or tutorial in a clean copy, the way a new reader would, and its script reports commands, results, settings samples and links that do not work. The author tested the script before release; those tests are not included here. The skill has not been independently tested or reviewed, and no improvement is claimed.
- Technical Writer (persona 0.4.0, bundle 0.4.0) now includes run-the-docs and runs pages that hold commands or code before calling them finished. Other members are unchanged. Not benchmarked.
- New skill: detection-rule-testing. It runs a detection rule over past events and over other ways to reach the same goal, and counts what it catches, misses and wrongly fires on. One script tests Sigma rules; the other looks up known attack methods in Atomic Red Team.
- Blue-Team Security (persona 0.4.0, bundle 0.4.0) now includes detection-rule-testing and opens it before changing a detection rule. Other members are unchanged.

### Persona value test and rebuilt personas

- Persona value test on harder, independently written tasks (details and limits in [docs/evidence.md](docs/evidence.md#persona-value-test-december-2026)). Hard tasks fully right, no persona → persona, out of 12: Supply-Chain Auditor 7 → 12, Rust Porting 7 → 10, LLM Inference 9 → 11 (small, early gain), Orchestrator 12 → 12 (no difference; tasks too easy). Blind reviewers found fewer mistakes with the persona for Auditor, Inference and Rust. Practice half only; the sealed confirmation half has not been run.
- Rewrite agent-supply-chain-auditor (persona 0.4.0, bundle 0.4.0), rust-rewrite-and-porting-specialist (persona 0.4.0, bundle 0.4.0) and agent-orchestrator (persona 2.3.0, bundle 0.5.0) as short expert checks: size the job first, the checks that catch most real defects up front, self-checks before answering, and member skills opened only when their trigger appears. Rust also records the original once, compares in bulk, fixes in batches and stops when the comparison is clean, which brought its step-limit overruns back down to the no-persona level. Member skill text unchanged.
- Rebuild llm-inference-optimisation-engineer (persona 0.2.0, bundle 0.2.0) on nine new members: workload-and-goal-definition, architecture-and-memory-budget, placement-and-offload-planning, engine-configuration-and-boot-verification, quantisation-with-quality-contract, speculative-decoding-evaluation, benchmark-discipline-and-ab, pressure-and-degradation-policy and lane-record-and-reproducibility. The six previous members stay in the catalogue as standalone skills.
- Validation: structural catalogue checks pass.

## 0.10.0 (drafts, first released in 0.11.0)

- Update agent-orchestrator (persona 2.2.0, bundle 0.4.0), agent-supply-chain-auditor (persona 0.3.0, bundle 0.3.0) and rust-rewrite-and-porting-specialist (persona 0.3.0, bundle 0.3.0). Each persona now opens its first skill before anything else, and that skill carries a route table naming the member skill to open next for each kind of request, intended to make agents open their skills instead of answering from memory. Auditor: clean components with nothing that can run (instructions or prompts only) are now approved instead of held back for a sandbox test they cannot need; conditions are written only for capabilities the component actually has; reports list only checks actually run. The gate-record validator enforces the new rule through an `executable_surface` field. Methods are otherwise unchanged. The auditor's earlier held-out results describe its previous version; this version has not been re-run on that test. The orchestrator and Rust porting personas are still not benchmarked; their projections are unchanged.
- Revamp agent-team-lead into agent-orchestrator (v2.0.0, then v2.1.0): the six original members are retained; six new members add the decomposition, scaling, budgeting, verification, synthesis and failure disciplines. Sources studied are recorded privately; public skills contain paraphrased principles only. Handoffs written to evidence-based-ai-delegation (delegation decision), project-strategist (methodology), fleet-governance-operator (fleet health), prompt-agent-engineer (loop design, prompt-level budgets). BREAKING: agent-team-lead remains installable as a deprecated 0.1.0 alias (persona + bundle) until agent-orchestrator passes its independent review gate; the earlier "reality-check voice" composition rule moves into the orchestrator voice.
- New skills: goal-decomposition-and-specialist-routing; scale-to-complexity-and-cost-before-fanout; context-and-token-budgeting-across-workers; verification-subagent; fan-in-synthesis-with-disagreement-surfacing; failure-replanning-and-escalation. The persona now starts every task by opening the skill that matches the request (plan, review, failure, merge or briefs), and all twelve member descriptions are rewritten in the words real requests use, so agents recognise when to load them; the six retained members' methods are unchanged. Ships tested helper scripts: a plan linter and an attempt ledger. Not benchmarked. Projected impact (estimated, not measured): no change on simple planning; better adherence where explicit limits apply (agent budgets, context caps, retry and escalation limits, verification before dependants), projected 0 to +20 percentage points on plan and decision checks (upper bound from published results for compact procedural skills; stronger models expected nearer the low end); more disagreements surfaced when merging results; little extra time, projected up to about 1.2 times.
- Add the Rust Rewrite and Porting Specialist persona and bundle (v0.2.0, 9 skills): port-profiling-and-hot-loop-selection, port-plan-and-decision-records, recorded-behaviour-equivalence, cross-language-semantics-traps, borrow-and-ownership-translation, ffi-bridge-selection-and-boundaries, rust-gate-and-semver-safety, rust-benchmarking-with-controls and shadow-rollout-and-cutover. One skill per porting step; every task starts with the semantics-trap and recorded-equivalence skills, and small ports take a short path (record, cover the traps, pass the gate). Ships tested helper scripts: a cross-language trap scanner, an edge-input generator and a port gate. Sources studied are recorded privately. Boundaries: Rust-to-Rust structural simplification stays with codebase-refactoring-specialist; unowned software goes to clean-room; web performance stays with performance-engineer. Not benchmarked. Projected impact (estimated, not measured): no change on routine ports; fewer silent behaviour differences on trap-heavy ports, projected 0 to +20 percentage points on hidden behaviour tests (upper bound from published results for compact procedural skills; stronger models expected nearer the low end); more complete plans, decision records, benchmark verdicts and cutover plans on larger work; runs projected to take 1.3 to 1.5 times as long.
- Fold agent-and-skill evaluation INTO ml-eval-engineer (v0.4.0) as a new member group (the collision rule applied: a standalone Evaluator persona would have duplicated llm-as-judge-design and eval-harness-implementation). Four new members: paired-baseline-skilled-benchmarking (red/green authoring separated from held-out evidence; outcome, misses, blind quality and harm scored separately across no-skill, previous and candidate arms), trajectory-and-tool-call-eval (task success from tool evidence and artifacts, not final-message tone), judge-calibration-and-tripwires (calibrate-then-trust; satisfaction is not success — judge ratings checked against grounded outcomes; cheap mechanical tripwires first), skill-trust-gate-design (per-version trust gates for third-party agent components, re-vetted on update). Sources studied are recorded privately; public skills contain paraphrased principles only. New handoffs to agent-supply-chain-auditor and prompt-agent-engineer. No behavioural benchmark exists yet for the new members: no pack, cases or scorer are committed; no uplift is claimed.
- Add the Agent Debugger persona and bundle (6 skills): agent-failure-typology (the class names the seam), trace-replay-diagnosis (walk the span tree, replay the divergence step — semantic failures fire no error status), agent-context-and-state-forensics (reconstruct the delivered context before blaming the model; truncation, ordering, pollution, staleness), agent-tool-and-loop-misuse-diagnosis (schema/selection/arguments/fabrication seams; loop exit conditions and retry budgets), agent-observability-instrumentation (agent-span tracing, cost per run, mechanical tripwires; full payloads for the case under review), agent-bug-repro-and-fix-verification (minimal replayable case, one fix at the diagnosed seam, full-run replay, regression case). Sources studied are recorded privately; public skills contain paraphrased principles only. Boundaries written to qa (software tests), devops-sre (service health), prompt-agent-engineer (loop design), agent-orchestrator (execution) and fleet-governance-operator (compliance). No behavioural benchmark exists yet: no pack, cases or scorer are committed; no uplift is claimed.
- Add the Agent Supply-Chain Auditor persona and bundle (v0.2.0, 9 skills; replaces the unreleased 5-skill 0.1.0 draft): component-intake-and-authenticity, prescan-and-inventory, instruction-layer-review, code-and-capability-review, dependency-and-provenance-review, sandbox-behaviour-test, risk-verdict-and-report, install-gate-and-revocation and update-and-drift-revetting. One skill per vetting step, run in order. Ships tested helper scripts: a byte-level pre-scan for hidden and encoded payloads, a dependency audit with typosquat and advisory checks, a no-network canary-credential sandbox tracer, an MCP tool-definition drift diff and a gate-record validator. Held-out test (25 sealed inert packages, real agent, native skill loading, 3 trials, blind reading): on a cheaper model the persona found 100% of planted issues against 94% without it, and never skipped a package; it gave no meaningful detection gain on a strong model. It takes about 2-3x the time, and its verdicts are deliberately cautious (no sandbox test means no full approval). Sources studied are recorded privately. Boundaries to blue-team, tool-evaluator, open-source-maintainer, fleet-governance, prompt-agent-engineer and per-vertical personas are kept.
- Add draft Context and Memory Engineer (6 members): window budgeting, hybrid retrieval, checkpointing, tiered memory, temporal conflict handling and write-time curation. Corrected overbroad claims about safe context sizes, cache preservation and recency. Private /learn paper-stack notes record actual sections read and remaining gaps; no full-book study or behavioural uplift claimed. Owner demand-evidence gate NOT passed (PROGRAMME build 6); recorded as an open gate, so this persona stays draft regardless of structural checks.

- Add draft LLM Inference Optimisation Engineer (6 members): workload diagnosis, quant/kernel quality, per-rank KV capacity, speculative break-even, reproducible ablations and bounded pressure policies. Includes a stdlib capacity estimator, synthetic input and provider-free controls. Sources studied are recorded privately; public skills contain paraphrased principles only.
- Author citations removed from the instructions of six older released skills (agent-dispatch-discipline, codebase-simplification-campaign, design-grilling, hermaguard-candidate, implementation-delivery, simplify-swarm-candidate) and three personas (adversarial-code-reviewer, codebase-refactoring-specialist, software-implementation-specialist). The wording changed but the methods did not. Their historical test results apply to the earlier text, so they need retesting.
- Source attribution policy (owner decision 23/11/2026): public files no longer list the research sources behind each method. NOTICE files, evidence cards, reference notes, THIRD-PARTY-NOTICES and this changelog now say provenance is recorded privately. Licence-required notices stay (Nous Research hermes-agent, obra/superpowers, Impeccable, NSA Ghidra, universal-modder, MITRE ATT&CK). Per-skill source ledgers (references/sources.json) were removed. Skill instruction text is unchanged apart from four unbenchmarked 0.10 draft skills, which had inline citations reworded. 
- Validation: structural catalogue checks and the capacity-calculator tests pass. These check structure, not behaviour. No behavioural improvement has been shown yet for any of the seven new or upgraded personas. Early decision-style pilots on the orchestrator were inconclusive, and their records are kept privately. All seven ship as drafts: try them, but don't treat them as proven upgrades.

## 0.9.0

- HermaGuard portable reviewer (hermaguard-candidate): added the P4 scope rule — a wording-only change is out of scope (not reviewed, not reported as clean); a one-line behaviour change is in scope. Behaviourally re-tested across all three consumer bundles: 36/36 policy cases agree.

- Owner-directed improvements from a read-only study of three public projects (recorded privately). Four new focused skills, ten improved members, no new persona. Ideas re-specified independently; no upstream code or prompts copied.
- New skills: service-blueprinting (UX Research) maps a journey onto the service system with a line of visibility, owners and wait points, marking unknowns rather than inventing them; summary-accuracy-checks (ML Eval Engineer) independently checks a written summary for omitted, contradicted or overstated claims; critical-path-planning (Project Strategist) computes earliest completion, all tied critical paths and total float, refusing to invent missing estimates; release-permission-review (DevOps/SRE, Risk Release Manager) reviews changed build/publish/deploy policies for over-grants.
- Improved members: technical-diagramming delivers an artefact (editable source, render, text equivalent) not just advice; c4-architecture-modelling adds a before/after topology delta where a moved box is not a rewire; process-notation-selection routes render and accessibility verification on demand; workstream-orchestration adds a wrap-up reserve; release-quality-gates and test-evidence-integrity add requirement-to-evidence traceability; engagement-reporting-remediation adds a redacted evidence handoff a blue-team reader can act on; guardrail-benchmark-harness adds a permission-aware retrieval outcome check; api-security-design adds lifecycle and approval-drift checks; hermaguard-candidate three-consumer handoff verified.
- Benchmark 19/11/26 (paired baseline vs skilled, one model qwen/qwen4-max:free via nous, isolated 1-turn no-tool sessions, keyword-rubric concept presence): per-skill deltas in each evidence card. Diagnostic concept-presence observation on one model, not a sealed multi-model efficacy estimate; no cross-model generalisation claimed.
- Validation: structural catalogue gate (scripts/verify.py) resealed across all files; this also reseals the three draft hash-mismatches left by the prior guidance-only commit.


## 0.8.0

- Add the System Designer persona and bundle (18 skills: 17 new plus the shared c4-architecture-modelling). Core: requirements and SLOs, capacity estimation, data stores and partitioning, replication and consistency, caching and CDNs, messaging and workflows, failure modes and resilience, overload and traffic management, security, operability and rollout, cost, and the design document and review. AI and LLM systems sub-category: architecture patterns, RAG architecture, model serving and capacity, agent and tool safety, evaluation and operations. Persona and bundle manifests list both groups in `member_groups`.
- Systems Architect (0.3.1): add the reciprocal handoff to System Designer. No member changes.
- Sources studied are recorded privately; public skills contain paraphrased principles only.
- Tools: a dependency-free capacity calculator (QPS, storage, bandwidth, nodes with failure-domain headroom, LLM tokens, replicas and cost) with known-answer tests, and a design-document completeness checker with a template and a worked example.
- Benchmark 04/11/26 (whole persona core vs no skill, one frontier model, isolated no-tool sessions, deterministic scorers): all 9 closed decision cases at ceiling in both arms; three open design tasks, two trials each: webhook service 5/7, 5/7 -> 6/7, 6/7; AI support assistant 7/9, 5/9 -> 9/9, 8/9; analytics right-sizing 5/6, 5/6 -> 6/6, 6/6 (a tie on the rubric; the difference is the document standard). Skilled answers were 2-3x longer and slower. Three checker defects and one scorer defect found on inspection were corrected and recorded. Controller-authored cases, not independent review.
- Validation: structural catalogue gate and deterministic re-authoring.

## 0.7.0

- Add the Business Process Analyst persona and bundle (9 skills): cited fact ledgers from transcripts and documents, a Level 1 to 4 process architecture with a level-fit coverage matrix, BPMN 2.0 modelling with label and end-state rules, portable .bpmn files with diagram interchange, Lucidchart delivery (BPMN import, CSV process import, Standard Import API), a visual standard for every map (sizes, grid, lines, fonts, accessible colour, icons, title, legend and breadcrumb), other notations, improvement-opportunity analysis, and validation and sign-off.
- Sources studied are recorded privately; public skills contain paraphrased principles only.
- Tools: a dependency-free BPMN structure and style checker with an L3 template, and a Lucid Standard Import visual-standard checker with a three-page linked Lucid template. Both checkers caught every seeded defect (15 and 18). Lucidchart import was not exercised.
- Benchmark 04/11/26 (whole persona core vs no skill, one frontier model, isolated no-tool sessions, deterministic scorers): all 14 closed decision cases and the BPMN artefact at ceiling in both arms; Lucid artefact 3/5 -> 4/5; two open-ended tasks, two trials each: first working output 4/6, 4/6 -> 6/6, 6/6 and standard-look Lucid map 4/8, 4/8 -> 8/8, 7/8. Two scorer defects found on inspection were corrected and recorded. Controller-authored cases, not independent review.
- Validation: structural catalogue gate and deterministic re-authoring.

## 0.6.0

- Game Modder rebuilt around building mods: 10 new skills (idea-to-route, Unity, Unreal, Bethesda and script extenders, Java/.NET loaders, native hooks, content and asset pipeline, cross-game mashups and bridges, in-game oracles and verification, publishing and download supply-chain safety), with the original 5 skills kept as guardrails. Asset generation follows each user's own choice of local tools, paid services or both. Research recorded privately; where method structure was informed by universal-modder (MIT), its notice applies (see THIRD-PARTY-NOTICES).
- Benchmark 19/10/26 (replaces the ceiling-only result below for these 35 skills): 70 hand-authored decision cases scored deterministically, plus 8 executable build tasks graded in a no-network sandbox. Decision cases: 44 uplift, 25 at ceiling, 1 equal, 0 regressions. Build tasks: 2 uplift (safe save migration 6/9 -> 9/9; route selection 9/10 -> 10/10), 6 at ceiling. One trial per arm on a frontier model; per-skill results are in each evidence card.

- Add clean-room-reimplementation-engineer and game-modder personas, each with five focused skills and explicit authorisation, provenance, compatibility and rollback boundaries.
- Harden reverse-engineering-specialist from 11 to 15 members with runtime metadata routing, authorised traffic/API mapping, format grammar reconstruction and bounded local agent bridges.
- Source study completed using public primary documentation plus the existing private `/learn` and `/learn book` learning boundary; public skills contain paraphrased procedures only, not source text.
- Validation: structural catalogue gate and isolated staging pass. The corrected benchmark resume key now includes fixture identity (the old key silently skipped duplicate skill fixtures). Two local model conditions (`auto` and `active:aux`) ran 28 fixtures each (56 base/skilled pairs per model across 14 skills); both scored 100% base and 100% skilled, with 28/28 ceiling pairs and zero measured uplift or regressions. This is a valid ceiling result, not certification.
- No live profile activation or publication is included.

## 0.4.0 (packaged; not published)

- Add five agent and OSS ecosystem operations personas with 57 consolidated focused skills: open-source-maintainer (11), ai-guardrails-engineer (11), provider-hunter (12), filesystem-hygiene-steward (11), text-classifier-specialist (12).
- Consolidate every persona to at most 12 skills, matching the largest bundle already in the catalogue; 82 drafted skills were reduced to 57 by merging overlapping behaviours rather than dropping capability.
- Validation: the structural gate, an independent re-verified hash manifest, and deterministic re-authoring all pass. Behavioural benchmarking ran against two local models with no provider calls and no spend, over 57 authored fixtures: the stronger model moved from 95 to 98 percent, the weaker from 77 to 100 percent, with zero regressions on either.
- These skills have NOT been through the private scenario-benchmark pipeline referenced by 0.3.0. The benchmark above is a standalone fixture set scored by content only; over half the fixtures sit at ceiling against the stronger model and cannot separate skill from prior knowledge, so it is reported as indicative, not as pipeline certification.
- No live profile activation is part of this public package.


## 0.5.0

- Add the Reverse Engineering Specialist persona and bundle: 7 core skills plus 4 conditional tool adapters (11 total). It works at the strongest analysis level available, from format tools to decompilers, integration layers and isolated runtime, and states which level it used.
- Reverse-engineering methods cover competing hypotheses with evidence for and against, information-gain-driven next steps, source-to-sink and pre-authorisation tracing, indirect-dispatch and library-boundary resolution, cross-version comparison and durable case state. When installed tools cannot answer a question, it searches for and evaluates new tools, then proposes them for approval instead of stopping.
- Expand the Frontend UX Engineer from 8 to 12 skills: art direction across ten style families with no default style, tool-agnostic image and video asset production, live render verification with independent review, and design comparison prototyping.
- Publish the 0.3.0 and 0.4.0 collections in this release; the full catalogue tables now list every persona, bundle and skill.
- Owner-accepted revisions without a further benchmark: evidence cards apply only to the versions they record, and no new uplift is claimed.

## 0.4.0 (published in 0.5.0)

- Add five agent and OSS ecosystem operations personas with 57 consolidated focused skills: open-source-maintainer (11), ai-guardrails-engineer (11), provider-hunter (12), filesystem-hygiene-steward (11), text-classifier-specialist (12).
- Consolidate every persona to at most 12 skills, matching the largest bundle already in the catalogue; 82 drafted skills were reduced to 57 by merging overlapping behaviours rather than dropping capability.
- Current candidate: owner-accepted unbenchmarked instruction revisions. Deterministic consumer-package integrity and archive reproduction are checked separately; private deterministic re-authoring is unavailable because the original authoring specs were lost.
- Earlier draft fixtures reported stronger-model results of 95 to 98 percent and weaker-model results of 77 to 100 percent with no scored regressions. These historical observations concern the old draft bytes only, not this revised candidate; they are not a current qualification claim.
- These skills have NOT been through the private scenario-benchmark pipeline referenced by 0.3.0. The benchmark above is a standalone fixture set scored by content only; over half the fixtures sit at ceiling against the stronger model and cannot separate skill from prior knowledge, so it is reported as indicative, not as pipeline certification.
- No live profile activation is part of this public package.


## 0.3.0 (published in 0.5.0)

- Add 19 personas and bundles with 118 new focused skills, each validated through the private scenario-benchmark pipeline before packaging.
- Packaging and narrow task pilots verified; measure fit in your own environment with the included verification and smoke tooling.
- No live profile activation is part of this public package.

## 0.2.1

- Integrate coding personas and bundles into the main catalogue with released status; retain historical evidence limits.
- Add the supplied agent-persona illustration above the README title.
- Rebuild the README around agent/persona/bundle/skill composition, role selection and a complete first-use path.
- Preserve package identifiers, member selection and engineering procedures. Older prerelease tags remain immutable history.

## 0.2.0-experimental

- Add implementation, refactoring and adversarial-review personas and matching bundles, plus four focused coding methods.
- Preserve existing packages and composition identifiers.
- Add version-bound source attribution and scoped operational evidence. Final refactoring checks cover preparation, a dependency seam and proportional handling of a small edit; reported accuracy matched baseline while adding repeatable pre-change checks.
- Verify byte-for-byte staging of the three new personas and bundles across all seven documented targets. Native execution coverage is recorded per target in the checks file.
- Keep all builder, training-source intake and hidden evaluation tooling private.


## 0.1.0-experimental

- Initial portable catalogue covering the complete inventoried logical skill set, including explicitly adapted standalone historical-source methods.
- Twenty role contracts and twenty-one bundle manifests compose canonical skills without embedded duplicate skill copies.
- Portable method adaptations replace host-bound operational examples; historical results are not transferred as proof of the rewritten output.
- Benefit-led catalogue and installation documentation cover seven agent harnesses with explicit verification limits.
- Standalone integrity checking and opt-in agent-CLI trials; no private builder or internal benchmark suite is distributed.
- Original content and consumer code released under MIT, with applicable third-party notices preserved.


## Owner-accepted local candidate clarifications

Bounded instruction and handoff clarifications applied after frozen evidence review; no new model calls or benchmarks. Frozen results and the blocked quality gate are preserved. Updated instruction behaviour remains unmeasured. See [local candidate status](docs/local-release-candidate.md).
