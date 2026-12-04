---
name: "pressure-and-degradation-policy"
description: "Use when memory pressure appears at runtime: shed context in steps to a floor, fall back, never touch other applications' memory, and heal back up."
license: "MIT"
---

# Pressure and degradation policy

Step 8. When something else takes GPU memory, the server must degrade in a planned order instead of crashing or fighting the other application.

## Use when
- Out-of-memory errors, another application starting on the same card, or designing the runtime's pressure rules.

## DO NOT use when
- Planning first placement: placement-and-offload-planning.

Follow the persona hard rules: read every input file before answering; compute from the artefact, not from memory; trust measured and logged values over predictions; one change at a time; state every number with its unit and where it came from.

## Procedure
1. **Measure the pressure:** free memory per card now, what our model holds (weights and KV separately), and what external applications hold. External memory is never ours to reclaim.
2. **Ladder in order:** (a) shed context one rung at a time (e.g. 262,144 → 131,072 → 65,536), never below the configured floor; (b) if the floor still does not fit, fall back to the smaller installed model; (c) if nothing fits, release the card and do not reload while the pressure persists.
3. **Pick the first rung that frees enough.** Compute the KV freed at each rung (step 2) and stop at the first that restores headroom; do not jump straight to the floor.
4. **Pressure only lowers the rung.** It never raises the ceiling measured for the hardware.
5. **Heal back up** one rung at a time when the external application releases memory, re-checking headroom at each step.
6. **Log** each step: time, trigger, free memory, rung chosen.

## Worked example
Card 48 GiB; our model 30 GiB resident with KV 12 GiB at 131,072 tokens; a training job takes 16 GiB; free 2 GiB; requests fail. Rungs: 65,536 frees 6 GiB (headroom 8 GiB) → choose it. Floor 32,768 is not needed. The training job is not touched. When it exits, step back to 131,072.

## Checklist
- [ ] Free, ours (weights/KV) and external memory measured
- [ ] External memory left alone
- [ ] First sufficient rung chosen, floor respected
- [ ] Fallback order followed if the floor does not fit
- [ ] Heal-back plan and log recorded

## Output
The action now (rung or fallback), the memory it frees, and the heal-back condition.

## Avoid
- Killing or squeezing another application's memory.
- Dropping straight to the floor or below it.
