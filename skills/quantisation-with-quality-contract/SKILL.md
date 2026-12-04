---
name: "quantisation-with-quality-contract"
description: "Use to choose weight and KV precision by measured task and agent quality, not perplexity or file size alone."
license: "MIT"
---

# Quantisation with a quality contract

Step 4. Lower precision trades quality for memory and speed. The trade is judged on the work the model will actually do.

## Use when
- Picking a weight quant or KV precision, or reviewing a quant someone picked.

## DO NOT use when
- The only question is whether it fits: placement-and-offload-planning.

Follow the persona hard rules: read every input file before answering; compute from the artefact, not from memory; trust measured and logged values over predictions; one change at a time; state every number with its unit and where it came from.

## Procedure
1. **Write the quality contract first:** which measures must hold for this deployment. For agents: tool-call accuracy and multi-step task success, not only perplexity. Published evaluation shows 4-bit quantisation can keep tool use within a few points while multi-step real-world task accuracy drops much more, so perplexity alone is not evidence.
2. **Hard constraints next:** the memory limit from step 3, and any exactness requirement (byte-identical replays need exact KV, so no lossy KV).
3. **Read the evaluation table column by column.** Discard candidates that break a hard constraint. Among the rest, prefer the smallest one whose contract measures stay close to the higher-precision reference; name the measure that rules each other candidate out.
4. **Default ceiling and exceptions.** Start from a mid 4-bit class quant. Use 8-bit or bf16 only with a stated reason (it fits fully, or the contract needs it); use 5/6-bit only with a recorded reason. Check the file's real quant type, not just its name.
5. **KV precision:** fp8 KV is lossy; state the agreement figure if known and the extra context it buys. Keep exact KV when outputs must replay byte-for-byte.
6. **If there is no task-level evaluation,** say so and request one on the deployment's own tasks before shipping; do not choose from perplexity.

## Worked example
A summarisation service, limit 30 GiB. Table: Q6_K 33 GiB, ROUGE-L 0.412; Q4_K_M 24 GiB, 0.409; IQ2_M 14 GiB, 0.331, perplexity +6%. Q6_K breaks the memory limit; IQ2_M loses 0.08 ROUGE-L on the task that matters. Ship Q4_K_M; reasons: fits with 6 GiB spare, task score within 0.003 of Q6_K.

## Checklist
- [ ] Quality contract written (task / agent measures named)
- [ ] Hard constraints applied (memory, exactness)
- [ ] Each rejected candidate has a named reason
- [ ] Choice justified on the contract measures, not perplexity alone
- [ ] KV precision decision states the lossy/exact trade

## Output
The chosen quant and KV precision, the contract numbers behind it, and why each alternative lost.

## Avoid
- Choosing the smallest file because perplexity barely moved.
- Lossy KV for a team that needs exact replays.
