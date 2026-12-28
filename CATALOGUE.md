# Catalogue

Choose a persona for a dedicated role, a bundle for its member skills, or a focused skill for one task. Evidence and platform coverage are documented separately. Release 0.9.0 included owner-accepted revisions; historical card labels are not current qualification claims. See [evidence scope](docs/evidence.md) and [added-skill provenance limits](docs/added-skill-provenance.md).

## New in 0.11.0

- Persona value test: Supply-Chain Auditor 0.4.0, Rust Porting 0.4.0, LLM Inference 0.2.0 and Orchestrator 2.3.0 rewritten as short expert checks; see [evidence](docs/evidence.md#persona-value-test-december-2026).
- Rebuilt LLM Inference members: [workload-and-goal-definition](skills/workload-and-goal-definition/SKILL.md) · [architecture-and-memory-budget](skills/architecture-and-memory-budget/SKILL.md) · [placement-and-offload-planning](skills/placement-and-offload-planning/SKILL.md) · [engine-configuration-and-boot-verification](skills/engine-configuration-and-boot-verification/SKILL.md) · [quantisation-with-quality-contract](skills/quantisation-with-quality-contract/SKILL.md) · [speculative-decoding-evaluation](skills/speculative-decoding-evaluation/SKILL.md) · [benchmark-discipline-and-ab](skills/benchmark-discipline-and-ab/SKILL.md) · [pressure-and-degradation-policy](skills/pressure-and-degradation-policy/SKILL.md) · [lane-record-and-reproducibility](skills/lane-record-and-reproducibility/SKILL.md)
- New early draft skill: [run-the-docs](skills/run-the-docs/SKILL.md) (Technical Writer).
- Corrections across the catalogue, and every skill now says when to use it; see the [changelog](CHANGELOG.md).

### Added in the 0.10.0 drafts, first released here

- [agent-orchestrator](personas/agent-orchestrator/PERSONA.md) · [bundle](bundles/agent-orchestrator/bundle.json) (12 skills: 6 retained, 6 new) · supersedes the deprecated [agent-team-lead](personas/agent-team-lead/PERSONA.md) alias (0.1.0, kept installable)
- [rust-rewrite-and-porting-specialist](personas/rust-rewrite-and-porting-specialist/PERSONA.md) · [bundle](bundles/rust-rewrite-and-porting-specialist/bundle.json) (9 skills)
- [ml-eval-engineer](personas/ml-eval-engineer/PERSONA.md) · [bundle](bundles/ml-eval-engineer/bundle.json) (11 skills: 7 retained, 4 new) - already released, extended here; the 4 new skills are an early draft, rebuild pending
- [agent-debugger](personas/agent-debugger/PERSONA.md) · [bundle](bundles/agent-debugger/bundle.json) (6 skills) - early draft, rebuild pending
- [agent-supply-chain-auditor](personas/agent-supply-chain-auditor/PERSONA.md) · [bundle](bundles/agent-supply-chain-auditor/bundle.json) (9 skills)
- [context-and-memory-engineer](personas/context-and-memory-engineer/PERSONA.md) · [bundle](bundles/context-and-memory-engineer/bundle.json) (6 skills) - early draft, rebuild pending
- [llm-inference-optimisation-engineer](personas/llm-inference-optimisation-engineer/PERSONA.md) · [bundle](bundles/llm-inference-optimisation-engineer/bundle.json) (9 skills; rebuilt in 0.11.0)
- [context-and-token-budgeting-across-workers](skills/context-and-token-budgeting-across-workers/SKILL.md) · [evidence](evidence/context-and-token-budgeting-across-workers.json)
- [failure-replanning-and-escalation](skills/failure-replanning-and-escalation/SKILL.md) · [evidence](evidence/failure-replanning-and-escalation.json)
- [fan-in-synthesis-with-disagreement-surfacing](skills/fan-in-synthesis-with-disagreement-surfacing/SKILL.md) · [evidence](evidence/fan-in-synthesis-with-disagreement-surfacing.json)
- [goal-decomposition-and-specialist-routing](skills/goal-decomposition-and-specialist-routing/SKILL.md) · [evidence](evidence/goal-decomposition-and-specialist-routing.json)
- [scale-to-complexity-and-cost-before-fanout](skills/scale-to-complexity-and-cost-before-fanout/SKILL.md) · [evidence](evidence/scale-to-complexity-and-cost-before-fanout.json)
- [verification-subagent](skills/verification-subagent/SKILL.md) · [evidence](evidence/verification-subagent.json)

## New in 0.9.0

Owner-directed improvements from a read-only study of three public projects (recorded privately). Four new focused skills and ten improved members; no new persona. Paired diagnostic benchmark on one model (concept-presence rubric); see each evidence card. Not a sealed multi-model efficacy claim.

- New: [service-blueprinting](skills/service-blueprinting/SKILL.md) (UX Research), [summary-accuracy-checks](skills/summary-accuracy-checks/SKILL.md) (ML Eval Engineer), [critical-path-planning](skills/critical-path-planning/SKILL.md) (Project Strategist), [release-permission-review](skills/release-permission-review/SKILL.md) (DevOps/SRE, Risk Release Manager).
- Improved: technical-diagramming (advice to delivery), c4-architecture-modelling (before/after topology delta), process-notation-selection (render/accessibility routing), workstream-orchestration (wrap-up reserve), release-quality-gates and test-evidence-integrity (requirement traceability), engagement-reporting-remediation (redacted evidence handoff), guardrail-benchmark-harness (permission-aware retrieval outcome), api-security-design (lifecycle/approval drift), hermaguard-candidate (three-consumer handoff).

## Personas

| Persona | Purpose | Members |
|---|---|---|
| [accessibility-engineer](personas/accessibility-engineer/PERSONA.md) | Audit accessibility and verify keyboard and screen-reader flows. | 6 |
| [adversarial-code-reviewer](personas/adversarial-code-reviewer/PERSONA.md) | Find reproducible correctness and security defects without editing the reviewed code. | 3 |
| [agent-orchestrator](personas/agent-orchestrator/PERSONA.md) | Turn a goal into a routed, budgeted, verified multi-agent plan and merge the results honestly: decompose, route, scale to complexity, surface disagreement, re-plan on failure with evidence. Short expert checks up front (limits, shared-input costs, exact maths, verification before dependants); skills opened only when needed. | 12 |
| [agent-supply-chain-auditor](personas/agent-supply-chain-auditor/PERSONA.md) | Vet third-party agent components before install and on every update: short expert checks up front (read every file, trace each value, diff resolved artefacts, cite file and line), with pre-scan, sandbox and gate-record skills when needed. Approves clean, inert components. Measured: 7 → 12 of 12 hard tasks fully right. | 9 |
| [agent-debugger](personas/agent-debugger/PERSONA.md) | Diagnose why a live agent run misbehaved: classify the failure, replay the trace, fix one seam, verify the fix. Early draft, rebuild pending. | 6 |
| [ai-guardrails-engineer](personas/ai-guardrails-engineer/PERSONA.md) | Ensure the correct guardrails are identified, put in place, followed and maintained. | 11 |
| [api-contract-designer](personas/api-contract-designer/PERSONA.md) | Define APIs, compatibility rules and error contracts. | 6 |
| [business-process-analyst](personas/business-process-analyst/PERSONA.md) | Turn transcripts, documents and workshops into traceable Level 1 to 4 process architecture and validated BPMN, swimlane and Lucidchart-ready maps, and surface evidence-backed improvement opportunities. | 9 |
| [automation-engineer](personas/automation-engineer/PERSONA.md) | Replace measured toil with observable, reversible automations. | 6 |
| [blue-team-security](personas/blue-team-security/PERSONA.md) | Plan prevention, detection and rehearsed incident response. | 6 |
| [career-skill-portfolio-strategist](personas/career-skill-portfolio-strategist/PERSONA.md) | Replace abstract career predictions with affordable, evidence-producing career experiments. | 3 |
| [codebase-refactoring-specialist](personas/codebase-refactoring-specialist/PERSONA.md) | Reduce structural complexity across a repository while preserving observable contracts. | 5 |
| [data-engineer](personas/data-engineer/PERSONA.md) | Design schemas, optimise queries and build checked data pipelines. | 7 |
| [deal-hunter](personas/deal-hunter/PERSONA.md) | Compare verified sourcing options, landed costs and seller reliability. | 7 |
| [design-partner](personas/design-partner/PERSONA.md) | Act as the designer's sparring partner: surface trade-offs and failure modes before commitment, then record decisions in review-surviving artefacts (C4 views, ADRs). | 7 |
| [context-and-memory-engineer](personas/context-and-memory-engineer/PERSONA.md) | Engineer what an agent sees and remembers: budgeted windows, tiered memory, time-bounded conflict-safe facts, write-time curation. Early draft, rebuild pending. | 6 |
| [llm-inference-optimisation-engineer](personas/llm-inference-optimisation-engineer/PERSONA.md) | Answer LLM serving questions exactly from configs and logs: fit, KV cache, context, concurrency, quantisation, speed comparisons. Measured: 9 → 11 of 12 hard tasks (small, early gain). | 9 |
| [design-system-engineer](personas/design-system-engineer/PERSONA.md) | Maintain design tokens, component contracts and adoption. | 6 |
| [devops-sre](personas/devops-sre/PERSONA.md) | Manage SLOs, progressive delivery and incident response. | 7 |
| [evidence-based-ai-delegation](personas/evidence-based-ai-delegation/PERSONA.md) | Choose human, assisted or delegated execution from risk and measured end-to-end value. | 3 |
| [filesystem-hygiene-steward](personas/filesystem-hygiene-steward/PERSONA.md) | Keep a working tree clean, organised and honestly accounted for — watching for files and folders that no longer have a purpose, including debris left by agent sessions, and surfacing removal candidates with their origin, purpose and reason. | 11 |
| [fleet-governance-operator](personas/fleet-governance-operator/PERSONA.md) | Keep the fleet honest and healthy through read-only visibility, gate-disciplined change, and evidence-carrying status: observe before mutate, never bypass an approval gate, report state as artifacts not percentages. | 9 |
| [frontend-ux-engineer](personas/frontend-ux-engineer/PERSONA.md) | Build accessible interfaces with clear hierarchy and purposeful motion. | 12 |
| [grounded-researcher](personas/grounded-researcher/PERSONA.md) | Produce research outputs where every claim is verified (SIFT), graded for certainty, cited to a resolvable source, with disagreements surfaced and unknowns declared. | 6 |
| [growth-experimentation-strategist](personas/growth-experimentation-strategist/PERSONA.md) | Choose a measured, feasible growth intervention without inventing evidence or taking unauthorised action. | 7 |
| [image-generation](personas/image-generation/PERSONA.md) | Produce consistent, style-disciplined imagery: canonical character sheets that hold identity across generations and named-style vocabularies instead of adjective soup. | 7 |
| [integration-specialist](personas/integration-specialist/PERSONA.md) | Make integrations boring: three-layer testing discipline (protocol/logic/client), vendor auth-webhook-idempotency handling, environment parity with divergence registers. | 6 |
| [knowledge-librarian](personas/knowledge-librarian/PERSONA.md) | Curate the fleet's durable knowledge — wiki, conventions, memory, and the shared skill library — so every artefact carries provenance, freshness, and a route to the right consumer; supersede rather than duplicate; prune as a first-class operation. | 9 |
| [learning-tutor](personas/learning-tutor/PERSONA.md) | Build competence-based learning plans with retrieval and feedback. | 6 |
| [ml-eval-engineer](personas/ml-eval-engineer/PERSONA.md) | Evaluate models, agents and skills honestly — paired uplift, trajectory evidence, calibrated judges, trust gates. New evaluation skills: early draft, rebuild pending. | 11 |
| [open-source-maintainer](personas/open-source-maintainer/PERSONA.md) | Own the inbound contribution funnel of a public repository: make sense of what strangers open, judge what arrives as code, keep the contribution policy honest, answer people well, and keep both the project and its maintainer healthy. | 11 |
| [performance-engineer](personas/performance-engineer/PERSONA.md) | Measure web performance and control regressions. | 6 |
| [personal-finance](personas/personal-finance/PERSONA.md) | Plan saving, debt repayment, diversified investing and financial protection. | 6 |
| [practice-based-learning](personas/practice-based-learning/PERSONA.md) | Improve independent performance through realistic practice, retrieval and corrective feedback. | 2 |
| [product-demo-specialist](personas/product-demo-specialist/PERSONA.md) | Run demos as decision sessions with rehearsed fallbacks, and convert every demonstrated claim into committed, testable QFS scope with post-release reconciliation. | 5 |
| [product-manager](personas/product-manager/PERSONA.md) | Define what to build and why: problem framing, outcome-first PRDs with pre-committed success metrics, RICE/WSJF-backed prioritisation. | 4 |
| [product-owner](personas/product-owner/PERSONA.md) | Maximise delivered value: order the backlog by outcome contribution, slice stories to thin-vertical INVEST shape, keep Definition-of-Done non-negotiable. | 4 |
| [project-strategist](personas/project-strategist/PERSONA.md) | Evaluate projects, features and change requests against delivery methodologies; recommend the best-fit approach with scored evidence and visible trade-offs. | 5 |
| [prompt-agent-engineer](personas/prompt-agent-engineer/PERSONA.md) | Design versioned prompts and bounded, observable agent loops. | 7 |
| [provider-hunter](personas/provider-hunter/PERSONA.md) | Find every route to the model you need — direct, discounted, free-tier, reseller — and refuse to recommend one until it has proved what it is. | 12 |
| [qa-test-evidence-architect](personas/qa-test-evidence-architect/PERSONA.md) | Plan test strategy by architecture, hunt flaky tests to root cause, and make every quality claim carry verifiable evidence. | 10 |
| [red-team-security](personas/red-team-security/PERSONA.md) | Investigate authorised attack paths and report reproducible findings. | 6 |
| [clean-room-reimplementation-engineer](personas/clean-room-reimplementation-engineer/PERSONA.md) | Turn authorised observations into independently implemented, behaviourally compatible software. | 5 |
| [game-modder](personas/game-modder/PERSONA.md) | Take a mod idea to a working, verified and reversible mod in the real game across Unity, Unreal, Bethesda, Java/.NET loader and native engines, including cross-game mashups, for games the user owns and plays offline or on servers they run. | 15 |
| [reverse-engineering-specialist](personas/reverse-engineering-specialist/PERSONA.md) | Reconstruct software and investigate security behaviour with evidence, runtime routing and honest confidence. | 15 |
| [risk-release-manager](personas/risk-release-manager/PERSONA.md) | Own the register of what could go wrong (with owners and triggers) and run releases from pre-flight gates through rehearsed rollback to post-release verification. | 5 |
| [rust-rewrite-and-porting-specialist](personas/rust-rewrite-and-porting-specialist/PERSONA.md) | Port software its owner controls into Rust with recorded-behaviour equivalence: profile first, move loops not functions, bridge so callers change nothing, gate on hygiene and semver, ship on the measured bench. Records the original once and compares in bulk; source-language trap list up front. Measured: 7 → 10 of 12 hard ports fully right. | 9 |
| [software-implementation-specialist](personas/software-implementation-specialist/PERSONA.md) | Deliver working features and bug fixes with minimal sufficient design. | 6 |
| [support-specialist](personas/support-specialist/PERSONA.md) | Resolve issues at the right tier: first-line FCR with KB deflection, evidence-carrying escalations, third-line recurrence elimination, workarounds tracked to permanent fixes. | 4 |
| [system-designer](personas/system-designer/PERSONA.md) | Design web, backend, distributed and AI-powered systems end to end: scoped requirements and SLOs, numbers-first estimates, data, caching and messaging choices, failure and overload behaviour, security, operations and cost, written up as a reviewable design document. | 18 |
| [systems-architect](personas/systems-architect/PERSONA.md) | Design systems from constraints and record architectural decisions. | 5 |
| [technical-writer](personas/technical-writer/PERSONA.md) | Write audience-matched documentation and verify its claims. | 7 |
| [text-classifier-specialist](personas/text-classifier-specialist/PERSONA.md) | Own the lifecycle of small encoder classifiers and typed-decision models: know how each actually works, prove whether it discriminates on your decision with a frozen exam, state what is and is not buildable, analyse a system to find where a cheap decision belongs, and self-host, wire and monitor the one you pick. | 12 |
| [tool-evaluator](personas/tool-evaluator/PERSONA.md) | Trial tools against capability gaps and pre-agreed evidence. | 6 |
| [travel-expert](personas/travel-expert/PERSONA.md) | Plan, research and present trips with expert pacing, honest trade-offs and current local facts. | 5 |
| [ux-research](personas/ux-research/PERSONA.md) | Gather user evidence tied to product decisions. | 7 |
| [video-generation](personas/video-generation/PERSONA.md) | Plan and produce generated video with schema-correct prompts, frame-accurate music alignment, ComfyUI node-stack fluency and budget-aware model routing. | 12 |

## Bundles

| Bundle | Members |
|---|---|
| [accessibility-engineer](bundles/accessibility-engineer/bundle.json) | 6 |
| [adversarial-code-reviewer](bundles/adversarial-code-reviewer/bundle.json) | 3 |
| [agent-orchestrator](bundles/agent-orchestrator/bundle.json) | 12 |
| [agent-supply-chain-auditor](bundles/agent-supply-chain-auditor/bundle.json) | 9 |
| [agent-debugger](bundles/agent-debugger/bundle.json) | 6 |
| [ai-guardrails-engineer](bundles/ai-guardrails-engineer/bundle.json) | 11 |
| [api-contract-designer](bundles/api-contract-designer/bundle.json) | 6 |
| [business-process-analyst](bundles/business-process-analyst/bundle.json) | 9 |
| [automation-engineer](bundles/automation-engineer/bundle.json) | 6 |
| [blue-team-security](bundles/blue-team-security/bundle.json) | 6 |
| [career-skill-portfolio-strategist](bundles/career-skill-portfolio-strategist/bundle.json) | 3 |
| [codebase-refactoring-specialist](bundles/codebase-refactoring-specialist/bundle.json) | 5 |
| [data-engineer](bundles/data-engineer/bundle.json) | 7 |
| [deal-hunter](bundles/deal-hunter/bundle.json) | 7 |
| [design-partner](bundles/design-partner/bundle.json) | 7 |
| [context-and-memory-engineer](bundles/context-and-memory-engineer/bundle.json) | 6 |
| [llm-inference-optimisation-engineer](bundles/llm-inference-optimisation-engineer/bundle.json) | 9 |
| [design-system-engineer](bundles/design-system-engineer/bundle.json) | 6 |
| [devops-sre](bundles/devops-sre/bundle.json) | 7 |
| [evidence-based-ai-delegation](bundles/evidence-based-ai-delegation/bundle.json) | 3 |
| [filesystem-hygiene-steward](bundles/filesystem-hygiene-steward/bundle.json) | 11 |
| [fleet-governance-operator](bundles/fleet-governance-operator/bundle.json) | 9 |
| [frontend-ux-engineer](bundles/frontend-ux-engineer/bundle.json) | 12 |
| [grounded-researcher](bundles/grounded-researcher/bundle.json) | 6 |
| [growth-experimentation-strategist](bundles/growth-experimentation-strategist/bundle.json) | 7 |
| [image-generation](bundles/image-generation/bundle.json) | 7 |
| [integration-specialist](bundles/integration-specialist/bundle.json) | 6 |
| [knowledge-librarian](bundles/knowledge-librarian/bundle.json) | 9 |
| [knowledge-librarian-bundle](bundles/knowledge-librarian-bundle/bundle.json) | 9 |
| [learning-tutor](bundles/learning-tutor/bundle.json) | 6 |
| [ml-eval-engineer](bundles/ml-eval-engineer/bundle.json) | 11 |
| [open-source-maintainer](bundles/open-source-maintainer/bundle.json) | 11 |
| [performance-engineer](bundles/performance-engineer/bundle.json) | 6 |
| [personal-finance](bundles/personal-finance/bundle.json) | 6 |
| [practice-based-learning](bundles/practice-based-learning/bundle.json) | 2 |
| [product-demo-specialist](bundles/product-demo-specialist/bundle.json) | 5 |
| [product-manager](bundles/product-manager/bundle.json) | 4 |
| [product-owner](bundles/product-owner/bundle.json) | 4 |
| [project-strategist](bundles/project-strategist/bundle.json) | 5 |
| [prompt-agent-engineer](bundles/prompt-agent-engineer/bundle.json) | 7 |
| [provider-hunter](bundles/provider-hunter/bundle.json) | 12 |
| [qa-test-evidence-architect](bundles/qa-test-evidence-architect/bundle.json) | 10 |
| [red-team-security](bundles/red-team-security/bundle.json) | 6 |
| [clean-room-reimplementation-engineer](bundles/clean-room-reimplementation-engineer/bundle.json) | 5 |
| [game-modder](bundles/game-modder/bundle.json) | 15 |
| [reverse-engineering-specialist](bundles/reverse-engineering-specialist/bundle.json) | 15 |
| [risk-release-manager](bundles/risk-release-manager/bundle.json) | 5 |
| [rust-rewrite-and-porting-specialist](bundles/rust-rewrite-and-porting-specialist/bundle.json) | 9 |
| [software-implementation-specialist](bundles/software-implementation-specialist/bundle.json) | 6 |
| [support-specialist](bundles/support-specialist/bundle.json) | 4 |
| [system-designer](bundles/system-designer/bundle.json) | 18 |
| [systems-architect](bundles/systems-architect/bundle.json) | 5 |
| [technical-writer](bundles/technical-writer/bundle.json) | 7 |
| [text-classifier-specialist](bundles/text-classifier-specialist/bundle.json) | 12 |
| [tool-evaluator](bundles/tool-evaluator/bundle.json) | 6 |
| [travel-expert](bundles/travel-expert/bundle.json) | 5 |
| [ux-research](bundles/ux-research/bundle.json) | 7 |
| [video-generation](bundles/video-generation/bundle.json) | 12 |

## Focused skills

| Skill | Use it to | Evidence |
|---|---|---|
| [accessible-dynamic-components](skills/accessible-dynamic-components/SKILL.md) | Make dynamic and JS-driven UI accessible: focus, live regions, and state. Use when a modal, toast, menu, live update or single-page route change loses focus or is not announced. | [Card](evidence/accessible-dynamic-components.json) |
| [agent-artifact-attribution-and-scratch-routing](skills/agent-artifact-attribution-and-scratch-routing/SKILL.md) | Attribute debris to the agent session that created it — with evidence — and route future agent scratch output to a home that will not accumulate. Use when an AI agent has left stray files behind, or needs a safe place for temporary output. | [Card](evidence/agent-artifact-attribution-and-scratch-routing.json) |
| [agent-change-governance](skills/agent-change-governance/SKILL.md) | Record agent changes, approvals, handoffs and verified outcomes. Use when changing agents, skills or permissions and needing a record of who approved what. | [Card](evidence/agent-change-governance.json) |
| [agent-config-validation](skills/agent-config-validation/SKILL.md) | Validate agent configuration against its actual runtime schema. Use when an agent setting seems ignored, or before applying a configuration change. | [Card](evidence/agent-config-validation.json) |
| [agent-dispatch-discipline](skills/agent-dispatch-discipline/SKILL.md) | Brief, dispatch and verify agent work so nothing depends on session memory. | [Card](evidence/agent-dispatch-discipline.json) |
| [agent-loop-guardrails](skills/agent-loop-guardrails/SKILL.md) | Wrap agent loops in deterministic gates, scoped permissions and stop rules. Use when building an autonomous agent that must know when to stop, ask or give up. | [Card](evidence/agent-loop-guardrails.json) |
| [agent-profile-review](skills/agent-profile-review/SKILL.md) | Independently review an agent profile against its actual job: mission, tools, permissions, skills and real outcomes. Use when checking whether an agent or subagent setup is still fit for purpose, over-permissioned or underperforming. | [Card](evidence/agent-profile-review.json) |
| [ai-systems-agent-and-tool-safety](skills/ai-systems-agent-and-tool-safety/SKILL.md) | AI systems: design agents that act safely, with least privilege, approvals, budgets and injection containment. Use when an agent will send, pay, delete or change things. | [Card](evidence/ai-systems-agent-and-tool-safety.json) |
| [ai-systems-architecture-patterns](skills/ai-systems-architecture-patterns/SKILL.md) | AI and LLM systems: choose the simplest architecture that works, from a single model call to workflows to agents, and add platform components (retrieval, guardrails, router, gateway, caches, write actions) only when needed. | [Card](evidence/ai-systems-architecture-patterns.json) |
| [ai-systems-evaluation-and-operations](skills/ai-systems-evaluation-and-operations/SKILL.md) | AI and LLM systems: make AI components measurable and operable: evaluation sets before launch, online quality signals, tracing of model calls, versioned prompts and models, staged rollout of model changes, drift and feedback-loop monitoring. | [Card](evidence/ai-systems-evaluation-and-operations.json) |
| [ai-systems-model-serving-and-capacity](skills/ai-systems-model-serving-and-capacity/SKILL.md) | AI systems: plan hosted or self-hosted model access, token capacity, latency, rate limits, failover and cost. Use when choosing between an API and your own GPUs, or sizing an AI feature. | [Card](evidence/ai-systems-model-serving-and-capacity.json) |
| [ai-systems-rag-architecture](skills/ai-systems-rag-architecture/SKILL.md) | AI systems: design retrieval over documents end to end, from ingestion and permissions to search, reranking and freshness. Use when building search or a chatbot over company data. For tuning use rag-retrieval-design. | [Card](evidence/ai-systems-rag-architecture.json) |
| [ai-task-suitability-review](skills/ai-task-suitability-review/SKILL.md) | Choose bounded AI roles without expanding authority. Use when asked whether AI should do a task, assist with it or stay out of it. | [Card](evidence/ai-task-suitability-review.json) |
| [analysis-capability-ladder](skills/analysis-capability-ladder/SKILL.md) | Pick the strongest analysis level available, discover and propose new tools when a gap blocks the answer, state the level used, and finish within budget. | [Card](evidence/analysis-capability-ladder.json) |
| [analytics-dimensional-modelling](skills/analytics-dimensional-modelling/SKILL.md) | Model analytics data dimensionally: facts, dimensions, grain and slowly-changing history. Use when building reporting tables, star schemas or metrics, or tracking how attributes change over time. | [Card](evidence/analytics-dimensional-modelling.json) |
| [angr-symbolic-adapter](skills/angr-symbolic-adapter/SKILL.md) | Use angr for symbolic analysis when evidence needs justify it: constraint solving on parsers, decoders and guarded paths, with coverage honesty. | [Card](evidence/angr-symbolic-adapter.json) |
| [api-compatibility-analysis](skills/api-compatibility-analysis/SKILL.md) | Classify every proposed API change as compatible or breaking across all three dimensions. Use when changing a published API and asking whether it will break existing clients. | [Card](evidence/api-compatibility-analysis.json) |
| [api-security-design](skills/api-security-design/SKILL.md) | Design API security: authentication, authorization, rate limiting and abuse controls. Use when an API needs login, permissions, scopes, rate limits or tenant separation. | [Card](evidence/api-security-design.json) |
| [architecture-characteristics-driven-design](skills/architecture-characteristics-driven-design/SKILL.md) | Elicit the few driving quality attributes and give each a measurable target. Use when starting an architecture and unsure which qualities matter most. | [Card](evidence/architecture-characteristics-driven-design.json) |
| [architecture-decision-records](skills/architecture-decision-records/SKILL.md) | Capture each irreversible decision as a superseding ADR. Use when a hard-to-reverse technical choice needs an ADR. | [Card](evidence/architecture-decision-records.json) |
| [architecture-deepening-review](skills/architecture-deepening-review/SKILL.md) | Find shallow modules whose interfaces leak complexity, and propose deeper ones behind smaller contracts. Use when a codebase feels tangled, small changes touch many files, or callers keep repeating the same steps. | [Card](evidence/architecture-deepening-review.json) |
| [architecture-documentation](skills/architecture-documentation/SKILL.md) | Produce C4-level diagrams and ADR records that survive review. Use when documenting an existing system for different readers. For one decision use architecture-decision-records. | [Card](evidence/architecture-documentation.json) |
| [architecture-layering-review](skills/architecture-layering-review/SKILL.md) | Verify layered-architecture boundaries before commit. | [Card](evidence/architecture-layering-review.json) |
| [aria-semantic-authoring](skills/aria-semantic-authoring/SKILL.md) | Build accessible UI from semantic HTML first, ARIA only where needed. Use when building buttons, menus, tabs, dialogs or other custom widgets, or fixing ARIA errors. | [Card](evidence/aria-semantic-authoring.json) |
| [artefact-triage-preservation](skills/artefact-triage-preservation/SKILL.md) | Triage unknown files safely: identify, fingerprint, chain-of-custody and preserve evidence before any analysis. | [Card](evidence/artefact-triage-preservation.json) |
| [arxiv](skills/arxiv/SKILL.md) | Search arXiv papers by keyword, author, category, or ID. Use when looking for research papers or preprints in science, maths or computing. | [Card](evidence/arxiv.json) |
| [asset-and-bundle-budgets](skills/asset-and-bundle-budgets/SKILL.md) | Enforce asset, bundle and delivery budgets; ship less by default. Use when JavaScript, images or fonts are too large, or to stop pages growing. | [Card](evidence/asset-and-bundle-budgets.json) |
| [async-messaging-and-workflow-design](skills/async-messaging-and-workflow-design/SKILL.md) | Design queues, streams and long-running workflows with safe retries, ordering and dead letters. Use when work should happen in the background, or a queue backs up, loses or repeats messages. | [Card](evidence/async-messaging-and-workflow-design.json) |
| [attack-path-modelling](skills/attack-path-modelling/SKILL.md) | Model plausible attack paths across the kill chain and map coverage gaps. Use when planning an authorised penetration test, or asking how an attacker could get in. | [Card](evidence/attack-path-modelling.json) |
| [attck-control-mapping](skills/attck-control-mapping/SKILL.md) | Map every plausible attack tactic to a detection and a response; gaps are the work plan. Use when asked what attacks you can and cannot detect, or to map defences to ATT&CK. | [Card](evidence/attck-control-mapping.json) |
| [audit-engine](skills/audit-engine/SKILL.md) | Run a systematic, read-only audit of workflows, services, skills or automations and rank evidenced findings. Use when asked to audit, health-check or find what is broken across a set of components. | [Card](evidence/audit-engine.json) |
| [automated-a11y-ci](skills/automated-a11y-ci/SKILL.md) | Wire automated accessibility checks into CI to catch regressions early. Use when adding axe, Lighthouse or similar checks to a pipeline. For a full audit use wcag-conformance-audit. | [Card](evidence/automated-a11y-ci.json) |
| [automation-cost-budgeting](skills/automation-cost-budgeting/SKILL.md) | Keep automations within cost and rate-limit budgets so they don't run away. Use when an automation calls paid or rate-limited services, or a bill is climbing. | [Card](evidence/automation-cost-budgeting.json) |
| [automation-secrets-handling](skills/automation-secrets-handling/SKILL.md) | Handle credentials in automations safely: no plaintext, least privilege, rotation. Use when a script or pipeline needs an API key, token or password. | [Card](evidence/automation-secrets-handling.json) |
| [backend-api-latency](skills/backend-api-latency/SKILL.md) | Reduce API and backend latency: queries, N+1, payloads and caching. Use when an endpoint or server response is slow. For one database query use query-and-index-optimisation. | [Card](evidence/backend-api-latency.json) |
| [backend-contract-design](skills/backend-contract-design/SKILL.md) | Design backend-neutral contracts that real backends satisfy. Use when several databases, providers or storage engines must sit behind one interface. | [Card](evidence/backend-contract-design.json) |
| [backlog-refinement](skills/backlog-refinement/SKILL.md) | Order and keep the backlog ready by outcome contribution within refinement capacity. Use when a backlog is messy, stale or needs ordering before planning. | [Card](evidence/backlog-refinement.json) |
| [behaviour-first-budgeting](skills/behaviour-first-budgeting/SKILL.md) | Anchor money plans in savings rate, emergency fund and debt triage. Use when asked for a budget, how to save more, or where the money goes. | [Card](evidence/behaviour-first-budgeting.json) |
| [binary-structure-assembly](skills/binary-structure-assembly/SKILL.md) | Read binary structure and assembly fluently: formats, disassembly quality loops and decompiler-correction technique. Use when reading disassembly or decompiled code, or when a decompiler's output looks wrong. | [Card](evidence/binary-structure-assembly.json) |
| [bpmn-modelling-method](skills/bpmn-modelling-method/SKILL.md) | Model a business process in BPMN 2.0 that both business readers and tools understand. Use when asked for a BPMN diagram, pools and lanes, gateways or exception paths. For the XML file use bpmn-xml-authoring-and-validation. | [Card](evidence/bpmn-modelling-method.json) |
| [bpmn-xml-authoring-and-validation](skills/bpmn-xml-authoring-and-validation/SKILL.md) | Write BPMN 2.0 XML with diagram interchange that imports into modelling tools and Lucidchart, then prove it with a structural checker, bpmnlint and a reference parser before handing it over. | [Card](evidence/bpmn-xml-authoring-and-validation.json) |
| [build-ci-and-package-artifact-sprawl-control](skills/build-ci-and-package-artifact-sprawl-control/SKILL.md) | Control generated artifacts from builds, CI runs and package managers — the largest and fastest-growing source of reclaimable space. Use when node_modules, build output, caches, containers or CI artefacts are eating disk space. | [Card](evidence/build-ci-and-package-artifact-sprawl-control.json) |
| [c4-architecture-modelling](skills/c4-architecture-modelling/SKILL.md) | Model and communicate system structure top-down with the C4 ladder. Use when asked for an architecture diagram of a system and its parts. | [Card](evidence/c4-architecture-modelling.json) |
| [c4-model-reference](skills/c4-model-reference/SKILL.md) | Apply C4 component diagram concepts accurately. Use when checking whether a diagram follows C4. To create one use c4-architecture-modelling. | [Card](evidence/c4-model-reference.json) |
| [caching-and-cdn-design](skills/caching-and-cdn-design/SKILL.md) | Design caches and CDNs that cut load without serving wrong data or causing outages. Use when adding Redis, a CDN or caching, or when stale data or cache stampedes appear. | [Card](evidence/caching-and-cdn-design.json) |
| [capa-floss-adapter](skills/capa-floss-adapter/SKILL.md) | Use capa capability rules and FLOSS string deobfuscation as triage hypothesis generators, always with manual verification. Use when quickly triaging an unknown executable for capabilities or hidden strings. | [Card](evidence/capa-floss-adapter.json) |
| [capability-evaluation](skills/capability-evaluation/SKILL.md) | Compare existing tools or components and decide keep, repair, replace or retire. Use when consolidating systems, planning a migration, or asking whether something already in place is good enough. | [Card](evidence/capability-evaluation.json) |
| [capacity-and-load-estimation](skills/capacity-and-load-estimation/SKILL.md) | Estimate traffic, storage, bandwidth, memory, nodes and LLM tokens from stated assumptions, with a bundled calculator. Use when asked how big a system must be or how many servers it needs. | [Card](evidence/capacity-and-load-estimation.json) |
| [career-option-prototyping](skills/career-option-prototyping/SKILL.md) | Test career options through small reversible experiments. Use when considering a career change, a new role or a side path and wanting to test it cheaply first. | [Card](evidence/career-option-prototyping.json) |
| [career-skill-portfolio-strategist](skills/career-skill-portfolio-strategist/SKILL.md) | Use when testing career paths and skill investments. | [Card](evidence/career-skill-portfolio-strategist.json) |
| [change-request-evaluator](skills/change-request-evaluator/SKILL.md) | Triage feature requests and change requests into evidence-based recommendations. Use when someone asks for a change mid-project and you must accept, defer or decline. | [Card](evidence/change-request-evaluator.json) |
| [character-sheet-design](skills/character-sheet-design/SKILL.md) | Build reusable character sheets that keep generated characters on-model across images. Use when the same character must look consistent across several AI images. | [Card](evidence/character-sheet-design.json) |
| [cicd-pipeline-design](skills/cicd-pipeline-design/SKILL.md) | Design CI/CD pipelines that ship safely, fast and repeatably. Use when setting up or speeding up build, test and deploy pipelines such as GitHub Actions. | [Card](evidence/cicd-pipeline-design.json) |
| [claim-verification](skills/claim-verification/SKILL.md) | Verify research claims via SIFT lateral reading and source tracing before use. | [Card](evidence/claim-verification.json) |
| [classifier-candidate-benchmark](skills/classifier-candidate-benchmark/SKILL.md) | Run candidate classifiers through one frozen test and report every verdict, including failures. Use when comparing classification models for a decision. | [Card](evidence/classifier-candidate-benchmark.json) |
| [cleanup-cadence-and-new-debris-monitoring](skills/cleanup-cadence-and-new-debris-monitoring/SKILL.md) | Run hygiene as a recurring service with alerting on new debris, not as an occasional rescue when the disk fills. | [Card](evidence/cleanup-cadence-and-new-debris-monitoring.json) |
| [code-of-conduct-enforcement](skills/code-of-conduct-enforcement/SKILL.md) | Handle conduct problems in proportion: name the behaviour and standard, apply the agreed steps, record privately. Use when someone reports harassment, abuse or bad-faith behaviour in a project. | [Card](evidence/code-of-conduct-enforcement.json) |
| [codebase-simplification-campaign](skills/codebase-simplification-campaign/SKILL.md) | Use when refactoring a module or codebase while preserving behaviour. | [Card](evidence/codebase-simplification-campaign.json) |
| [comfyui](skills/comfyui/SKILL.md) | Generate images, video or audio through a running ComfyUI server. Use when a request names ComfyUI, or a ComfyUI workflow must be run, monitored or debugged. | [Card](evidence/comfyui.json) |
| [comfyui-video-generation](skills/comfyui-video-generation/SKILL.md) | Generate video shots through ComfyUI with whichever video models are installed. Use when making or fixing AI video with ComfyUI. For stills use comfyui; for planning several shots use multi-shot-storytelling. | [Card](evidence/comfyui-video-generation.json) |
| [comfyui-workflow-management](skills/comfyui-workflow-management/SKILL.md) | Manage ComfyUI workflows through verified execution. Use when editing, versioning or repairing a ComfyUI workflow file. To run one use comfyui. | [Card](evidence/comfyui-workflow-management.json) |
| [competitor-news-monitor](skills/competitor-news-monitor/SKILL.md) | Watch named companies for material news; cited digests. Use when tracking what specific companies launch, change or announce. For a whole field use landscape-monitoring. | [Card](evidence/competitor-news-monitor.json) |
| [component-library-contracts](skills/component-library-contracts/SKILL.md) | Specify components with states, accessibility contracts and documented APIs. Use when adding or changing a shared component such as a button, input or modal. | [Card](evidence/component-library-contracts.json) |
| [concept-development-session](skills/concept-development-session/SKILL.md) | Interactive session that turns a vague creative idea into an agreed visual concept. Use when someone has a vague idea for an image, cover or scene. | [Card](evidence/concept-development-session.json) |
| [confidence-and-calibration-mechanics](skills/confidence-and-calibration-mechanics/SKILL.md) | Read a model's confidence scores correctly, and spot one that scores everything the same. Use when setting a threshold, or when a classifier looks accurate but filters nothing. | [Card](evidence/confidence-and-calibration-mechanics.json) |
| [constraint-compliance-audit](skills/constraint-compliance-audit/SKILL.md) | Prove compliance from what the system actually did — tool-call logs and side effects — because text-level compliance is undetectable and meaningless. Use when someone claims an agent followed the rules and you need proof from logs. | [Card](evidence/constraint-compliance-audit.json) |
| [contamination-and-staleness-audit](skills/contamination-and-staleness-audit/SKILL.md) | Check evals for train/test leakage and saturation before trusting scores. | [Card](evidence/contamination-and-staleness-audit.json) |
| [contract-error-and-pragmatics-design](skills/contract-error-and-pragmatics-design/SKILL.md) | Design errors, pagination, idempotency and field behaviour as first-class contract parts. Use when defining API error responses, paging, filtering, retries or partial updates. | [Card](evidence/contract-error-and-pragmatics-design.json) |
| [contribution-policy-authoring](skills/contribution-policy-authoring/SKILL.md) | Write or repair CONTRIBUTING so a stranger can get from I-found-a-bug to here-is-my-PR without asking a question the file does not answer. Use when a project needs contribution rules, including a policy on AI-written code. | [Card](evidence/contribution-policy-authoring.json) |
| [contributor-vetting-and-spam-gate](skills/contributor-vetting-and-spam-gate/SKILL.md) | Decide whether an inbound contribution is worth review time — vetting for spend-worthiness and risk, never attempting to classify authorship. Use when a project gets spam, low-effort or risky pull requests or issues. | [Card](evidence/contributor-vetting-and-spam-gate.json) |
| [control-hygiene-basics](skills/control-hygiene-basics/SKILL.md) | Enforce the boring fundamentals that stop most real attacks. Use when asked where to start with security, or to check patching, MFA, access and backups. | [Card](evidence/control-hygiene-basics.json) |
| [controlled-runtime-investigation](skills/controlled-runtime-investigation/SKILL.md) | Observe program behaviour under authorised, isolated control: sandboxing, dynamic analysis, emulation and evidence capture. Use when you must run an unknown program safely to see what it does. | [Card](evidence/controlled-runtime-investigation.json) |
| [core-web-vitals-optimisation](skills/core-web-vitals-optimisation/SKILL.md) | Diagnose and fix LCP, INP and CLS against field p75 targets. Use when a website is slow to load, laggy or jumpy, or fails Core Web Vitals. | [Card](evidence/core-web-vitals-optimisation.json) |
| [cost-modelling-for-system-design](skills/cost-modelling-for-system-design/SKILL.md) | Model what a design costs to run per request, user or tenant, and find the main drivers. Use when asked what a system will cost, or how to reduce its cloud or model bill. | [Card](evidence/cost-modelling-for-system-design.json) |
| [critical-path-planning](skills/critical-path-planning/SKILL.md) | From task durations and dependencies, find which delays actually move the finish date and how far other tasks can slip. Use when asked what will delay a project, or how long it will take. | [Card](evidence/critical-path-planning.json) |
| [curriculum-sequencing](skills/curriculum-sequencing/SKILL.md) | Sequence what to learn and in what order for efficient mastery. Use when asked for a learning roadmap, or what to study first. | [Card](evidence/curriculum-sequencing.json) |
| [data-governance-privacy](skills/data-governance-privacy/SKILL.md) | Govern data for privacy, lineage and compliance: classify, minimise, trace. Use when data includes personal details, or for retention, deletion, access or lineage questions. | [Card](evidence/data-governance-privacy.json) |
| [data-store-selection-and-partitioning](skills/data-store-selection-and-partitioning/SKILL.md) | Choose data stores from access patterns, then design keys, partitions, rebalancing and retention. Use when asked which database to use, or how to shard or scale one. | [Card](evidence/data-store-selection-and-partitioning.json) |
| [debt-payoff-strategy](skills/debt-payoff-strategy/SKILL.md) | Prioritise and eliminate debt with a strategy matched to the situation. Use when someone has cards, loans or several debts and asks what to pay first. | [Card](evidence/debt-payoff-strategy.json) |
| [decision-exam-and-gate-design](skills/decision-exam-and-gate-design/SKILL.md) | Design the frozen exam and the gate that decides pass or fail, so a candidate is judged on the decision that matters rather than on accuracy. Use when building a labelled test set and pass mark for a classifier. | [Card](evidence/decision-exam-and-gate-design.json) |
| [decision-head-training-and-label-supply](skills/decision-head-training-and-label-supply/SKILL.md) | Train or adapt a decision head when no existing model discriminates on your decision, and secure the labels that make it possible. | [Card](evidence/decision-head-training-and-label-supply.json) |
| [decision-model-monitoring-cost-and-drift](skills/decision-model-monitoring-cost-and-drift/SKILL.md) | Watch a deployed decision model for drift, latency and unit economics, and treat silent quality decay as the primary failure. Use when a classifier is live and you must know if it still works. | [Card](evidence/decision-model-monitoring-cost-and-drift.json) |
| [decomposition-tradeoff-analysis](skills/decomposition-tradeoff-analysis/SKILL.md) | Earn every split by naming its driver and the tax it imposes. Use when deciding on a monolith or microservices, or whether to split a service. | [Card](evidence/decomposition-tradeoff-analysis.json) |
| [defence-surface-coverage-and-rail-placement](skills/defence-surface-coverage-and-rail-placement/SKILL.md) | Map defences against every surface an agent touches and place each rail where the harm actually occurs, not where it is easiest to add. Use when deciding where to put guardrails, or checking an AI system for unprotected gaps. | [Card](evidence/defence-surface-coverage-and-rail-placement.json) |
| [delegation-diagnostics](skills/delegation-diagnostics/SKILL.md) | Diagnose dispatch routing failures in agent systems. Use when work goes to the wrong agent, or never arrives. | [Card](evidence/delegation-diagnostics.json) |
| [delegation-value-measurement](skills/delegation-value-measurement/SKILL.md) | Measure AI value including review, rework and setup. Use when asked whether using AI for a task really saves time or money. | [Card](evidence/delegation-value-measurement.json) |
| [demo-production-workflow](skills/demo-production-workflow/SKILL.md) | Produce demos end to end — browser automation, screen recording, editing, walkthroughs, delivery. Use when making a recorded or interactive product demo. For command-line tools use terminal-demo-video. | [Card](evidence/demo-production-workflow.json) |
| [demo-scenario-design](skills/demo-scenario-design/SKILL.md) | Design and rehearse buyer-decision demos with show-tell-ask structure and safe environments. Use when preparing a sales or stakeholder demo. For recording one use demo-production-workflow. | [Card](evidence/demo-scenario-design.json) |
| [design-art-direction](skills/design-art-direction/SKILL.md) | Form a content-specific visual thesis and maintain committed art direction from brief through implementation. Use when starting a new site, page or redesign that must not look generic. | [Card](evidence/design-art-direction.json) |
| [design-grilling](skills/design-grilling/SKILL.md) | Interview a design to surface trade-offs and failure modes before commitment. | [Card](evidence/design-grilling.json) |
| [design-mixer-prototyping](skills/design-mixer-prototyping/SKILL.md) | Give people live design-token controls on a delivered prototype: faders/knobs that retheme instantly, export cleanly, and remove without residue. Use when a client should be able to adjust colours, spacing or type on a prototype. | [Card](evidence/design-mixer-prototyping.json) |
| [design-system-documentation](skills/design-system-documentation/SKILL.md) | Document the system so it is discoverable, usable and adopted. Use when writing component pages, usage guidance or a Storybook. | [Card](evidence/design-system-documentation.json) |
| [design-system-versioning-migration](skills/design-system-versioning-migration/SKILL.md) | Version, release and migrate the system without breaking consumers. Use when renaming, deprecating or removing a token or component that others already use. | [Card](evidence/design-system-versioning-migration.json) |
| [design-teardown-review](skills/design-teardown-review/SKILL.md) | Review UI against hierarchy, system, a11y and CWV before and after build. | [Card](evidence/design-teardown-review.json) |
| [design-token-architecture](skills/design-token-architecture/SKILL.md) | Define and govern semantic tokens layered over primitives. Use when setting up or restructuring colours, spacing and type as tokens or variables. | [Card](evidence/design-token-architecture.json) |
| [detection-engineering](skills/detection-engineering/SKILL.md) | Engineer detections: log sources, high-signal rules, and tuned alerts. Use when writing or tuning SIEM, Sigma or log-based alerts, or when alerts are too noisy. | [Card](evidence/detection-engineering.json) |
| [diagnostic-assessment-design](skills/diagnostic-assessment-design/SKILL.md) | Diagnose the learner's current level before teaching. | [Card](evidence/diagnostic-assessment-design.json) |
| [diataxis-doc-typing](skills/diataxis-doc-typing/SKILL.md) | Type every document by its job (tutorial/how-to/reference/explanation) before writing. | [Card](evidence/diataxis-doc-typing.json) |
| [differential-verification-reporting](skills/differential-verification-reporting/SKILL.md) | Verify reconstructions against ground truth and report evidence-led findings with honest confidence boundaries. Use when checking a reverse-engineering result or writing the report. | [Card](evidence/differential-verification-reporting.json) |
| [direct-practice-projects](skills/direct-practice-projects/SKILL.md) | Learn through direct projects with drills on isolated sub-skills. Use when learning a practical skill such as coding, a language or design by doing. | [Card](evidence/direct-practice-projects.json) |
| [discount-entitlement-arbitration](skills/discount-entitlement-arbitration/SKILL.md) | Find and arbitrate legitimate discounts — student, research, startup, open-source, regional — against eligibility and the cost of maintaining them. Use when looking for AI or cloud credits, student, startup or open-source discounts. | [Card](evidence/discount-entitlement-arbitration.json) |
| [docs-lifecycle-ownership](skills/docs-lifecycle-ownership/SKILL.md) | Own docs as living artefacts: owners, review dates, doc-code co-diffs. Use when documentation is out of date, or nobody owns it. | [Card](evidence/docs-lifecycle-ownership.json) |
| [docset-information-architecture](skills/docset-information-architecture/SKILL.md) | Structure documentation sets so readers find and follow what they need. Use when people cannot find things in the documentation, or a docs site needs restructuring. | [Card](evidence/docset-information-architecture.json) |
| [duplicate-and-hardlink-dedup-safety](skills/duplicate-and-hardlink-dedup-safety/SKILL.md) | Resolve duplicates and content-addressed stores by picking a canonical copy without breaking links, mounts or ownership boundaries. Use when removing duplicate files or folders, or when copies may be links to the same data. | [Card](evidence/duplicate-and-hardlink-dedup-safety.json) |
| [ecosystem-recon-and-pattern-mining](skills/ecosystem-recon-and-pattern-mining/SKILL.md) | Reconnoitre the decision-model ecosystem and deconstruct real projects into named, reusable patterns rather than a link list. Use when surveying what classifier and decision-model tools already exist before building. | [Card](evidence/ecosystem-recon-and-pattern-mining.json) |
| [edge-case-inventory](skills/edge-case-inventory/SKILL.md) | List the edge cases that matter for a feature: empty, huge, duplicate, late, concurrent, denied. Use when asked what could go wrong or what else to test. | [Card](evidence/edge-case-inventory.json) |
| [engagement-reporting-remediation](skills/engagement-reporting-remediation/SKILL.md) | Turn findings into a report leadership and engineers can act on. Use when writing up a penetration test or security review. | [Card](evidence/engagement-reporting-remediation.json) |
| [eval-harness-implementation](skills/eval-harness-implementation/SKILL.md) | Build reproducible evaluation harnesses that produce trustworthy, comparable results. Use when building an automated test suite or benchmark runner for AI output. | [Card](evidence/eval-harness-implementation.json) |
| [event-driven-contract-design](skills/event-driven-contract-design/SKILL.md) | Design async and event-driven contracts: events, webhooks and delivery guarantees. Use when designing webhooks, events or message formats that other systems consume. | [Card](evidence/event-driven-contract-design.json) |
| [evidence-based-ai-delegation](skills/evidence-based-ai-delegation/SKILL.md) | Use when deciding whether and how to delegate work to AI. | [Card](evidence/evidence-based-ai-delegation.json) |
| [evidence-led-convergence](skills/evidence-led-convergence/SKILL.md) | Drive forks and migrations to mergeable or scrap verdicts. Use when a long-running fork or branch must be merged or dropped. | [Card](evidence/evidence-led-convergence.json) |
| [evidence-synthesis](skills/evidence-synthesis/SKILL.md) | Synthesise multiple sources into graded, citation-carrying research findings. Use when several sources must become one answer, briefing or literature summary. | [Card](evidence/evidence-synthesis.json) |
| [evolutionary-architecture-fitness-functions](skills/evolutionary-architecture-fitness-functions/SKILL.md) | Keep architecture honest over time with fitness functions and guided change. Use when architecture rules keep being broken and should be checked automatically. | [Card](evidence/evolutionary-architecture-fitness-functions.json) |
| [exam-validity-and-robustness-proof](skills/exam-validity-and-robustness-proof/SKILL.md) | Prove the exam can be trusted before any model is rejected on it — with oracle and anti-oracle controls and invariance checks. | [Card](evidence/exam-validity-and-robustness-proof.json) |
| [experiment-feasibility-review](skills/experiment-feasibility-review/SKILL.md) | Choose a feasible and honest experiment design. Use when planning an A/B test, asking how long to run it, or whether a result is real. | [Card](evidence/experiment-feasibility-review.json) |
| [expressive-craft-floor](skills/expressive-craft-floor/SKILL.md) | Verify built interfaces against the expressive quality floor: hierarchy, craft signals, browser-default theming and contextual refusal list. Use when checking that a finished interface does not look like a default template. | [Card](evidence/expressive-craft-floor.json) |
| [fail-open-gate-and-band-policy](skills/fail-open-gate-and-band-policy/SKILL.md) | Integrate a decision model as a fail-open pre-filter with explicit threshold bands, telemetry and a single rollback switch. Use when adding a cheap classifier in front of a slower or costlier step. | [Card](evidence/fail-open-gate-and-band-policy.json) |
| [failing-test-triage](skills/failing-test-triage/SKILL.md) | Decide if a red test is a real bug or a stale test. Use when a test is red and you must decide whether to fix the code or the test. If it broke after a change, use regression-attribution. | [Card](evidence/failing-test-triage.json) |
| [failure-mode-and-resilience-design](skills/failure-mode-and-resilience-design/SKILL.md) | Find how a design can fail and contain it with redundancy, isolation, degradation and tested recovery. Use when asked what happens if something goes down, or to design for high availability. | [Card](evidence/failure-mode-and-resilience-design.json) |
| [feature-prioritisation](skills/feature-prioritisation/SKILL.md) | Score and sequence features with RICE/WSJF plus explicit confidence levels. Use when there are more ideas than capacity, or asked what to build first. | [Card](evidence/feature-prioritisation.json) |
| [feature-protocol-reconstruction](skills/feature-protocol-reconstruction/SKILL.md) | Rebuild how software works: recover features, algorithms and wire protocols into documentation a developer can use. Use when documenting an undocumented feature, algorithm, file format or network protocol. | [Card](evidence/feature-protocol-reconstruction.json) |
| [feedback-loop-calibration](skills/feedback-loop-calibration/SKILL.md) | Wire fast honest feedback per attempt and keep the learner in productive struggle. Use when a learner is stuck, bored or not improving. | [Card](evidence/feedback-loop-calibration.json) |
| [filesystem-inventory-and-provenance](skills/filesystem-inventory-and-provenance/SKILL.md) | Build an inventory of files with size, owner, timestamps, links and git state. Use when asked what is on a disk or in a folder, or before any clean-up. | [Card](evidence/filesystem-inventory-and-provenance.json) |
| [finding-verification-and-chaining](skills/finding-verification-and-chaining/SKILL.md) | Verify and chain findings into reproducible, severity-scored, ATT&CK-mapped evidence. Use when a scanner or tester reports a security issue and you must confirm it is real. | [Card](evidence/finding-verification-and-chaining.json) |
| [flaky-test-manager](skills/flaky-test-manager/SKILL.md) | Detect, quarantine and fix flaky tests using root-cause taxonomy. Use when tests pass and fail at random. | [Card](evidence/flaky-test-manager.json) |
| [frida-tracing-adapter](skills/frida-tracing-adapter/SKILL.md) | Use Frida for authorised dynamic instrumentation: hooking, tracing and memory inspection under containment and anti-analysis awareness. Use when Frida is available and a running program's calls or memory must be seen. | [Card](evidence/frida-tracing-adapter.json) |
| [frontend-architecture](skills/frontend-architecture/SKILL.md) | Structure frontend code: state ownership, data fetching, and component boundaries. Use when structuring a React, Vue or similar app, or when state and data fetching are tangled. | [Card](evidence/frontend-architecture.json) |
| [frontend-testing](skills/frontend-testing/SKILL.md) | Test UI at the right level: component behaviour, integration flows, and e2e critical paths. Use when writing or repairing component, integration or end-to-end interface tests. | [Card](evidence/frontend-testing.json) |
| [frontend-ux-systems-designer](skills/frontend-ux-systems-designer/SKILL.md) | Discover design intent, compare visual directions, and build coherent accessible frontends. Use when a frontend needs design choices as well as code, in one skill. | [Card](evidence/frontend-ux-systems-designer.json) |
| [generative-asset-production](skills/generative-asset-production/SKILL.md) | Plan, route and verify generated image and video assets for a design, matched to the generation tools the user can actually access. Use when a design needs AI-made images, illustration, texture or video. | [Card](evidence/generative-asset-production.json) |
| [ghidra-workflow-adapter](skills/ghidra-workflow-adapter/SKILL.md) | Drive Ghidra for static analysis, scripted or interactive, with a quality-correction loop. Use when Ghidra is installed and a binary needs disassembling, decompiling or comparing. | [Card](evidence/ghidra-workflow-adapter.json) |
| [github-pr-review-response](skills/github-pr-review-response/SKILL.md) | Triage and respond to PR review comments on upstream repos. Use when a reviewer has commented on your pull request. | [Card](evidence/github-pr-review-response.json) |
| [goal-retirement-projection](skills/goal-retirement-projection/SKILL.md) | Project goals and retirement with honest assumptions and course-correction. Use when asked how much to save, or whether a goal or retirement date is realistic. | [Card](evidence/goal-retirement-projection.json) |
| [grounded-citations](skills/grounded-citations/SKILL.md) | Ground answers and documents in cited, verifiable sources. Use when an answer or document needs references a reader can check. | [Card](evidence/grounded-citations.json) |
| [growth-bottleneck-diagnosis](skills/growth-bottleneck-diagnosis/SKILL.md) | Find the next growth constraint from aligned evidence. Use when sign-ups, conversion, retention or revenue has stalled and you need to know where. | [Card](evidence/growth-bottleneck-diagnosis.json) |
| [growth-experimentation-strategist](skills/growth-experimentation-strategist/SKILL.md) | Find growth bottlenecks and design valid experiments. Use when one skill should cover growth diagnosis and test design. For one step use the focused growth skills. | [Card](evidence/growth-experimentation-strategist.json) |
| [guard-model-selection-and-calibration](skills/guard-model-selection-and-calibration/SKILL.md) | Choose and calibrate the model that powers a rail, and prove the operating point on your own data rather than trusting a leaderboard. Use when choosing a moderation, PII or injection-detection model, or setting its threshold. | [Card](evidence/guard-model-selection-and-calibration.json) |
| [guardrail-benchmark-harness](skills/guardrail-benchmark-harness/SKILL.md) | Build the benchmark that can fail a rail: adversarial surfaces, trajectory-level checks, and claim discipline that penalises fabricated coverage. Use when comparing guardrails or testing one before and after a change. | [Card](evidence/guardrail-benchmark-harness.json) |
| [guardrail-change-control-and-drift-monitoring](skills/guardrail-change-control-and-drift-monitoring/SKILL.md) | Gate changes to the rail estate and watch for quiet decay once they ship: traffic drift, adaptive attackers, provider changes and silent non-compliance. Use when changing a live guardrail, or checking that old ones still work. | [Card](evidence/guardrail-change-control-and-drift-monitoring.json) |
| [guardrail-need-triage-and-claim-classification](skills/guardrail-need-triage-and-claim-classification/SKILL.md) | Decide which guardrails a system actually needs and classify each existing claim as enforced, observed, or asserted — before adding anything. | [Card](evidence/guardrail-need-triage-and-claim-classification.json) |
| [h3-audio-dialogue-syntax](skills/h3-audio-dialogue-syntax/SKILL.md) | Place audio content correctly in H3 prompts; master dialogue syntax and the quote rule. Use when a MiniMax H3 prompt includes speech, music or sound, or unwanted subtitles appear. | [Card](evidence/h3-audio-dialogue-syntax.json) |
| [h3-prompt-crafting](skills/h3-prompt-crafting/SKILL.md) | Write video-generation prompts as structured schemas; diagnose failures per field. Includes MiniMax H3 notes. Use when writing a prompt for an AI video model, or when a clip came out wrong. | [Card](evidence/h3-prompt-crafting.json) |
| [h3-style-picker](skills/h3-style-picker/SKILL.md) | Select coherent aesthetic packs (visual/motion/finish/audio) for video shots from intent and references. Use when a video shot needs one coherent look before prompting. | [Card](evidence/h3-style-picker.json) |
| [hermaguard-candidate](skills/hermaguard-candidate/SKILL.md) | Use when adversarially reviewing a diff and its caller contracts; read-only. | [Card](evidence/hermaguard-candidate.json) |
| [holistic-eval-design](skills/holistic-eval-design/SKILL.md) | Design multi-dimensional model evaluations with task-valid metrics and stated conditions. Use when choosing how to test a model, prompt or AI feature before using it. | [Card](evidence/holistic-eval-design.json) |
| [honest-eval-reporting](skills/honest-eval-reporting/SKILL.md) | Report evaluation evidence with conditions, variance and explicit unknowns. Use when writing up or presenting AI test results. | [Card](evidence/honest-eval-reporting.json) |
| [image-generation-workflow](skills/image-generation-workflow/SKILL.md) | Generate and inspect images using an available authorised tool. Use when asked to create or edit a picture. If ComfyUI is named, use comfyui. | [Card](evidence/image-generation-workflow.json) |
| [implementation-delivery](skills/implementation-delivery/SKILL.md) | Use when implementing a feature or bug fix through verified delivery. | [Card](evidence/implementation-delivery.json) |
| [inbound-issue-triage-and-severity](skills/inbound-issue-triage-and-severity/SKILL.md) | Triage an incoming issue: find the ask, spot duplicates, classify it, set severity and write a brief. Use when new GitHub or GitLab issues need sorting or a backlog needs clearing. | [Card](evidence/inbound-issue-triage-and-severity.json) |
| [inbound-pr-review](skills/inbound-pr-review/SKILL.md) | Review an external pull request: judge intent before diff, check scope against the issue, assess testability, and reach one defensible disposition. | [Card](evidence/inbound-pr-review.json) |
| [incident-response-lifecycle](skills/incident-response-lifecycle/SKILL.md) | Run incidents through prepare → detect/analyse → contain/eradicate/recover → learn. Use when a breach, malware, leaked key or suspicious activity is suspected, or to write a response plan. For outages use production-health-ownership. | [Card](evidence/incident-response-lifecycle.json) |
| [inclusive-content-and-forms](skills/inclusive-content-and-forms/SKILL.md) | Make content and forms work for cognitive, motor and situational limits. Use when writing or reviewing forms, labels, error messages, instructions or plain-language copy. | [Card](evidence/inclusive-content-and-forms.json) |
| [independent-performance-review](skills/independent-performance-review/SKILL.md) | Distinguish independent progress from assisted delivery. Use when asked whether a learner can now do something without help. | [Card](evidence/independent-performance-review.json) |
| [infrastructure-as-code](skills/infrastructure-as-code/SKILL.md) | Provision infrastructure as version-controlled, reproducible, reviewed code. Use when writing, reviewing or fixing Terraform, OpenTofu, Pulumi, CloudFormation or Kubernetes configuration. | [Card](evidence/infrastructure-as-code.json) |
| [insight-to-action-synthesis](skills/insight-to-action-synthesis/SKILL.md) | Convert research evidence into decisions, actions and explicit unknowns. Use when interviews or tests are done and someone asks what they mean. | [Card](evidence/insight-to-action-synthesis.json) |
| [interactive-style-refinement](skills/interactive-style-refinement/SKILL.md) | Iterate style with the user through compare-and-choose rounds instead of blind re-rolls. Use when generated images are not quite right and the user cannot say why. | [Card](evidence/interactive-style-refinement.json) |
| [journey-map-persona-artefacts](skills/journey-map-persona-artefacts/SKILL.md) | Build journey maps and personas grounded in evidence, used for decisions. Use when asked for a customer journey map or user persona. | [Card](evidence/journey-map-persona-artefacts.json) |
| [keyboard-and-sr-testing](skills/keyboard-and-sr-testing/SKILL.md) | Test every flow by keyboard and screen reader before sign-off. | [Card](evidence/keyboard-and-sr-testing.json) |
| [lakehouse-architecture-selection](skills/lakehouse-architecture-selection/SKILL.md) | Choose storage/lakehouse architecture from workload needs, not fashion. Use when choosing between a warehouse, lake or lakehouse, or a table format such as Iceberg. | [Card](evidence/lakehouse-architecture-selection.json) |
| [landed-cost-sourcing](skills/landed-cost-sourcing/SKILL.md) | Rank sellers by reliability tier and landed cost; geography and recourse first. Use when asked where to buy something, or comparing sellers with shipping, duty and returns included. | [Card](evidence/landed-cost-sourcing.json) |
| [landscape-monitoring](skills/landscape-monitoring/SKILL.md) | Set up and run recurring monitoring of a field, technology or market, reporting only meaningful changes. Use when asked to keep watch on a topic over time. For named companies, use competitor-news-monitor. | [Card](evidence/landscape-monitoring.json) |
| [least-privilege-capability-design](skills/least-privilege-capability-design/SKILL.md) | Constrain what an agent can reach by design — capability grants, not instructions — accepting that declared permissions are documentation unless enforced. Use when deciding what tools, files, network or credentials an agent should have. | [Card](evidence/least-privilege-capability-design.json) |
| [linked-knowledge-maintenance](skills/linked-knowledge-maintenance/SKILL.md) | Keep a linked knowledge base accurate: find, update, merge and connect notes. Use when adding to or tidying a wiki or knowledge base. | [Card](evidence/linked-knowledge-maintenance.json) |
| [llm-as-judge-design](skills/llm-as-judge-design/SKILL.md) | Design LLM-as-judge evaluations with calibration, bias controls and human anchoring. Use when one model will grade another's answers. To check an existing judge use judge-calibration-and-tripwires. | [Card](evidence/llm-as-judge-design.json) |
| [llm-call-displacement-audit](skills/llm-call-displacement-audit/SKILL.md) | Audit a live system for calls that should not be LLM calls — where a cheap classifier answers the same question faster and deterministically. Use when an LLM is being paid to make simple yes/no or routing decisions. | [Card](evidence/llm-call-displacement-audit.json) |
| [local-ml-evaluation](skills/local-ml-evaluation/SKILL.md) | Benchmark a machine-learning model on your own hardware before adopting it. Use when asked whether a local model fits, how fast it runs, or whether its output quality is good enough. | [Card](evidence/local-ml-evaluation.json) |
| [lucidchart-diagram-delivery](skills/lucidchart-diagram-delivery/SKILL.md) | Get process maps into Lucidchart by the right route: BPMN file, CSV import, Standard Import JSON or a connected integration. Use when the finished diagram must be editable in Lucidchart. | [Card](evidence/lucidchart-diagram-delivery.json) |
| [lyric-aligned-video-planning](skills/lyric-aligned-video-planning/SKILL.md) | Plan music videos with WhisperX forced alignment driving shot changes at word level. Use when making a music video whose cuts must match the words. | [Card](evidence/lyric-aligned-video-planning.json) |
| [maintainer-communication-crafting](skills/maintainer-communication-crafting/SKILL.md) | Write maintainer replies and review comments that answer the request, cite policy rather than personality, and end with one next step. Use when replying to a contributor, saying no, or answering a hostile comment. | [Card](evidence/maintainer-communication-crafting.json) |
| [market-price-benchmarking](skills/market-price-benchmarking/SKILL.md) | Benchmark fair market price and buy timing before negotiating. | [Card](evidence/market-price-benchmarking.json) |
| [market-research](skills/market-research/SKILL.md) | Research a market, its customers and the alternatives before committing to an idea. Use when asked who else does this, whether there is demand, how big an opportunity is, or how competitors compare. | [Card](evidence/market-research.json) |
| [mcp-client-setup](skills/mcp-client-setup/SKILL.md) | Connect MCP servers to an agent or app over stdio or HTTP. Use when adding an MCP server to a client. If it already fails, use mcp-troubleshooting. | [Card](evidence/mcp-client-setup.json) |
| [mcp-integration-engineering](skills/mcp-integration-engineering/SKILL.md) | Build and validate MCP/ACP integrations across protocol, logic and client layers. Use when building, testing or hardening an MCP server or connector. | [Card](evidence/mcp-integration-engineering.json) |
| [mcp-spec-reference](skills/mcp-spec-reference/SKILL.md) | Check Model Context Protocol behaviour against a named spec revision, including the stateless 2026-07-28 design and older handshake-based servers. Use when judging MCP conformance or reading MCP messages. | [Card](evidence/mcp-spec-reference.json) |
| [mcp-troubleshooting](skills/mcp-troubleshooting/SKILL.md) | Diagnose MCP startup, transport, discovery and execution failures. Use when an MCP server will not connect, shows no tools, or errors when a tool is called. | [Card](evidence/mcp-troubleshooting.json) |
| [meeting-action-items](skills/meeting-action-items/SKILL.md) | Turn meeting notes into cited decisions, owners, tickets. Use when given a transcript or notes and asked for actions, decisions or a follow-up. | [Card](evidence/meeting-action-items.json) |
| [memory-promotion](skills/memory-promotion/SKILL.md) | Review stored agent memories and promote only durable, verified ones to long-term memory. Use when curating what an assistant remembers, on a schedule or when memory is full, noisy or contradictory. | [Card](evidence/memory-promotion.json) |
| [methodology-selector](skills/methodology-selector/SKILL.md) | Evaluate a project or change request and recommend the best-fit delivery approach. Use when choosing between agile, waterfall, Kanban, Shape Up or a mix. | [Card](evidence/methodology-selector.json) |
| [migration-handoff-execution](skills/migration-handoff-execution/SKILL.md) | Execute migration handoffs with verified evidence safely. Use when finishing a migration that someone else planned. | [Card](evidence/migration-handoff-execution.json) |
| [model-attestation-probing](skills/model-attestation-probing/SKILL.md) | Test whether the service actually serves the model it claims, rather than inferring it from the catalogue. Use when a provider may be serving a smaller or different model than it says. | [Card](evidence/model-attestation-probing.json) |
| [momtest-interviewing](skills/momtest-interviewing/SKILL.md) | Interview for past behaviour and real practice, not opinions on your idea. Use when preparing customer or user interviews. | [Card](evidence/momtest-interviewing.json) |
| [morning-pulse](skills/morning-pulse/SKILL.md) | Summarise current commitments, blockers and priority decisions. Use when asked what needs attention today, or for a daily status. | [Card](evidence/morning-pulse.json) |
| [motion-notation-prompting](skills/motion-notation-prompting/SKILL.md) | Use Laban effort notation in video prompts for smoother, more expressive movement. Use when AI video movement looks stiff, floaty or lifeless. | [Card](evidence/motion-notation-prompting.json) |
| [motivation-habit-design](skills/motivation-habit-design/SKILL.md) | Sustain learning with motivation, habit design and realistic pacing. Use when someone keeps quitting, procrastinating or missing study sessions. | [Card](evidence/motivation-habit-design.json) |
| [multi-shot-storytelling](skills/multi-shot-storytelling/SKILL.md) | Plan multi-shot generated video with continuity, shot grammar and block-boundary management. Use when an AI video needs several connected shots. For still panels use storyboard-to-shots. | [Card](evidence/multi-shot-storytelling.json) |
| [negotiation-batna-discipline](skills/negotiation-batna-discipline/SKILL.md) | Negotiate from a prepared BATNA with objective criteria and a ledger. Use when haggling over a price, making an offer or answering a counter-offer. | [Card](evidence/negotiation-batna-discipline.json) |
| [new-provider-onboarding](skills/new-provider-onboarding/SKILL.md) | Bring a new route into use safely: limit exposure, verify behaviour in place, and confirm the terms you graded still hold once you are a customer. Use when starting to send real traffic to a newly chosen provider. | [Card](evidence/new-provider-onboarding.json) |
| [observability-instrumentation](skills/observability-instrumentation/SKILL.md) | Instrument systems with metrics, logs and traces to answer questions in production. Use when adding metrics, logs or traces, or when nobody can tell why a service is slow. For AI agents use agent-observability-instrumentation. | [Card](evidence/observability-instrumentation.json) |
| [obsidian](skills/obsidian/SKILL.md) | Read, search and create notes in an Obsidian vault. Use only when the user mentions Obsidian or their vault. For any other wiki or notes system use linked-knowledge-maintenance. | [Card](evidence/obsidian.json) |
| [offensive-scope-discipline](skills/offensive-scope-discipline/SKILL.md) | Enforce scope, evidence-handling and legal boundaries through the whole engagement. Use when starting or running any authorised security test. | [Card](evidence/offensive-scope-discipline.json) |
| [on-call-support-reference](skills/on-call-support-reference/SKILL.md) | Use when designing or improving sustainable on-call support. | [Card](evidence/on-call-support-reference.json) |
| [openapi-spec-authoring](skills/openapi-spec-authoring/SKILL.md) | Author precise API specifications as the single source of truth. Use when writing, reviewing or validating an OpenAPI or Swagger file. | [Card](evidence/openapi-spec-authoring.json) |
| [operability-and-rollout-design](skills/operability-and-rollout-design/SKILL.md) | Design for running the system: SLIs and alerts, the four golden signals, dashboards, logs and traces, safe staged rollout and rollback, migrations and runbooks. Use when planning how a new system will be monitored, deployed and rolled back. | [Card](evidence/operability-and-rollout-design.json) |
| [orchestration-scheduling-design](skills/orchestration-scheduling-design/SKILL.md) | Orchestrate multi-step workflows with dependencies, retries and idempotency. Use when jobs must run in order, on a schedule or after each other, or cron jobs collide. | [Card](evidence/orchestration-scheduling-design.json) |
| [out-of-scope-and-wontfix-kb](skills/out-of-scope-and-wontfix-kb/SKILL.md) | Record declined and deferred requests as searchable per-concept entries, so the same request is answered once rather than re-litigated. Use when declining a feature request, or when the same request keeps coming back. | [Card](evidence/out-of-scope-and-wontfix-kb.json) |
| [overload-and-traffic-management](skills/overload-and-traffic-management/SKILL.md) | Keep a system useful under overload with timeouts, retry budgets, rate limits, admission control and load shedding. Use when traffic spikes, retries pile up or one slow service drags down others. | [Card](evidence/overload-and-traffic-management.json) |
| [perf-regression-monitoring](skills/perf-regression-monitoring/SKILL.md) | Guard performance with CI budgets, RUM alerting and perf-reviewed diffs. Use when a site got slower after a release, or to catch that automatically. | [Card](evidence/perf-regression-monitoring.json) |
| [phased-plan-execution](skills/phased-plan-execution/SKILL.md) | Execute phased implementation plans with batched. | [Card](evidence/phased-plan-execution.json) |
| [pipeline-quality-observability](skills/pipeline-quality-observability/SKILL.md) | Build rerunnable, observable pipelines with data-quality gates and lineage. Use when building or fixing an ETL or ELT job, a backfill, or data that arrives wrong, late or twice. | [Card](evidence/pipeline-quality-observability.json) |
| [plugin-compat-auditing](skills/plugin-compat-auditing/SKILL.md) | Audit plugin/tool surfaces for compat, permission and lifecycle safety across harnesses. Use when adding a plugin, or when plugins break after an upgrade. | [Card](evidence/plugin-compat-auditing.json) |
| [policy-to-control-decomposition](skills/policy-to-control-decomposition/SKILL.md) | Turn a written policy into enforceable controls, marking each one decidable and machine-checkable or explicitly human-only. Use when a policy, standard or regulation must become something an AI system really enforces. | [Card](evidence/policy-to-control-decomposition.json) |
| [post-purchase-tco](skills/post-purchase-tco/SKILL.md) | Weigh running cost, warranty and resale, not just purchase price. Use when comparing what items cost to own over time. For business software use total-cost-of-ownership-analysis. | [Card](evidence/post-purchase-tco.json) |
| [pr-disposition-and-salvage](skills/pr-disposition-and-salvage/SKILL.md) | Choose and record what happens to a reviewed pull request — accept, accept with changes, take over, supersede or decline — with accurate credit. Use when deciding whether to merge, rework, take over or close someone's pull request. | [Card](evidence/pr-disposition-and-salvage.json) |
| [practice-based-learning](skills/practice-based-learning/SKILL.md) | Use when designing practice with observable learning evidence. | [Card](evidence/practice-based-learning.json) |
| [practice-loop-design](skills/practice-loop-design/SKILL.md) | Turn a target task into bounded corrective practice. Use when someone wants to get better at a task themselves, not just have it done. | [Card](evidence/practice-loop-design.json) |
| [prd-authoring](skills/prd-authoring/SKILL.md) | Write outcome-first product requirement docs with pre-committed success metrics. Use when asked for a PRD, product brief or feature requirements. | [Card](evidence/prd-authoring.json) |
| [pre-deletion-backup-and-retention-proof](skills/pre-deletion-backup-and-retention-proof/SKILL.md) | Prove an item is genuinely recoverable before removing it: backup exists, is consistent, and is restorable — not merely present. | [Card](evidence/pre-deletion-backup-and-retention-proof.json) |
| [precision-editing](skills/precision-editing/SKILL.md) | Edit for active voice, consistency, testability and BLUF ordering. Use when asked to tighten, proofread or clarify technical writing. | [Card](evidence/precision-editing.json) |
| [price-claim-sanity-check](skills/price-claim-sanity-check/SKILL.md) | Test a price against the upstream reference: anything materially below wholesale needs an explanation before it becomes a recommendation. | [Card](evidence/price-claim-sanity-check.json) |
| [pricing-strategy](skills/pricing-strategy/SKILL.md) | Choose or revise pricing from value, cost, alternatives and willingness to pay. Use when setting a price, designing plans or tiers, comparing competitor pricing, or considering a price change. | [Card](evidence/pricing-strategy.json) |
| [problem-elimination-loop](skills/problem-elimination-loop/SKILL.md) | Convert recurring tickets into permanent fixes via problem management discipline. Use when the same support issue keeps coming back. | [Card](evidence/problem-elimination-loop.json) |
| [process-architecture-levels](skills/process-architecture-levels/SKILL.md) | Organise processes into a Level 1 to 4 hierarchy with consistent names and numbers, each child traceable to its parent. Use when mapping a whole department or business, or deciding how deep to map. | [Card](evidence/process-architecture-levels.json) |
| [process-improvement-opportunity-analysis](skills/process-improvement-opportunity-analysis/SKILL.md) | Analyse a current process for handoffs, rework, waits, duplicate entry and control gaps, and build an evidenced list of improvements. Use when asked how to improve, speed up or fix a process. | [Card](evidence/process-improvement-opportunity-analysis.json) |
| [process-map-validation-and-signoff](skills/process-map-validation-and-signoff/SKILL.md) | Prove process maps before sign-off: trace every element to evidence, run structural and cross-level consistency checks, walk paths with the people who do the work, and record versions, approvals and open questions. | [Card](evidence/process-map-validation-and-signoff.json) |
| [process-map-visual-standard](skills/process-map-visual-standard/SKILL.md) | Apply one visual standard to process maps: sizes, spacing, lines, lanes, fonts, accessible colours, legend and titles, with a checking script. Use when maps look messy or inconsistent, or before sharing them. | [Card](evidence/process-map-visual-standard.json) |
| [process-notation-selection](skills/process-notation-selection/SKILL.md) | Choose and draw the right non-BPMN map: value chain, SIPOC, flowchart, swimlane, value stream map or diagram as code. Use when unsure which diagram suits the question, or asked for a swimlane or flowchart. | [Card](evidence/process-notation-selection.json) |
| [process-source-elicitation](skills/process-source-elicitation/SKILL.md) | Extract a cited list of process facts from transcripts, notes, SOPs and tickets: actors, steps, decisions, exceptions, conflicts and open questions. Use when starting a process map from interviews or documents. | [Card](evidence/process-source-elicitation.json) |
| [production-health-ownership](skills/production-health-ownership/SKILL.md) | Own production health: capacity, incident command, blameless postmortems. Use when a service is down or degraded, for on-call, capacity planning or a postmortem. For security breaches use incident-response-lifecycle. | [Card](evidence/production-health-ownership.json) |
| [profiling-methodology](skills/profiling-methodology/SKILL.md) | Diagnose performance from measurement, not guesswork: profile, attribute, verify. Use when something is slow and nobody knows why. | [Card](evidence/profiling-methodology.json) |
| [progressive-delivery-and-rollback](skills/progressive-delivery-and-rollback/SKILL.md) | Ship with canaries, abort criteria, and rollback proven before it is needed. | [Card](evidence/progressive-delivery-and-rollback.json) |
| [project-health-and-maintainer-load-review](skills/project-health-and-maintainer-load-review/SKILL.md) | Run a health and workload review of an open-source project. Use when a maintainer is overwhelmed, the backlog is growing, or for a monthly or quarterly check. | [Card](evidence/project-health-and-maintainer-load-review.json) |
| [prompt-eval-regression](skills/prompt-eval-regression/SKILL.md) | Gate prompt/agent changes behind fixed eval sets with measured before/after. | [Card](evidence/prompt-eval-regression.json) |
| [prompt-injection-defence](skills/prompt-injection-defence/SKILL.md) | Defend agents and prompts against injection and untrusted-content attacks. Use when an agent reads web pages, emails, files or other untrusted text. | [Card](evidence/prompt-injection-defence.json) |
| [prompt-interface-design](skills/prompt-interface-design/SKILL.md) | Design prompts as versioned, structured interfaces with stated contracts. Use when writing or improving a system prompt or reusable prompt. | [Card](evidence/prompt-interface-design.json) |
| [proportionate-research-design](skills/proportionate-research-design/SKILL.md) | Match research method to the decision at stake; decide before you research. | [Card](evidence/proportionate-research-design.json) |
| [provider-brief-authoring](skills/provider-brief-authoring/SKILL.md) | Write a provider recommendation with ranked routes, verdicts, rejected options and remaining risk. Use when a decision-maker needs one clear answer on which AI provider to use. | [Card](evidence/provider-brief-authoring.json) |
| [provider-discovery-and-model-sourcing](skills/provider-discovery-and-model-sourcing/SKILL.md) | Sweep for every route to a model — direct, aggregator, reseller, free tier, credit grant — and map a required model to the routes that serve it. Use when asked where to get access to an AI model, or for a cheaper route. | [Card](evidence/provider-discovery-and-model-sourcing.json) |
| [provider-identity-and-payment-integrity](skills/provider-identity-and-payment-integrity/SKILL.md) | Establish who runs an AI provider and how payment moves. Use before paying an unfamiliar provider, or when a service looks like a scam. | [Card](evidence/provider-identity-and-payment-integrity.json) |
| [purposeful-motion](skills/purposeful-motion/SKILL.md) | Use motion to orient, explain and confirm — within reduced-motion constraints. Use when adding or reviewing animation, transitions or scroll effects. | [Card](evidence/purposeful-motion.json) |
| [qfs-authoring](skills/qfs-authoring/SKILL.md) | Turn demo promises into qualification functional specifications with traceable evidence. Use when promises made in a demo must become testable scope. | [Card](evidence/qfs-authoring.json) |
| [quarantine-move-and-restore-safety](skills/quarantine-move-and-restore-safety/SKILL.md) | Move suspect items to quarantine reversibly, and prove the restore path works before anything is finally removed. | [Card](evidence/quarantine-move-and-restore-safety.json) |
| [query-and-index-optimisation](skills/query-and-index-optimisation/SKILL.md) | Optimise queries from measured plans; index by selectivity and cost. Use when a database query is slow, CPU is high, or you are choosing an index. | [Card](evidence/query-and-index-optimisation.json) |
| [rag-retrieval-design](skills/rag-retrieval-design/SKILL.md) | Design retrieval-augmented generation: chunking, retrieval quality and grounding. Use when a chatbot over documents gives wrong, missing or made-up answers. For the whole system use ai-systems-rag-architecture. | [Card](evidence/rag-retrieval-design.json) |
| [rail-adversarial-review](skills/rail-adversarial-review/SKILL.md) | Attack the rails themselves: verify the verifier, and produce rail-breach findings rather than exploit reports. Use when red-teaming a guardrail you own or are authorised to test. | [Card](evidence/rail-adversarial-review.json) |
| [rail-failure-mode-and-budget](skills/rail-failure-mode-and-budget/SKILL.md) | Specify how each rail fails, and give it a false-action and latency budget so it cannot silently degrade into either a rubber stamp or a wall. Use before a guardrail goes live, or when it blocks too much, too little or adds delay. | [Card](evidence/rail-failure-mode-and-budget.json) |
| [rail-runtime-wiring](skills/rail-runtime-wiring/SKILL.md) | Wire rails into the live path so they actually run — with ordering, timeouts, telemetry and a kill switch that works. Use when putting a guardrail into production, or checking that it really runs. | [Card](evidence/rail-runtime-wiring.json) |
| [reactive-render-verification](skills/reactive-render-verification/SKILL.md) | Verify the built interface against the approved design direction: rendered fidelity, content honesty and live interaction evidence. Use when a page is built and you must confirm it matches the approved design. | [Card](evidence/reactive-render-verification.json) |
| [recon-enumeration-methodology](skills/recon-enumeration-methodology/SKILL.md) | Run structured reconnaissance and enumeration to map attack surface in scope. Use when an authorised test needs a list of hosts, services and entry points. | [Card](evidence/recon-enumeration-methodology.json) |
| [reference-doc-generation](skills/reference-doc-generation/SKILL.md) | Generate accurate reference docs from source so they never drift. Use when documenting an API, command line or configuration options. | [Card](evidence/reference-doc-generation.json) |
| [regression-attribution](skills/regression-attribution/SKILL.md) | Work out which test failures a change caused by running the same tests on two revisions. Use when tests fail after a merge, upgrade or refactor and it is unclear which failures are new. | [Card](evidence/regression-attribution.json) |
| [release-notes-and-changelog](skills/release-notes-and-changelog/SKILL.md) | Produce release notes a user can act on: what changed for them, breaking changes first, contributors credited beyond code. Use when preparing a release or updating a changelog. | [Card](evidence/release-notes-and-changelog.json) |
| [release-permission-review](skills/release-permission-review/SKILL.md) | Review changed build, publishing and deployment policies: who may release, what a change authorises, and the approval that separates testing from releasing. Use when a change touches workflow permissions, deploy roles, publish tokens or environment approvals. | [Card](evidence/release-permission-review.json) |
| [release-quality-gates](skills/release-quality-gates/SKILL.md) | Decide whether a change is ready to ship by checking evidence against each release promise. Use when asked if an app, feature or automation is ready to release, or to define its quality gates. | [Card](evidence/release-quality-gates.json) |
| [release-readiness-manager](skills/release-readiness-manager/SKILL.md) | Run pre-release checks, release-day execution and post-release verification end to end. Use when a release date is near and someone must run the checklist and the day itself. | [Card](evidence/release-readiness-manager.json) |
| [replication-and-consistency-design](skills/replication-and-consistency-design/SKILL.md) | Choose replication and consistency per operation, and keep multi-step changes correct with outbox, sagas and idempotency. Use when data must survive failures or stay in step across services or regions. | [Card](evidence/replication-and-consistency-design.json) |
| [requirement-spec-matching](skills/requirement-spec-matching/SKILL.md) | Match purchases to real requirements so the cheapest fit wins, not the cheapest item. Use when unsure which model or spec to buy, or whether a cheaper item will do. | [Card](evidence/requirement-spec-matching.json) |
| [resource-oriented-contract-design](skills/resource-oriented-contract-design/SKILL.md) | Design API contracts around resources and standard methods, not internal schemas. Use when designing or reviewing REST-style endpoints, resources or methods. | [Card](evidence/resource-oriented-contract-design.json) |
| [responsive-layout-systems](skills/responsive-layout-systems/SKILL.md) | Build layouts that adapt with fluid systems, not fixed breakpoint patches. Use when a layout breaks on mobile, tablets, zoom or long text. | [Card](evidence/responsive-layout-systems.json) |
| [retrieval-and-spacing-design](skills/retrieval-and-spacing-design/SKILL.md) | Build learning plans around retrieval practice and spaced intervals. Use when making a revision or study plan, flashcards, or asking how to remember something. | [Card](evidence/retrieval-and-spacing-design.json) |
| [reviewed-agent-development](skills/reviewed-agent-development/SKILL.md) | Execute plans via reviewed agent tasks (2-stage review). | [Card](evidence/reviewed-agent-development.json) |
| [reviewer-delegation-and-codeowners](skills/reviewer-delegation-and-codeowners/SKILL.md) | Delegate review authority with CODEOWNERS and reviewer expectations, so the maintainer stops being the bottleneck on every path. Use when one person reviews everything, or a CODEOWNERS file needs writing or fixing. | [Card](evidence/reviewer-delegation-and-codeowners.json) |
| [ringed-technology-recommendation](skills/ringed-technology-recommendation/SKILL.md) | Output Adopt/Trial/Assess/Caution rings with rationale, expiry and re-assessment triggers. Use when asked whether to adopt a tool, library or framework. | [Card](evidence/ringed-technology-recommendation.json) |
| [risk-protection-review](skills/risk-protection-review/SKILL.md) | Protect against catastrophic risk; review net worth and cover on a rhythm. Use when asking about insurance, emergency funds or what happens if income stops. | [Card](evidence/risk-protection-review.json) |
| [risk-register-manager](skills/risk-register-manager/SKILL.md) | Build and maintain project risk registers with owners, triggers and re-scoring cadence. Use when asked what could go wrong on a project, or to track its risks. | [Card](evidence/risk-register-manager.json) |
| [run-the-docs](skills/run-the-docs/SKILL.md) | Prove that a guide, README or tutorial works by following it in a clean copy, as a new reader would. Use when writing, updating or checking documentation with commands or code, or when readers say the instructions do not work. | [Card](evidence/run-the-docs.json) |
| [runtime-rendering-performance](skills/runtime-rendering-performance/SKILL.md) | Fix runtime performance: rendering, main-thread work, and memory. Use when scrolling, typing or animation stutters, or a page uses more and more memory. | [Card](evidence/runtime-rendering-performance.json) |
| [safe-automation-delivery](skills/safe-automation-delivery/SKILL.md) | Deliver automations that are idempotent, observable, rollback-safe, and failure-bounded. Use when building or changing a script, scheduled job or workflow that changes real data. | [Card](evidence/safe-automation-delivery.json) |
| [safe-deletion-proposal-and-gate](skills/safe-deletion-proposal-and-gate/SKILL.md) | Propose deletions behind an explicit human gate, with confidence, reason and a restore reference for anything destructive. Use when asked to delete, clean up or free space and a person must approve the list first. | [Card](evidence/safe-deletion-proposal-and-gate.json) |
| [safe-demo-environments](skills/safe-demo-environments/SKILL.md) | Use when booting fake-data app demos for screenshots. | [Card](evidence/safe-demo-environments.json) |
| [safety-redteam-eval](skills/safety-redteam-eval/SKILL.md) | Evaluate model safety and robustness with adversarial and red-team testing. Use when testing a model or assistant for jailbreaks, harmful output or misuse. | [Card](evidence/safety-redteam-eval.json) |
| [scheduled-job-audit](skills/scheduled-job-audit/SKILL.md) | Audit scheduled jobs from intent through verified delivery. Use when checking whether cron or scheduled jobs really run, deliver and are still needed. | [Card](evidence/scheduled-job-audit.json) |
| [scheduled-output-contract](skills/scheduled-output-contract/SKILL.md) | Produce concise, verifiable output from scheduled tasks. Use when a scheduled job sends reports or alerts that are noisy, empty or unclear. | [Card](evidence/scheduled-output-contract.json) |
| [schema-design-and-evolution](skills/schema-design-and-evolution/SKILL.md) | Design schemas from access patterns; evolve them without breaking consumers. Use when creating or altering tables, planning a migration, or asking how to model some data. | [Card](evidence/schema-design-and-evolution.json) |
| [search-acquisition-audit](skills/search-acquisition-audit/SKILL.md) | Prioritise search fixes without invented forecasts. Use when pages are not ranking, not indexed or losing search traffic, or for an SEO audit. | [Card](evidence/search-acquisition-audit.json) |
| [security-binary-investigation](skills/security-binary-investigation/SKILL.md) | Investigate binaries for security-relevant behaviour: launch chains, injection, persistence, obfuscation and qualified impact. Use when asked whether a program is malicious or what a suspicious file does. | [Card](evidence/security-binary-investigation.json) |
| [security-posture-triage](skills/security-posture-triage/SKILL.md) | Triage a tool's permission footprint and data boundaries before it touches real systems. | [Card](evidence/security-posture-triage.json) |
| [self-host-and-serving-stack](skills/self-host-and-serving-stack/SKILL.md) | Stand a decision model up locally and prove the deployment matches the benchmark, including which conversion path puts the decision head where. Use when running a small classifier on your own hardware. For large language models use engine-configuration-and-boot-verification. | [Card](evidence/self-host-and-serving-stack.json) |
| [seller-verification-protocol](skills/seller-verification-protocol/SKILL.md) | Verify sellers and listings before money moves; buyer-protected rails only. | [Card](evidence/seller-verification-protocol.json) |
| [service-blueprinting](skills/service-blueprinting/SKILL.md) | Map a customer journey onto the service system behind it: frontstage, backstage, support, owners and wait points. Use when a service breaks down between teams, or handoffs and waits need mapping. | [Card](evidence/service-blueprinting.json) |
| [session-librarian](skills/session-librarian/SKILL.md) | Find, rename, archive or tidy past agent conversations. Use when looking for an earlier chat or cleaning up session history. | [Card](evidence/session-librarian.json) |
| [simple-long-horizon-investing](skills/simple-long-horizon-investing/SKILL.md) | Invest the gap simply: low-cost, diversified, tax-wrapped, on schedule. Use when asked how to start investing, or whether a fund or fee is sensible. | [Card](evidence/simple-long-horizon-investing.json) |
| [simplify-swarm](skills/simplify-swarm/SKILL.md) | Use after writing or modifying code to simplify it with three parallel read-only agents (Hygiene, Clarity, Correctness) applied in SAFE→CAREFUL→RISKY order. | [Card](evidence/simplify-swarm.json) |
| [simplify-swarm-candidate](skills/simplify-swarm-candidate/SKILL.md) | Use when simplifying working changes through hygiene, clarity and correctness analysis. | [Card](evidence/simplify-swarm-candidate.json) |
| [skill-authoring](skills/skill-authoring/SKILL.md) | Write focused, portable skills with observable verification. Use when creating or improving a SKILL.md file for an AI agent. | [Card](evidence/skill-authoring.json) |
| [skill-catalogue-audit](skills/skill-catalogue-audit/SKILL.md) | Audit a whole library of agent skills for duplicates, weak triggers, broken links and unproven value. Use when a skill collection has grown and you need to decide what to keep, fix, merge or retire. | [Card](evidence/skill-catalogue-audit.json) |
| [skill-portfolio-evidence-review](skills/skill-portfolio-evidence-review/SKILL.md) | Link skill investments to demonstrated work and demand. Use when deciding what to learn next for work, or whether a course or certificate is worth it. | [Card](evidence/skill-portfolio-evidence-review.json) |
| [slo-and-error-budget-operations](skills/slo-and-error-budget-operations/SKILL.md) | Define user-side SLOs, operate error budgets, alert on symptoms and burn rates. Use when setting uptime or latency targets, defining SLOs, or fixing noisy alerts. | [Card](evidence/slo-and-error-budget-operations.json) |
| [source-discovery-search](skills/source-discovery-search/SKILL.md) | Find candidate sources online and locally, then confirm with the user before proceeding. | [Card](evidence/source-discovery-search.json) |
| [source-legitimacy-grading-and-leeway](skills/source-legitimacy-grading-and-leeway/SKILL.md) | Grade whether an AI provider is trustworthy enough to use, treating new ones fairly. Use when asked if a provider or reseller is legitimate or safe. | [Card](evidence/source-legitimacy-grading-and-leeway.json) |
| [sre-incident-response-reference](skills/sre-incident-response-reference/SKILL.md) | Apply Google SRE incident response principles and roles. Use when running an outage and assigning incident roles. | [Card](evidence/sre-incident-response-reference.json) |
| [stack-compatibility-check](skills/stack-compatibility-check/SKILL.md) | Check whether a tool fits the existing stack, skills and constraints. Use when asked whether a tool will work with what you already run. | [Card](evidence/stack-compatibility-check.json) |
| [storage-pressure-and-reclaim-forensics](skills/storage-pressure-and-reclaim-forensics/SKILL.md) | Find where space actually went when usage is unexplained — with a 100% certainty bar, not an estimate. | [Card](evidence/storage-pressure-and-reclaim-forensics.json) |
| [story-slicing](skills/story-slicing/SKILL.md) | Split features into thin, vertical, INVEST-shaped stories that deliver value. Use when a story or epic is too big, or needs acceptance criteria. | [Card](evidence/story-slicing.json) |
| [storyboard-to-shots](skills/storyboard-to-shots/SKILL.md) | Convert a story or script into sequential storyboard panels with generation-ready prompts. Use when turning a script or story into comic panels or a storyboard. For video clips use multi-shot-storytelling. | [Card](evidence/storyboard-to-shots.json) |
| [streaming-vs-batch-design](skills/streaming-vs-batch-design/SKILL.md) | Choose streaming or batch by latency need, and design each correctly. Use when asked whether data needs to be real time, or designing a stream or batch job. | [Card](evidence/streaming-vs-batch-design.json) |
| [style-vocabulary-selection](skills/style-vocabulary-selection/SKILL.md) | Choose named styles from curated libraries instead of ad-hoc adjective soup. Use when an image style is vague and needs naming before generating. | [Card](evidence/style-vocabulary-selection.json) |
| [summary-accuracy-checks](skills/summary-accuracy-checks/SKILL.md) | Independently check a written summary, digest or handoff against its source for lost, contradicted or overstated claims. Use when asked if a summary is accurate or missing something. | [Card](evidence/summary-accuracy-checks.json) |
| [survey-quant-research](skills/survey-quant-research/SKILL.md) | Design surveys and quant research that measure without misleading. Use when writing or reviewing a questionnaire or survey. | [Card](evidence/survey-quant-research.json) |
| [system-design-document-and-review](skills/system-design-document-and-review/SKILL.md) | Write or review a system design document, with a template, worked example and completeness checker. Use when asked for a design doc or RFC, or to review one. | [Card](evidence/system-design-document-and-review.json) |
| [system-design-requirements-and-slos](skills/system-design-requirements-and-slos/SKILL.md) | Turn a vague system brief into scoped functional requirements, measurable SLOs, constraints and a written assumptions list before any architecture is drawn. | [Card](evidence/system-design-requirements-and-slos.json) |
| [system-governance-and-adoption](skills/system-governance-and-adoption/SKILL.md) | Govern contributions, lint drift, and track adoption as the success metric. Use when teams ignore or bypass a design system, or contributions need rules. | [Card](evidence/system-governance-and-adoption.json) |
| [system-security-design](skills/system-security-design/SKILL.md) | Build security into a system design: trust boundaries, identity, permissions, secrets, encryption and tenant isolation. Use when designing a new system or threat-modelling one. | [Card](evidence/system-security-design.json) |
| [systematic-debugging](skills/systematic-debugging/SKILL.md) | Find and prove root causes before applying one verified fix. | [Card](evidence/systematic-debugging.json) |
| [task-board-orchestration](skills/task-board-orchestration/SKILL.md) | Decomposition playbook + specialist-roster conventions. | [Card](evidence/task-board-orchestration.json) |
| [tax-wrapper-optimisation](skills/tax-wrapper-optimisation/SKILL.md) | Use tax-advantaged wrappers and allowances before taxable accounts. | [Card](evidence/tax-wrapper-optimisation.json) |
| [team-topologies-reference](skills/team-topologies-reference/SKILL.md) | Apply Team Topologies concepts to improve value flow. Use when team structure or ownership is slowing delivery. | [Card](evidence/team-topologies-reference.json) |
| [technical-diagramming](skills/technical-diagramming/SKILL.md) | Communicate systems and flows with clear, purposeful diagrams. Use when a document needs a flow, sequence, state or dependency diagram. | [Card](evidence/technical-diagramming.json) |
| [temporal-animation-techniques](skills/temporal-animation-techniques/SKILL.md) | Translate traditional animation timing vocabulary into H3 temporal behaviour. Use when AI video should look hand-drawn, or move on twos or threes. | [Card](evidence/temporal-animation-techniques.json) |
| [terminal-demo-video](skills/terminal-demo-video/SKILL.md) | Record real CLI demo videos as MP4 for feature demos. Use when showing a command-line tool working on video. | [Card](evidence/terminal-demo-video.json) |
| [test-driven-development](skills/test-driven-development/SKILL.md) | Build production behaviour through witnessed RED, minimal GREEN and safe refactoring. Use when adding or changing behaviour in code, or when asked for TDD. | [Card](evidence/test-driven-development.json) |
| [test-evidence-integrity](skills/test-evidence-integrity/SKILL.md) | Produce trustworthy test and release evidence without hidden gaps. Use when test results decide whether a bug is fixed, a change can merge or a release can ship. | [Card](evidence/test-evidence-integrity.json) |
| [test-strategy-shapes](skills/test-strategy-shapes/SKILL.md) | Choose test distribution and advanced techniques by architecture. Use when planning what to test, or when a slow suite still misses bugs. | [Card](evidence/test-strategy-shapes.json) |
| [theming-multibrand](skills/theming-multibrand/SKILL.md) | Support theming, dark mode and multi-brand from one token architecture. Use when adding dark mode, themes or a second brand. | [Card](evidence/theming-multibrand.json) |
| [third-party-api-integration](skills/third-party-api-integration/SKILL.md) | Integrate external APIs handling auth lifecycles, webhook verification and environment parity. Use when connecting to Stripe, a CRM or any outside API, or when a webhook signature or token refresh fails. | [Card](evidence/third-party-api-integration.json) |
| [threat-intel-forensics](skills/threat-intel-forensics/SKILL.md) | Trace what an attacker did and how far it spread, and judge whether a threat report affects you. Use when investigating evidence after an attack is contained, or reading threat intelligence. For a live attack use incident-response-lifecycle. | [Card](evidence/threat-intel-forensics.json) |
| [three-amigos-workshop](skills/three-amigos-workshop/SKILL.md) | Run 3 Amigos sessions that turn stories into example-driven acceptance criteria. Use when requirements are vague or disputed before development starts. | [Card](evidence/three-amigos-workshop.json) |
| [tiered-support-triage](skills/tiered-support-triage/SKILL.md) | Run first/second-line support with precise escalation and tier-appropriate metrics. Use when sorting support tickets or deciding when to escalate. | [Card](evidence/tiered-support-triage.json) |
| [timeboxed-adoption-trial](skills/timeboxed-adoption-trial/SKILL.md) | Design and run the smallest reversible experiment that produces keep/kill evidence. Use when trying out a tool before committing to it. | [Card](evidence/timeboxed-adoption-trial.json) |
| [toil-elimination-sequence](skills/toil-elimination-sequence/SKILL.md) | Measure toil, then eliminate, simplify, and only then automate — with evidence at each step. Use when asked to automate a repetitive task, before writing any script. | [Card](evidence/toil-elimination-sequence.json) |
| [token-cost-latency-optimisation](skills/token-cost-latency-optimisation/SKILL.md) | Optimise prompt and agent loops for token cost and latency without losing quality. Use when an AI feature is too slow or expensive. | [Card](evidence/token-cost-latency-optimisation.json) |
| [tool-function-calling-design](skills/tool-function-calling-design/SKILL.md) | Design agent tools and function calling for reliable, bounded execution. Use when defining tools or functions for an AI agent, or when it picks the wrong one. | [Card](evidence/tool-function-calling-design.json) |
| [total-cost-of-ownership-analysis](skills/total-cost-of-ownership-analysis/SKILL.md) | Evaluate tools on total cost of ownership, not sticker price. Use when comparing software, or build versus buy, on cost. | [Card](evidence/total-cost-of-ownership-analysis.json) |
| [travel-booking-tracker](skills/travel-booking-tracker/SKILL.md) | Track reservations, payment deadlines and pre-departure confirmations in one place. Use when bookings, references and cancellation dates need keeping straight. | [Card](evidence/travel-booking-tracker.json) |
| [travel-deal-scout](skills/travel-deal-scout/SKILL.md) | Find, fetch and compare live travel deals and quotes against requirements. Use when looking for flights, hotels or packages, or comparing quotes. | [Card](evidence/travel-deal-scout.json) |
| [travel-destination-research](skills/travel-destination-research/SKILL.md) | Research destinations against traveller needs with seasonality and advisory checks. Use when asked where to go, or when is the best time to visit. | [Card](evidence/travel-destination-research.json) |
| [travel-itinerary-builder](skills/travel-itinerary-builder/SKILL.md) | Build paced day-by-day itineraries with anchors, backups and honest trade-offs. Use when asked to plan a trip day by day. | [Card](evidence/travel-itinerary-builder.json) |
| [travel-logistics-checklist](skills/travel-logistics-checklist/SKILL.md) | Build the documents, deadlines, health and money checklist for a confirmed trip. Use when asked about visas, passports, packing or what to do before a trip. | [Card](evidence/travel-logistics-checklist.json) |
| [typed-decision-model-anatomy-and-question-design](skills/typed-decision-model-anatomy-and-question-design/SKILL.md) | Explain how small decision models work, and design the question and options they answer. Use when considering a classifier for a yes/no or pick-one decision, or when option wording changes results. | [Card](evidence/typed-decision-model-anatomy-and-question-design.json) |
| [ui-component-composition](skills/ui-component-composition/SKILL.md) | Build UI from the design system's tokens and components; compose, don't invent. Use when building interface screens from an existing component library. | [Card](evidence/ui-component-composition.json) |
| [unit-economics-normaliser](skills/unit-economics-normaliser/SKILL.md) | Normalise every price onto one comparable basis, so token, seat, credit and subscription pricing can be compared honestly. Use when comparing AI provider prices, plans or credits. | [Card](evidence/unit-economics-normaliser.json) |
| [unused-orphan-and-load-bearing-confirmation](skills/unused-orphan-and-load-bearing-confirmation/SKILL.md) | Classify a candidate as unused or orphan only after proving nothing load-bearing depends on it — the reverse burden of proof. | [Card](evidence/unused-orphan-and-load-bearing-confirmation.json) |
| [usability-testing-design](skills/usability-testing-design/SKILL.md) | Run task-based usability tests that reveal what users actually do. Use when checking whether people can use a product or prototype. | [Card](evidence/usability-testing-design.json) |
| [ux-flow-and-heuristics](skills/ux-flow-and-heuristics/SKILL.md) | Design flows that never make users think; apply usability heuristics systematically. Use when designing or fixing sign-up, checkout, onboarding or any multi-step flow. | [Card](evidence/ux-flow-and-heuristics.json) |
| [vendor-lockin-exit-assessment](skills/vendor-lockin-exit-assessment/SKILL.md) | Assess vendor lock-in and design an exit before committing. | [Card](evidence/vendor-lockin-exit-assessment.json) |
| [verdict-and-terms-change-governance](skills/verdict-and-terms-change-governance/SKILL.md) | Re-test when a provider changes and communicate the change: verdicts expire, and silent term changes are the common failure. | [Card](evidence/verdict-and-terms-change-governance.json) |
| [video-cost-routing](skills/video-cost-routing/SKILL.md) | Route video generation to the right model by budget, quality and latency needs. Use when choosing an AI video model, or when video generation costs too much. | [Card](evidence/video-cost-routing.json) |
| [visual-hierarchy-craft](skills/visual-hierarchy-craft/SKILL.md) | Build screens with clear hierarchy, deliberate spacing and confident, context-appropriate colour. Use when a screen looks cluttered, flat or confusing, or needs better layout, type or colour. | [Card](evidence/visual-hierarchy-craft.json) |
| [vulnerability-management-prioritisation](skills/vulnerability-management-prioritisation/SKILL.md) | Prioritise and remediate vulnerabilities by real exploitability and exposure. Use when a scanner returns too many findings, or deciding which CVEs to patch first. | [Card](evidence/vulnerability-management-prioritisation.json) |
| [watch-register-and-exit-operations](skills/watch-register-and-exit-operations/SKILL.md) | Run the watch register and execute clean exits: track every route, spot decay early, and leave without losing data or breaking a dependency. Use when tracking providers you rely on, or leaving one safely. | [Card](evidence/watch-register-and-exit-operations.json) |
| [wcag-conformance-audit](skills/wcag-conformance-audit/SKILL.md) | Audit interfaces against WCAG 2.2 AA with POUR structure and named techniques. Use when asked if a site or app is accessible, or for a WCAG, ADA or EAA audit or sign-off. | [Card](evidence/wcag-conformance-audit.json) |
| [web-app-exploitation-technique](skills/web-app-exploitation-technique/SKILL.md) | Test web apps against the OWASP-class vulnerabilities with verified exploitation. Use when security testing a website or web app you are authorised to test. | [Card](evidence/web-app-exploitation-technique.json) |
| [wiki-automation-llm](skills/wiki-automation-llm/SKILL.md) | Automatically feed outside sources into a wiki or knowledge base with sources and dates. Use when setting up recurring ingestion of articles, papers or feeds. | [Card](evidence/wiki-automation-llm.json) |
| [wire-contract-conformance-and-determinism](skills/wire-contract-conformance-and-determinism/SKILL.md) | Verify a model or port against the wire contract it claims to implement — because most ports fail on contract details, not on model quality. Use when swapping in a port or self-hosted copy of a decision-model API. | [Card](evidence/wire-contract-conformance-and-determinism.json) |
| [workflow-incident-readiness](skills/workflow-incident-readiness/SKILL.md) | Design automations to be operable during incidents: ownership, runbooks, drills. Use when an automation that people depend on needs an owner, runbook, alerts or kill switch. | [Card](evidence/workflow-incident-readiness.json) |
| [workspace-convention-and-gitignore-hygiene](skills/workspace-convention-and-gitignore-hygiene/SKILL.md) | Close the source of the mess: define where things belong, make the ignore rules match reality, and stop untracked chatter reaching the index. Use when a project folder is messy, or git shows files that should be ignored. | [Card](evidence/workspace-convention-and-gitignore-hygiene.json) |
| [workstream-orchestration](skills/workstream-orchestration/SKILL.md) | Plan and steer multiple agent workstreams with WIP limits and review gates. | [Card](evidence/workstream-orchestration.json) |
| [writing-plans](skills/writing-plans/SKILL.md) | Write implementation plans: bite-sized tasks, paths, code. | [Card](evidence/writing-plans.json) |
| [writing-spec](skills/writing-spec/SKILL.md) | Write or revise a technical specification with testable behaviour, contracts and acceptance evidence. Use when a feature needs a spec before building, or review comments on a spec must be resolved. | [Card](evidence/writing-spec.json) |
| [zdr-retention-verification](skills/zdr-retention-verification/SKILL.md) | Verify zero-data-retention and training-use claims against the actual terms, and hunt the carve-outs that quietly defeat them. Use when asked if a provider stores prompts or trains on your data. | [Card](evidence/zdr-retention-verification.json) |

## New role collection (0.3.0)

- [systems-architect](personas/systems-architect/PERSONA.md) · [bundle](bundles/systems-architect/bundle.json)
- [tool-evaluator](personas/tool-evaluator/PERSONA.md) · [bundle](bundles/tool-evaluator/bundle.json)
- [ml-eval-engineer](personas/ml-eval-engineer/PERSONA.md) · [bundle](bundles/ml-eval-engineer/bundle.json)
- [api-contract-designer](personas/api-contract-designer/PERSONA.md) · [bundle](bundles/api-contract-designer/bundle.json)
- [automation-engineer](personas/automation-engineer/PERSONA.md) · [bundle](bundles/automation-engineer/bundle.json)
- [red-team-security](personas/red-team-security/PERSONA.md) · [bundle](bundles/red-team-security/bundle.json)
- [blue-team-security](personas/blue-team-security/PERSONA.md) · [bundle](bundles/blue-team-security/bundle.json)
- [deal-hunter](personas/deal-hunter/PERSONA.md) · [bundle](bundles/deal-hunter/bundle.json)
- [devops-sre](personas/devops-sre/PERSONA.md) · [bundle](bundles/devops-sre/bundle.json)
- [prompt-agent-engineer](personas/prompt-agent-engineer/PERSONA.md) · [bundle](bundles/prompt-agent-engineer/bundle.json)
- [technical-writer](personas/technical-writer/PERSONA.md) · [bundle](bundles/technical-writer/bundle.json)
- [ux-research](personas/ux-research/PERSONA.md) · [bundle](bundles/ux-research/bundle.json)
- [personal-finance](personas/personal-finance/PERSONA.md) · [bundle](bundles/personal-finance/bundle.json)
- [learning-tutor](personas/learning-tutor/PERSONA.md) · [bundle](bundles/learning-tutor/bundle.json)
- [frontend-ux-engineer](personas/frontend-ux-engineer/PERSONA.md) · [bundle](bundles/frontend-ux-engineer/bundle.json)
- [accessibility-engineer](personas/accessibility-engineer/PERSONA.md) · [bundle](bundles/accessibility-engineer/bundle.json)
- [design-system-engineer](personas/design-system-engineer/PERSONA.md) · [bundle](bundles/design-system-engineer/bundle.json)
- [performance-engineer](personas/performance-engineer/PERSONA.md) · [bundle](bundles/performance-engineer/bundle.json)
- [data-engineer](personas/data-engineer/PERSONA.md) · [bundle](bundles/data-engineer/bundle.json)

## New focused skills (0.3.0)

- [architecture-characteristics-driven-design](skills/architecture-characteristics-driven-design/SKILL.md) · [evidence](evidence/architecture-characteristics-driven-design.json)
- [c4-architecture-modelling](skills/c4-architecture-modelling/SKILL.md) · [evidence](evidence/c4-architecture-modelling.json)
- [decomposition-tradeoff-analysis](skills/decomposition-tradeoff-analysis/SKILL.md) · [evidence](evidence/decomposition-tradeoff-analysis.json)
- [architecture-decision-records](skills/architecture-decision-records/SKILL.md) · [evidence](evidence/architecture-decision-records.json)
- [evolutionary-architecture-fitness-functions](skills/evolutionary-architecture-fitness-functions/SKILL.md) · [evidence](evidence/evolutionary-architecture-fitness-functions.json)
- [ringed-technology-recommendation](skills/ringed-technology-recommendation/SKILL.md) · [evidence](evidence/ringed-technology-recommendation.json)
- [security-posture-triage](skills/security-posture-triage/SKILL.md) · [evidence](evidence/security-posture-triage.json)
- [timeboxed-adoption-trial](skills/timeboxed-adoption-trial/SKILL.md) · [evidence](evidence/timeboxed-adoption-trial.json)
- [total-cost-of-ownership-analysis](skills/total-cost-of-ownership-analysis/SKILL.md) · [evidence](evidence/total-cost-of-ownership-analysis.json)
- [vendor-lockin-exit-assessment](skills/vendor-lockin-exit-assessment/SKILL.md) · [evidence](evidence/vendor-lockin-exit-assessment.json)
- [stack-compatibility-check](skills/stack-compatibility-check/SKILL.md) · [evidence](evidence/stack-compatibility-check.json)
- [holistic-eval-design](skills/holistic-eval-design/SKILL.md) · [evidence](evidence/holistic-eval-design.json)
- [contamination-and-staleness-audit](skills/contamination-and-staleness-audit/SKILL.md) · [evidence](evidence/contamination-and-staleness-audit.json)
- [honest-eval-reporting](skills/honest-eval-reporting/SKILL.md) · [evidence](evidence/honest-eval-reporting.json)
- [eval-harness-implementation](skills/eval-harness-implementation/SKILL.md) · [evidence](evidence/eval-harness-implementation.json)
- [llm-as-judge-design](skills/llm-as-judge-design/SKILL.md) · [evidence](evidence/llm-as-judge-design.json)
- [safety-redteam-eval](skills/safety-redteam-eval/SKILL.md) · [evidence](evidence/safety-redteam-eval.json)
- [resource-oriented-contract-design](skills/resource-oriented-contract-design/SKILL.md) · [evidence](evidence/resource-oriented-contract-design.json)
- [api-compatibility-analysis](skills/api-compatibility-analysis/SKILL.md) · [evidence](evidence/api-compatibility-analysis.json)
- [contract-error-and-pragmatics-design](skills/contract-error-and-pragmatics-design/SKILL.md) · [evidence](evidence/contract-error-and-pragmatics-design.json)
- [api-security-design](skills/api-security-design/SKILL.md) · [evidence](evidence/api-security-design.json)
- [event-driven-contract-design](skills/event-driven-contract-design/SKILL.md) · [evidence](evidence/event-driven-contract-design.json)
- [openapi-spec-authoring](skills/openapi-spec-authoring/SKILL.md) · [evidence](evidence/openapi-spec-authoring.json)
- [toil-elimination-sequence](skills/toil-elimination-sequence/SKILL.md) · [evidence](evidence/toil-elimination-sequence.json)
- [safe-automation-delivery](skills/safe-automation-delivery/SKILL.md) · [evidence](evidence/safe-automation-delivery.json)
- [workflow-incident-readiness](skills/workflow-incident-readiness/SKILL.md) · [evidence](evidence/workflow-incident-readiness.json)
- [orchestration-scheduling-design](skills/orchestration-scheduling-design/SKILL.md) · [evidence](evidence/orchestration-scheduling-design.json)
- [automation-secrets-handling](skills/automation-secrets-handling/SKILL.md) · [evidence](evidence/automation-secrets-handling.json)
- [automation-cost-budgeting](skills/automation-cost-budgeting/SKILL.md) · [evidence](evidence/automation-cost-budgeting.json)
- [attack-path-modelling](skills/attack-path-modelling/SKILL.md) · [evidence](evidence/attack-path-modelling.json)
- [finding-verification-and-chaining](skills/finding-verification-and-chaining/SKILL.md) · [evidence](evidence/finding-verification-and-chaining.json)
- [offensive-scope-discipline](skills/offensive-scope-discipline/SKILL.md) · [evidence](evidence/offensive-scope-discipline.json)
- [recon-enumeration-methodology](skills/recon-enumeration-methodology/SKILL.md) · [evidence](evidence/recon-enumeration-methodology.json)
- [web-app-exploitation-technique](skills/web-app-exploitation-technique/SKILL.md) · [evidence](evidence/web-app-exploitation-technique.json)
- [engagement-reporting-remediation](skills/engagement-reporting-remediation/SKILL.md) · [evidence](evidence/engagement-reporting-remediation.json)
- [attck-control-mapping](skills/attck-control-mapping/SKILL.md) · [evidence](evidence/attck-control-mapping.json)
- [incident-response-lifecycle](skills/incident-response-lifecycle/SKILL.md) · [evidence](evidence/incident-response-lifecycle.json)
- [control-hygiene-basics](skills/control-hygiene-basics/SKILL.md) · [evidence](evidence/control-hygiene-basics.json)
- [detection-engineering](skills/detection-engineering/SKILL.md) · [evidence](evidence/detection-engineering.json)
- [vulnerability-management-prioritisation](skills/vulnerability-management-prioritisation/SKILL.md) · [evidence](evidence/vulnerability-management-prioritisation.json)
- [threat-intel-forensics](skills/threat-intel-forensics/SKILL.md) · [evidence](evidence/threat-intel-forensics.json)
- [landed-cost-sourcing](skills/landed-cost-sourcing/SKILL.md) · [evidence](evidence/landed-cost-sourcing.json)
- [seller-verification-protocol](skills/seller-verification-protocol/SKILL.md) · [evidence](evidence/seller-verification-protocol.json)
- [negotiation-batna-discipline](skills/negotiation-batna-discipline/SKILL.md) · [evidence](evidence/negotiation-batna-discipline.json)
- [source-discovery-search](skills/source-discovery-search/SKILL.md) · [evidence](evidence/source-discovery-search.json)
- [market-price-benchmarking](skills/market-price-benchmarking/SKILL.md) · [evidence](evidence/market-price-benchmarking.json)
- [requirement-spec-matching](skills/requirement-spec-matching/SKILL.md) · [evidence](evidence/requirement-spec-matching.json)
- [post-purchase-tco](skills/post-purchase-tco/SKILL.md) · [evidence](evidence/post-purchase-tco.json)
- [slo-and-error-budget-operations](skills/slo-and-error-budget-operations/SKILL.md) · [evidence](evidence/slo-and-error-budget-operations.json)
- [progressive-delivery-and-rollback](skills/progressive-delivery-and-rollback/SKILL.md) · [evidence](evidence/progressive-delivery-and-rollback.json)
- [production-health-ownership](skills/production-health-ownership/SKILL.md) · [evidence](evidence/production-health-ownership.json)
- [infrastructure-as-code](skills/infrastructure-as-code/SKILL.md) · [evidence](evidence/infrastructure-as-code.json)
- [cicd-pipeline-design](skills/cicd-pipeline-design/SKILL.md) · [evidence](evidence/cicd-pipeline-design.json)
- [observability-instrumentation](skills/observability-instrumentation/SKILL.md) · [evidence](evidence/observability-instrumentation.json)
- [prompt-interface-design](skills/prompt-interface-design/SKILL.md) · [evidence](evidence/prompt-interface-design.json)
- [agent-loop-guardrails](skills/agent-loop-guardrails/SKILL.md) · [evidence](evidence/agent-loop-guardrails.json)
- [prompt-eval-regression](skills/prompt-eval-regression/SKILL.md) · [evidence](evidence/prompt-eval-regression.json)
- [rag-retrieval-design](skills/rag-retrieval-design/SKILL.md) · [evidence](evidence/rag-retrieval-design.json)
- [tool-function-calling-design](skills/tool-function-calling-design/SKILL.md) · [evidence](evidence/tool-function-calling-design.json)
- [prompt-injection-defence](skills/prompt-injection-defence/SKILL.md) · [evidence](evidence/prompt-injection-defence.json)
- [token-cost-latency-optimisation](skills/token-cost-latency-optimisation/SKILL.md) · [evidence](evidence/token-cost-latency-optimisation.json)
- [diataxis-doc-typing](skills/diataxis-doc-typing/SKILL.md) · [evidence](evidence/diataxis-doc-typing.json)
- [precision-editing](skills/precision-editing/SKILL.md) · [evidence](evidence/precision-editing.json)
- [docs-lifecycle-ownership](skills/docs-lifecycle-ownership/SKILL.md) · [evidence](evidence/docs-lifecycle-ownership.json)
- [docset-information-architecture](skills/docset-information-architecture/SKILL.md) · [evidence](evidence/docset-information-architecture.json)
- [reference-doc-generation](skills/reference-doc-generation/SKILL.md) · [evidence](evidence/reference-doc-generation.json)
- [technical-diagramming](skills/technical-diagramming/SKILL.md) · [evidence](evidence/technical-diagramming.json)
- [momtest-interviewing](skills/momtest-interviewing/SKILL.md) · [evidence](evidence/momtest-interviewing.json)
- [proportionate-research-design](skills/proportionate-research-design/SKILL.md) · [evidence](evidence/proportionate-research-design.json)
- [insight-to-action-synthesis](skills/insight-to-action-synthesis/SKILL.md) · [evidence](evidence/insight-to-action-synthesis.json)
- [usability-testing-design](skills/usability-testing-design/SKILL.md) · [evidence](evidence/usability-testing-design.json)
- [survey-quant-research](skills/survey-quant-research/SKILL.md) · [evidence](evidence/survey-quant-research.json)
- [journey-map-persona-artefacts](skills/journey-map-persona-artefacts/SKILL.md) · [evidence](evidence/journey-map-persona-artefacts.json)
- [behaviour-first-budgeting](skills/behaviour-first-budgeting/SKILL.md) · [evidence](evidence/behaviour-first-budgeting.json)
- [simple-long-horizon-investing](skills/simple-long-horizon-investing/SKILL.md) · [evidence](evidence/simple-long-horizon-investing.json)
- [risk-protection-review](skills/risk-protection-review/SKILL.md) · [evidence](evidence/risk-protection-review.json)
- [tax-wrapper-optimisation](skills/tax-wrapper-optimisation/SKILL.md) · [evidence](evidence/tax-wrapper-optimisation.json)
- [goal-retirement-projection](skills/goal-retirement-projection/SKILL.md) · [evidence](evidence/goal-retirement-projection.json)
- [debt-payoff-strategy](skills/debt-payoff-strategy/SKILL.md) · [evidence](evidence/debt-payoff-strategy.json)
- [retrieval-and-spacing-design](skills/retrieval-and-spacing-design/SKILL.md) · [evidence](evidence/retrieval-and-spacing-design.json)
- [direct-practice-projects](skills/direct-practice-projects/SKILL.md) · [evidence](evidence/direct-practice-projects.json)
- [feedback-loop-calibration](skills/feedback-loop-calibration/SKILL.md) · [evidence](evidence/feedback-loop-calibration.json)
- [curriculum-sequencing](skills/curriculum-sequencing/SKILL.md) · [evidence](evidence/curriculum-sequencing.json)
- [diagnostic-assessment-design](skills/diagnostic-assessment-design/SKILL.md) · [evidence](evidence/diagnostic-assessment-design.json)
- [motivation-habit-design](skills/motivation-habit-design/SKILL.md) · [evidence](evidence/motivation-habit-design.json)
- [visual-hierarchy-craft](skills/visual-hierarchy-craft/SKILL.md) · [evidence](evidence/visual-hierarchy-craft.json)
- [ux-flow-and-heuristics](skills/ux-flow-and-heuristics/SKILL.md) · [evidence](evidence/ux-flow-and-heuristics.json)
- [ui-component-composition](skills/ui-component-composition/SKILL.md) · [evidence](evidence/ui-component-composition.json)
- [purposeful-motion](skills/purposeful-motion/SKILL.md) · [evidence](evidence/purposeful-motion.json)
- [design-teardown-review](skills/design-teardown-review/SKILL.md) · [evidence](evidence/design-teardown-review.json)
- [frontend-architecture](skills/frontend-architecture/SKILL.md) · [evidence](evidence/frontend-architecture.json)
- [responsive-layout-systems](skills/responsive-layout-systems/SKILL.md) · [evidence](evidence/responsive-layout-systems.json)
- [frontend-testing](skills/frontend-testing/SKILL.md) · [evidence](evidence/frontend-testing.json)
- [wcag-conformance-audit](skills/wcag-conformance-audit/SKILL.md) · [evidence](evidence/wcag-conformance-audit.json)
- [keyboard-and-sr-testing](skills/keyboard-and-sr-testing/SKILL.md) · [evidence](evidence/keyboard-and-sr-testing.json)
- [inclusive-content-and-forms](skills/inclusive-content-and-forms/SKILL.md) · [evidence](evidence/inclusive-content-and-forms.json)
- [aria-semantic-authoring](skills/aria-semantic-authoring/SKILL.md) · [evidence](evidence/aria-semantic-authoring.json)
- [automated-a11y-ci](skills/automated-a11y-ci/SKILL.md) · [evidence](evidence/automated-a11y-ci.json)
- [accessible-dynamic-components](skills/accessible-dynamic-components/SKILL.md) · [evidence](evidence/accessible-dynamic-components.json)
- [design-token-architecture](skills/design-token-architecture/SKILL.md) · [evidence](evidence/design-token-architecture.json)
- [component-library-contracts](skills/component-library-contracts/SKILL.md) · [evidence](evidence/component-library-contracts.json)
- [system-governance-and-adoption](skills/system-governance-and-adoption/SKILL.md) · [evidence](evidence/system-governance-and-adoption.json)
- [theming-multibrand](skills/theming-multibrand/SKILL.md) · [evidence](evidence/theming-multibrand.json)
- [design-system-documentation](skills/design-system-documentation/SKILL.md) · [evidence](evidence/design-system-documentation.json)
- [design-system-versioning-migration](skills/design-system-versioning-migration/SKILL.md) · [evidence](evidence/design-system-versioning-migration.json)
- [core-web-vitals-optimisation](skills/core-web-vitals-optimisation/SKILL.md) · [evidence](evidence/core-web-vitals-optimisation.json)
- [asset-and-bundle-budgets](skills/asset-and-bundle-budgets/SKILL.md) · [evidence](evidence/asset-and-bundle-budgets.json)
- [perf-regression-monitoring](skills/perf-regression-monitoring/SKILL.md) · [evidence](evidence/perf-regression-monitoring.json)
- [runtime-rendering-performance](skills/runtime-rendering-performance/SKILL.md) · [evidence](evidence/runtime-rendering-performance.json)
- [profiling-methodology](skills/profiling-methodology/SKILL.md) · [evidence](evidence/profiling-methodology.json)
- [backend-api-latency](skills/backend-api-latency/SKILL.md) · [evidence](evidence/backend-api-latency.json)
- [schema-design-and-evolution](skills/schema-design-and-evolution/SKILL.md) · [evidence](evidence/schema-design-and-evolution.json)
- [query-and-index-optimisation](skills/query-and-index-optimisation/SKILL.md) · [evidence](evidence/query-and-index-optimisation.json)
- [pipeline-quality-observability](skills/pipeline-quality-observability/SKILL.md) · [evidence](evidence/pipeline-quality-observability.json)
- [lakehouse-architecture-selection](skills/lakehouse-architecture-selection/SKILL.md) · [evidence](evidence/lakehouse-architecture-selection.json)
- [analytics-dimensional-modelling](skills/analytics-dimensional-modelling/SKILL.md) · [evidence](evidence/analytics-dimensional-modelling.json)
- [streaming-vs-batch-design](skills/streaming-vs-batch-design/SKILL.md) · [evidence](evidence/streaming-vs-batch-design.json)
- [data-governance-privacy](skills/data-governance-privacy/SKILL.md) · [evidence](evidence/data-governance-privacy.json)

## New in 0.5.0

- [reverse-engineering-specialist](personas/reverse-engineering-specialist/PERSONA.md) · [bundle](bundles/reverse-engineering-specialist/bundle.json)
- [frontend-ux-engineer](personas/frontend-ux-engineer/PERSONA.md) · [bundle](bundles/frontend-ux-engineer/bundle.json) (expanded from 8 to 12 skills)
- [analysis-capability-ladder](skills/analysis-capability-ladder/SKILL.md) · [evidence](evidence/analysis-capability-ladder.json)
- [angr-symbolic-adapter](skills/angr-symbolic-adapter/SKILL.md) · [evidence](evidence/angr-symbolic-adapter.json)
- [artefact-triage-preservation](skills/artefact-triage-preservation/SKILL.md) · [evidence](evidence/artefact-triage-preservation.json)
- [binary-structure-assembly](skills/binary-structure-assembly/SKILL.md) · [evidence](evidence/binary-structure-assembly.json)
- [capa-floss-adapter](skills/capa-floss-adapter/SKILL.md) · [evidence](evidence/capa-floss-adapter.json)
- [controlled-runtime-investigation](skills/controlled-runtime-investigation/SKILL.md) · [evidence](evidence/controlled-runtime-investigation.json)
- [design-art-direction](skills/design-art-direction/SKILL.md) · [evidence](evidence/design-art-direction.json)
- [design-mixer-prototyping](skills/design-mixer-prototyping/SKILL.md) · [evidence](evidence/design-mixer-prototyping.json)
- [differential-verification-reporting](skills/differential-verification-reporting/SKILL.md) · [evidence](evidence/differential-verification-reporting.json)
- [expressive-craft-floor](skills/expressive-craft-floor/SKILL.md) · [evidence](evidence/expressive-craft-floor.json)
- [feature-protocol-reconstruction](skills/feature-protocol-reconstruction/SKILL.md) · [evidence](evidence/feature-protocol-reconstruction.json)
- [frida-tracing-adapter](skills/frida-tracing-adapter/SKILL.md) · [evidence](evidence/frida-tracing-adapter.json)
- [generative-asset-production](skills/generative-asset-production/SKILL.md) · [evidence](evidence/generative-asset-production.json)
- [ghidra-workflow-adapter](skills/ghidra-workflow-adapter/SKILL.md) · [evidence](evidence/ghidra-workflow-adapter.json)
- [reactive-render-verification](skills/reactive-render-verification/SKILL.md) · [evidence](evidence/reactive-render-verification.json)
- [security-binary-investigation](skills/security-binary-investigation/SKILL.md) · [evidence](evidence/security-binary-investigation.json)

## New in 0.8.0 (draft)

- [system-designer](personas/system-designer/PERSONA.md) · [bundle](bundles/system-designer/bundle.json) (18 skills: 17 new, 1 shared)
- [ai-systems-agent-and-tool-safety](skills/ai-systems-agent-and-tool-safety/SKILL.md) · [evidence](evidence/ai-systems-agent-and-tool-safety.json)
- [ai-systems-architecture-patterns](skills/ai-systems-architecture-patterns/SKILL.md) · [evidence](evidence/ai-systems-architecture-patterns.json)
- [ai-systems-evaluation-and-operations](skills/ai-systems-evaluation-and-operations/SKILL.md) · [evidence](evidence/ai-systems-evaluation-and-operations.json)
- [ai-systems-model-serving-and-capacity](skills/ai-systems-model-serving-and-capacity/SKILL.md) · [evidence](evidence/ai-systems-model-serving-and-capacity.json)
- [ai-systems-rag-architecture](skills/ai-systems-rag-architecture/SKILL.md) · [evidence](evidence/ai-systems-rag-architecture.json)
- [async-messaging-and-workflow-design](skills/async-messaging-and-workflow-design/SKILL.md) · [evidence](evidence/async-messaging-and-workflow-design.json)
- [caching-and-cdn-design](skills/caching-and-cdn-design/SKILL.md) · [evidence](evidence/caching-and-cdn-design.json)
- [capacity-and-load-estimation](skills/capacity-and-load-estimation/SKILL.md) · [evidence](evidence/capacity-and-load-estimation.json)
- [cost-modelling-for-system-design](skills/cost-modelling-for-system-design/SKILL.md) · [evidence](evidence/cost-modelling-for-system-design.json)
- [data-store-selection-and-partitioning](skills/data-store-selection-and-partitioning/SKILL.md) · [evidence](evidence/data-store-selection-and-partitioning.json)
- [failure-mode-and-resilience-design](skills/failure-mode-and-resilience-design/SKILL.md) · [evidence](evidence/failure-mode-and-resilience-design.json)
- [operability-and-rollout-design](skills/operability-and-rollout-design/SKILL.md) · [evidence](evidence/operability-and-rollout-design.json)
- [overload-and-traffic-management](skills/overload-and-traffic-management/SKILL.md) · [evidence](evidence/overload-and-traffic-management.json)
- [replication-and-consistency-design](skills/replication-and-consistency-design/SKILL.md) · [evidence](evidence/replication-and-consistency-design.json)
- [system-design-document-and-review](skills/system-design-document-and-review/SKILL.md) · [evidence](evidence/system-design-document-and-review.json)
- [system-design-requirements-and-slos](skills/system-design-requirements-and-slos/SKILL.md) · [evidence](evidence/system-design-requirements-and-slos.json)
- [system-security-design](skills/system-security-design/SKILL.md) · [evidence](evidence/system-security-design.json)

## New in 0.7.0 (draft)

- [business-process-analyst](personas/business-process-analyst/PERSONA.md) · [bundle](bundles/business-process-analyst/bundle.json) (9 skills)
- [bpmn-modelling-method](skills/bpmn-modelling-method/SKILL.md) · [evidence](evidence/bpmn-modelling-method.json)
- [bpmn-xml-authoring-and-validation](skills/bpmn-xml-authoring-and-validation/SKILL.md) · [evidence](evidence/bpmn-xml-authoring-and-validation.json)
- [lucidchart-diagram-delivery](skills/lucidchart-diagram-delivery/SKILL.md) · [evidence](evidence/lucidchart-diagram-delivery.json)
- [process-architecture-levels](skills/process-architecture-levels/SKILL.md) · [evidence](evidence/process-architecture-levels.json)
- [process-improvement-opportunity-analysis](skills/process-improvement-opportunity-analysis/SKILL.md) · [evidence](evidence/process-improvement-opportunity-analysis.json)
- [process-map-validation-and-signoff](skills/process-map-validation-and-signoff/SKILL.md) · [evidence](evidence/process-map-validation-and-signoff.json)
- [process-map-visual-standard](skills/process-map-visual-standard/SKILL.md) · [evidence](evidence/process-map-visual-standard.json)
- [process-notation-selection](skills/process-notation-selection/SKILL.md) · [evidence](evidence/process-notation-selection.json)
- [process-source-elicitation](skills/process-source-elicitation/SKILL.md) · [evidence](evidence/process-source-elicitation.json)

## New in 0.6.0

- [clean-room-reimplementation-engineer](personas/clean-room-reimplementation-engineer/PERSONA.md) · [bundle](bundles/clean-room-reimplementation-engineer/bundle.json)
- [game-modder](personas/game-modder/PERSONA.md) · [bundle](bundles/game-modder/bundle.json) (15 skills: 10 mod-building, 5 guardrails)
- [reverse-engineering-specialist](personas/reverse-engineering-specialist/PERSONA.md) · [bundle](bundles/reverse-engineering-specialist/bundle.json) (expanded from 11 to 15 skills)
- [agent-bridge-adapter](skills/agent-bridge-adapter/SKILL.md) · [evidence](evidence/agent-bridge-adapter.json)
- [behaviour-specification-from-observation](skills/behaviour-specification-from-observation/SKILL.md) · [evidence](evidence/behaviour-specification-from-observation.json)
- [bethesda-and-script-extender-mods](skills/bethesda-and-script-extender-mods/SKILL.md) · [evidence](evidence/bethesda-and-script-extender-mods.json)
- [clean-room-boundary-and-provenance](skills/clean-room-boundary-and-provenance/SKILL.md) · [evidence](evidence/clean-room-boundary-and-provenance.json)
- [clean-room-implementation-workflow](skills/clean-room-implementation-workflow/SKILL.md) · [evidence](evidence/clean-room-implementation-workflow.json)
- [compatibility-release-and-handoff](skills/compatibility-release-and-handoff/SKILL.md) · [evidence](evidence/compatibility-release-and-handoff.json)
- [content-and-asset-pipeline](skills/content-and-asset-pipeline/SKILL.md) · [evidence](evidence/content-and-asset-pipeline.json)
- [format-grammar-reconstruction](skills/format-grammar-reconstruction/SKILL.md) · [evidence](evidence/format-grammar-reconstruction.json)
- [game-runtime-instrumentation](skills/game-runtime-instrumentation/SKILL.md) · [evidence](evidence/game-runtime-instrumentation.json)
- [game-target-and-toolchain-routing](skills/game-target-and-toolchain-routing/SKILL.md) · [evidence](evidence/game-target-and-toolchain-routing.json)
- [java-and-dotnet-loader-mods](skills/java-and-dotnet-loader-mods/SKILL.md) · [evidence](evidence/java-and-dotnet-loader-mods.json)
- [mashup-and-cross-game-bridges](skills/mashup-and-cross-game-bridges/SKILL.md) · [evidence](evidence/mashup-and-cross-game-bridges.json)
- [mod-idea-to-route](skills/mod-idea-to-route/SKILL.md) · [evidence](evidence/mod-idea-to-route.json)
- [mod-oracles-and-in-game-verification](skills/mod-oracles-and-in-game-verification/SKILL.md) · [evidence](evidence/mod-oracles-and-in-game-verification.json)
- [mod-package-and-load-order-engineering](skills/mod-package-and-load-order-engineering/SKILL.md) · [evidence](evidence/mod-package-and-load-order-engineering.json)
- [mod-publishing-and-supply-chain](skills/mod-publishing-and-supply-chain/SKILL.md) · [evidence](evidence/mod-publishing-and-supply-chain.json)
- [mod-test-and-rollback](skills/mod-test-and-rollback/SKILL.md) · [evidence](evidence/mod-test-and-rollback.json)
- [native-hooks-and-proxy-dlls](skills/native-hooks-and-proxy-dlls/SKILL.md) · [evidence](evidence/native-hooks-and-proxy-dlls.json)
- [parity-and-differential-verification](skills/parity-and-differential-verification/SKILL.md) · [evidence](evidence/parity-and-differential-verification.json)
- [save-data-and-compatibility](skills/save-data-and-compatibility/SKILL.md) · [evidence](evidence/save-data-and-compatibility.json)
- [target-routing-and-runtime-metadata](skills/target-routing-and-runtime-metadata/SKILL.md) · [evidence](evidence/target-routing-and-runtime-metadata.json)
- [traffic-and-api-surface-mapping](skills/traffic-and-api-surface-mapping/SKILL.md) · [evidence](evidence/traffic-and-api-surface-mapping.json)
- [unity-mod-building](skills/unity-mod-building/SKILL.md) · [evidence](evidence/unity-mod-building.json)
- [unreal-mod-building](skills/unreal-mod-building/SKILL.md) · [evidence](evidence/unreal-mod-building.json)

## New role collection (0.4.0)

Five agent and OSS ecosystem operations personas, each consolidated to at most 12 skills.

- [open-source-maintainer](personas/open-source-maintainer/PERSONA.md), 11 skills
- [ai-guardrails-engineer](personas/ai-guardrails-engineer/PERSONA.md), 11 skills
- [provider-hunter](personas/provider-hunter/PERSONA.md), 12 skills
- [filesystem-hygiene-steward](personas/filesystem-hygiene-steward/PERSONA.md), 11 skills
- [text-classifier-specialist](personas/text-classifier-specialist/PERSONA.md), 12 skills

## New focused skills (0.4.0)

- [agent-artifact-attribution-and-scratch-routing](skills/agent-artifact-attribution-and-scratch-routing/SKILL.md)
- [build-ci-and-package-artifact-sprawl-control](skills/build-ci-and-package-artifact-sprawl-control/SKILL.md)
- [classifier-candidate-benchmark](skills/classifier-candidate-benchmark/SKILL.md)
- [cleanup-cadence-and-new-debris-monitoring](skills/cleanup-cadence-and-new-debris-monitoring/SKILL.md)
- [code-of-conduct-enforcement](skills/code-of-conduct-enforcement/SKILL.md)
- [confidence-and-calibration-mechanics](skills/confidence-and-calibration-mechanics/SKILL.md)
- [constraint-compliance-audit](skills/constraint-compliance-audit/SKILL.md)
- [contribution-policy-authoring](skills/contribution-policy-authoring/SKILL.md)
- [contributor-vetting-and-spam-gate](skills/contributor-vetting-and-spam-gate/SKILL.md)
- [decision-exam-and-gate-design](skills/decision-exam-and-gate-design/SKILL.md)
- [decision-head-training-and-label-supply](skills/decision-head-training-and-label-supply/SKILL.md)
- [decision-model-monitoring-cost-and-drift](skills/decision-model-monitoring-cost-and-drift/SKILL.md)
- [defence-surface-coverage-and-rail-placement](skills/defence-surface-coverage-and-rail-placement/SKILL.md)
- [discount-entitlement-arbitration](skills/discount-entitlement-arbitration/SKILL.md)
- [duplicate-and-hardlink-dedup-safety](skills/duplicate-and-hardlink-dedup-safety/SKILL.md)
- [ecosystem-recon-and-pattern-mining](skills/ecosystem-recon-and-pattern-mining/SKILL.md)
- [exam-validity-and-robustness-proof](skills/exam-validity-and-robustness-proof/SKILL.md)
- [fail-open-gate-and-band-policy](skills/fail-open-gate-and-band-policy/SKILL.md)
- [filesystem-inventory-and-provenance](skills/filesystem-inventory-and-provenance/SKILL.md)
- [guard-model-selection-and-calibration](skills/guard-model-selection-and-calibration/SKILL.md)
- [guardrail-benchmark-harness](skills/guardrail-benchmark-harness/SKILL.md)
- [guardrail-change-control-and-drift-monitoring](skills/guardrail-change-control-and-drift-monitoring/SKILL.md)
- [guardrail-need-triage-and-claim-classification](skills/guardrail-need-triage-and-claim-classification/SKILL.md)
- [inbound-issue-triage-and-severity](skills/inbound-issue-triage-and-severity/SKILL.md)
- [inbound-pr-review](skills/inbound-pr-review/SKILL.md)
- [least-privilege-capability-design](skills/least-privilege-capability-design/SKILL.md)
- [llm-call-displacement-audit](skills/llm-call-displacement-audit/SKILL.md)
- [maintainer-communication-crafting](skills/maintainer-communication-crafting/SKILL.md)
- [model-attestation-probing](skills/model-attestation-probing/SKILL.md)
- [new-provider-onboarding](skills/new-provider-onboarding/SKILL.md)
- [out-of-scope-and-wontfix-kb](skills/out-of-scope-and-wontfix-kb/SKILL.md)
- [policy-to-control-decomposition](skills/policy-to-control-decomposition/SKILL.md)
- [pr-disposition-and-salvage](skills/pr-disposition-and-salvage/SKILL.md)
- [pre-deletion-backup-and-retention-proof](skills/pre-deletion-backup-and-retention-proof/SKILL.md)
- [price-claim-sanity-check](skills/price-claim-sanity-check/SKILL.md)
- [project-health-and-maintainer-load-review](skills/project-health-and-maintainer-load-review/SKILL.md)
- [provider-brief-authoring](skills/provider-brief-authoring/SKILL.md)
- [provider-discovery-and-model-sourcing](skills/provider-discovery-and-model-sourcing/SKILL.md)
- [provider-identity-and-payment-integrity](skills/provider-identity-and-payment-integrity/SKILL.md)
- [quarantine-move-and-restore-safety](skills/quarantine-move-and-restore-safety/SKILL.md)
- [rail-adversarial-review](skills/rail-adversarial-review/SKILL.md)
- [rail-failure-mode-and-budget](skills/rail-failure-mode-and-budget/SKILL.md)
- [rail-runtime-wiring](skills/rail-runtime-wiring/SKILL.md)
- [release-notes-and-changelog](skills/release-notes-and-changelog/SKILL.md)
- [reviewer-delegation-and-codeowners](skills/reviewer-delegation-and-codeowners/SKILL.md)
- [safe-deletion-proposal-and-gate](skills/safe-deletion-proposal-and-gate/SKILL.md)
- [self-host-and-serving-stack](skills/self-host-and-serving-stack/SKILL.md)
- [source-legitimacy-grading-and-leeway](skills/source-legitimacy-grading-and-leeway/SKILL.md)
- [storage-pressure-and-reclaim-forensics](skills/storage-pressure-and-reclaim-forensics/SKILL.md)
- [typed-decision-model-anatomy-and-question-design](skills/typed-decision-model-anatomy-and-question-design/SKILL.md)
- [unit-economics-normaliser](skills/unit-economics-normaliser/SKILL.md)
- [unused-orphan-and-load-bearing-confirmation](skills/unused-orphan-and-load-bearing-confirmation/SKILL.md)
- [verdict-and-terms-change-governance](skills/verdict-and-terms-change-governance/SKILL.md)
- [watch-register-and-exit-operations](skills/watch-register-and-exit-operations/SKILL.md)
- [wire-contract-conformance-and-determinism](skills/wire-contract-conformance-and-determinism/SKILL.md)
- [workspace-convention-and-gitignore-hygiene](skills/workspace-convention-and-gitignore-hygiene/SKILL.md)
- [zdr-retention-verification](skills/zdr-retention-verification/SKILL.md)
