---
name: "workload-and-goal-definition"
description: "Use first on any inference optimisation request: pin down the goal, the workload shape and the real bottleneck before changing anything."
license: "MIT"
---

# Workload and goal definition

## Route: which skill next
After this skill, open the one that matches the question:
- Will it fit, how much memory, how long a context, how many users: `architecture-and-memory-budget`, then `placement-and-offload-planning`.
- Which precision or quantisation, or whether quality is good enough: `quantisation-with-quality-contract`.
- Is the server really doing what was configured (logs, startup output): `engine-configuration-and-boot-verification`.
- Does a draft model or speculative decoding pay: `speculative-decoding-evaluation`.
- Is one setup faster or better than another (any comparison of numbers): `benchmark-discipline-and-ab`.
- What to do when memory runs short at runtime: `pressure-and-degradation-policy`.
- Record or rebuild a setup: `lane-record-and-reproducibility`.

Step 1. Most wasted optimisation work speeds up the wrong phase. Decide what "better" means and which phase limits it before touching the engine.

## Use when
- Any request to make serving faster, cheaper, longer-context or fit on less hardware.
- A complaint ("slow", "out of memory", "answers cut off") arrives without numbers.

## DO NOT use when
- The goal, the workload and the baseline numbers are already written down and agreed. Go to the step that owns the change.

Follow the persona hard rules: read every input file before answering; compute from the artefact, not from memory; trust measured and logged values over predictions; one change at a time; state every number with its unit and where it came from.

## Procedure
1. **Open every file you were given** (traffic notes, metrics, logs, proposals) and list them. Do not answer from the question text alone.
2. **Write the goal as a number with a direction**, e.g. "time to first token p50 under 2 s at 30 requests/min", "two 131,072-token conversations on 4 x 24 GiB cards", "decode at least 40 tok/s per stream". If the requester gave none, say so and propose one; do not invent a target and treat it as agreed.
3. **Record the workload shape:** prompt length (average and long tail), answer length, requests per minute, peak concurrency, how much of each prompt is shared (system prompt, retrieved documents, conversation history), and whether outputs must be reproducible.
4. **Classify the bottleneck from the numbers:**
   - long prompts + slow first token + fine streaming → **prefill-bound** (time to first token);
   - short prompts + slow streaming → **decode-bound** (time per output token);
   - out-of-memory, refused context, too few parallel streams → **memory-bound**;
   - good server-side numbers but bad client numbers → **measurement-bound** (step 7).
5. **Match levers to the bottleneck**, and reject levers aimed at the wrong phase:
   - prefill: prefix caching for shared prefixes, chunked prefill, shorter prompts, more prefill compute;
   - decode: speculative decoding at low concurrency (step 6), weight quantisation (step 4), batching;
   - memory: KV precision, context ladder, placement and offload (steps 2-4).
6. **Capture a baseline** with the same method you will use afterwards (step 7). No baseline, no claim.

## Worked example
A support chatbot: average prompt 2,400 tokens, answers 600 tokens, users say "text appears slowly". Metrics: time to first token p50 0.4 s, decode 9 tok/s per stream at 24 concurrent streams. Prefill is fine; decode per stream is the limit. Prefix caching would not help (first token is already fast). Levers to test: batching settings and weight quantisation; speculative decoding only if a low-concurrency window exists, because drafting loses at high concurrency (step 6).

## Checklist
- [ ] Every input file opened and listed
- [ ] Goal written as a number with a direction (or flagged as missing)
- [ ] Workload shape recorded (prompt, answer, rate, concurrency, shared prefix, reproducibility)
- [ ] Bottleneck classified from the numbers
- [ ] Proposed levers match the bottleneck; mismatched proposals rejected with the reason
- [ ] Baseline captured or requested

## Output
A short brief: goal, workload table, bottleneck with the numbers that show it, levers to try in order, and the baseline.

## Avoid
- Proposing speculative decoding for a prefill problem, or prefix caching for a decode problem.
- Accepting "it feels slow" without the metric that shows which phase.
