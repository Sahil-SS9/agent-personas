---
name: "engine-configuration-and-boot-verification"
description: "Use after every start or config change to confirm the engine is really doing what was asked: GPU in use, draft loaded, pool granted, tool calls parsed."
license: "MIT"
---

# Engine configuration and boot verification

Step 5. Engines fail silently: a missing GPU library falls back to CPU, a missing draft head runs without drafting, a turn without tools leaks raw tool-call text. Verify after every start.

## Use when
- After any start, restart, upgrade or flag change, before measuring or shipping.
- Users report sudden slowness, cut-off answers or raw markup.

## DO NOT use when
- Measuring a speed-up: do that in benchmark-discipline-and-ab, after this check passes.

Follow the persona hard rules: read every input file before answering; compute from the artefact, not from memory; trust measured and logged values over predictions; one change at a time; state every number with its unit and where it came from.

## Procedure
1. **Collect evidence:** the full startup log, a short generation log, `nvidia-smi` (or the platform equivalent) after load, and the launch command.
2. **Run `scripts/boot_check.py server.log --smi smi.txt --weights-gib <size> [--expect-draft]`.**
3. **GPU really in use:** memory in use on the GPUs should be at least the resident weights; utilisation should rise during generation. If not, check the backend actually loaded (portable builds load the GPU backend as a plugin; an empty library path makes it fall back to CPU without an error). Fix the library path or build, restart, re-check.
4. **Draft really loaded:** if speculative decoding is on, the log must show drafted tokens and an acceptance rate. "No draft found" or 0 drafted tokens means it never ran; pass the draft path explicitly and re-check before any speed conclusion.
5. **Granted capacity:** copy the pool / streams / context the engine actually granted into the plan (step 2). If it refused a window, it names the bytes: retry at the stated fit with a margin, cap the retries, and record the window that served.
6. **Tool calls:** the server converts tool-call markup only for tools offered in that request. Raw `<tool_call>` text in a final answer usually means the agent sent that turn without tools (often a final summary at an iteration limit). Fix the agent side first; add a server-side guard only if needed.
7. **Engine patches:** every patch has an off switch and a measured effect; check greedy outputs stay byte-identical after each change, and keep coupled patches together.

## Tools
`scripts/boot_check.py LOG [--smi FILE] [--weights-gib W] [--expect-draft]`: findings JSON; exit 1 on gpu_not_used, draft_not_loaded, thinking_truncation or toolcall_markup_leak.

## Worked example
A restart with `--ctx-size 262144` fails: the engine says the 262,144-token window needs 9.8 GiB of KV and only 7.1 GiB is free. Retry at the stated fit with a margin: 7.1 / 9.8 x 262,144 = 189,900 tokens; take 180,224 (a block multiple below it), cap at two retries. The engine starts and logs `n_ctx = 180224`. Record 180,224 as the window that served, not 262,144, and pass it to step 2. Then `boot_check.py` on the new log and GPU snapshot: no findings, so measurement can start.

## Checklist
- [ ] Startup log, generation log, GPU snapshot collected
- [ ] boot_check.py run and output saved
- [ ] GPU in use confirmed (memory and utilisation)
- [ ] Draft loaded with non-zero drafted tokens (if speculative decoding is on)
- [ ] Granted pool / window copied into the plan
- [ ] Tool-call leaks traced to the request that lacked tools

## Output
Pass, or each silent failure with its evidence line and fix, re-checked after the fix.

## Avoid
- Concluding "the feature gives no gain" when it never ran.
- Blaming the server parser before checking which tools the request offered.
