---
name: "benchmark-discipline-and-ab"
description: "Use to design, run or review a performance or quality comparison so that it changes one thing, repeats, and measures what it claims."
license: "MIT"
---

# Benchmark discipline and A/B

Step 7. Most wrong optimisation decisions come from bad measurements, not bad ideas.

## Use when
- Before claiming any speed-up, regression or quality change; reviewing someone else's claim.

## DO NOT use when
- Checking whether the engine even started correctly: engine-configuration-and-boot-verification first.

Follow the persona hard rules: read every input file before answering; compute from the artefact, not from memory; trust measured and logged values over predictions; one change at a time; state every number with its unit and where it came from.

## Procedure
1. **One change.** Same build, model file, prompts, sampler (temperature 0 for speed tests), hardware, concurrency; only the variable under test differs. Record each run as JSON and run `scripts/ab_check.py a.json b.json --variable <field>`. Any other difference is a confound: re-run, do not explain it away.
2. **Repeat.** Several runs per side; report mean and spread. A single run cannot show run-to-run variation.
3. **Warm vs cold.** Memory-mapped tables and caches make the first requests after a restart slower. Bench warm and label any cold numbers.
4. **Measure the client too.** A single-process async load generator queues requests itself at high concurrency and inflates time to first token and time per token. Compare with the server's own metrics; use multi-process load generation before concluding the server collapses.
5. **Reasoning models:** hidden reasoning counts against `max_tokens`. Empty answers with finish reason `length` mean the budget ran out, not a broken model: raise the budget or disable thinking for the benchmark.
6. **Nondeterminism.** Batch size, GPU count and GPU type change floating-point order, so greedy bf16 outputs differ between setups; reasoning models can swing several points of accuracy. Compare like-for-like configurations and repeat before calling a regression.
7. **Report** the setup, the raw numbers, the spread and what was not controlled.

## Tools
`scripts/ab_check.py A.json B.json --variable FIELD`: lists every other changed field and any single-run side; exit 1 if confounded.

## Worked example
Claim: "new attention kernel: +12% prefill". Run A: build 2.1.0, kernel old, 5 runs, 4,010 ± 40 tok/s. Run B: build 2.1.0, kernel new, 5 runs, 4,480 ± 35 tok/s, same prompts, temperature 0, same GPU. ab_check.py: valid. +11.7%, outside the spread. Claim supported for this hardware and prompt set.

## Checklist
- [ ] ab_check.py passes (one change, repeated runs)
- [ ] Warm runs, cold runs labelled
- [ ] Client-side numbers cross-checked with server metrics
- [ ] Token budget large enough for reasoning models
- [ ] Like-for-like configuration for quality comparisons
- [ ] Setup, raw numbers and spread reported

## Output
Supported / not supported, with the confounds or the controlled comparison and its spread.

## Avoid
- Accepting a claim that changed build, flags, sampler or prompts together.
- Rolling back a deployment over a difference explained by GPU count or batch size.
