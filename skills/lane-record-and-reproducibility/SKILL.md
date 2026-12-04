---
name: "lane-record-and-reproducibility"
description: "Use to record a serving setup (a lane) so someone else can rebuild it exactly, and to validate it before calling it validated."
license: "MIT"
---

# Lane record and reproducibility

Step 9. A result nobody can reproduce is an anecdote. The run folder is the source of truth.

## Use when
- Finishing any tuning work, publishing a recipe, or handing a setup to another team.

## DO NOT use when
- Still exploring; but start the record now and fill it as you go.

Follow the persona hard rules: read every input file before answering; compute from the artefact, not from memory; trust measured and logged values over predictions; one change at a time; state every number with its unit and where it came from.

## Procedure
1. **Pin the engine** to a commit SHA or image digest, never "latest" or a branch.
2. **Pin the weights:** exact file name plus sha256 or repository revision.
3. **Capture the full launch configuration:** every flag or the whole config file, not "whatever the start script sets".
4. **Record hardware:** GPU model, count, driver, node count, interconnect if multi-node.
5. **Record the benchmark:** fixed prompt set (versioned), number of runs, concurrency levels, warm/cold, raw results.
6. **Run the validation battery** before calling the lane validated: chat, tool call, streaming, long-context needle, a concurrency bench on the fixed prompt set, and a tool-use evaluation.
7. **Keep every script, setting, log and result in one run folder,** then run `scripts/lane_record_check.py lane.json` until it prints `complete: true`.

## Tools
`scripts/lane_record_check.py LANE.json`: lists missing items and floating pins; exit 1 until complete.

## Worked example
Team B wants to rebuild Team A's "long-context lane". Its folder has the launch script and a results table, but the script pulls `vllm/vllm-openai:nightly` and downloads `org/model` without a revision; the results list 3 runs at concurrency 1 only; validation says "chat ok". `lane_record_check.py` reports: floating engine pin (nightly), no weights revision, no hardware driver, concurrency bench and four other validation checks missing. Team A pins the image digest and model revision, adds driver 580.x on 2 x L40S, runs concurrency 1/4/8 on prompt set lc-v2, and passes the six checks. The checker now prints complete: true, and Team B reproduces within the reported spread.

## Checklist
- [ ] Engine and weights pinned
- [ ] Full launch config captured
- [ ] Hardware recorded
- [ ] Benchmark prompt set, runs, concurrency and raw results recorded
- [ ] Six validation checks passed
- [ ] lane_record_check.py prints complete: true

## Output
The lane record (JSON) and its run folder, checked complete.

## Avoid
- "Validated" on the strength of one chat that felt fast.
