---
name: "speculative-decoding-evaluation"
description: "Use to decide whether speculative decoding (draft model, MTP heads, n-gram) pays, for which draft and at which concurrency."
license: "MIT"
---

# Speculative decoding evaluation

Step 6. Drafting helps only when the target has idle compute and the draft is accepted often. It can make serving slower.

## Use when
- Turning speculative decoding on, choosing a draft, or reviewing a speed claim about it.

## DO NOT use when
- The bottleneck is prefill (step 1): drafting does not shorten time to first token.

Follow the persona hard rules: read every input file before answering; compute from the artefact, not from memory; trust measured and logged values over predictions; one change at a time; state every number with its unit and where it came from.

## Procedure
1. **Confirm it ran** (step 5): non-zero drafted tokens and a logged acceptance rate.
2. **Acceptance first.** Low acceptance means wasted drafting; third-party draft heads can be accepted so rarely that the result is slower than no draft. Checkpoint-native heads trained with the model are usually accepted far more.
3. **Measure speed per concurrency level you serve:** same binary, model, prompts and sampler; N repeated runs; rows at concurrency 1 and at your typical and peak concurrency. Split by task type (code, prose, structured edits) because gains differ.
4. **Run `scripts/spec_breakeven.py results.csv`.** A draft pays only where speed-up > 1.0 at the concurrency you serve. Under load the target has no idle capacity, so the same draft often loses.
5. **Decide by load:** enable where it pays (low concurrency, overnight, single-user lanes), disable or adapt where it loses. Record the hardware and sampler: a speed-up claim means nothing without them.

## Tools
`scripts/spec_breakeven.py RESULTS.csv [--baseline NAME]`: speed-up per setting per concurrency, `pays` flag; exit 2 if a concurrency level lacks a baseline row.

## Worked example
A code assistant: baseline 35 tok/s at concurrency 1 and 30 at 4; n-gram drafting 52 at 1 (acceptance 0.61) and 26 at 4. Speed-up 1.49 at 1, 0.87 at 4. Usage: 1-2 users most of the day, 4+ only in a weekly review hour. Enable at low load; disable when concurrency reaches 4.

## Checklist
- [ ] Draft confirmed running (drafted tokens > 0)
- [ ] Acceptance read per draft
- [ ] Speeds measured at each served concurrency with repeated runs
- [ ] spec_breakeven.py output saved
- [ ] Decision stated per draft and per load level, with hardware and sampler

## Output
Which draft to use (if any), when to switch it on and off, and the speed-ups behind it.

## Avoid
- One concurrency-1 number used to justify production at high concurrency.
- Keeping a draft with a speed-up below 1.0.
