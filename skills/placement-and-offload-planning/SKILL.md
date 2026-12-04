---
name: "placement-and-offload-planning"
description: "Use to check weights plus KV fit on the available GPUs with reserves, and to size MoE expert offload into system RAM."
license: "MIT"
---

# Placement and offload planning

Step 3. Decide what lives where: which cards hold which layers, and for mixture-of-experts models, how many layers' experts must sit in system RAM.

## Use when
- A model and context plan must fit on given GPUs.
- A MoE model is larger than VRAM and the engine can keep some layers' experts in system RAM.

## DO NOT use when
- You only need KV size: architecture-and-memory-budget.

Follow the persona hard rules: read every input file before answering; compute from the artefact, not from memory; trust measured and logged values over predictions; one change at a time; state every number with its unit and where it came from.

## Procedure
1. **Take sizes from the artefact**, not a quantisation table: the weight file sizes on disk, or GGUF tensor descriptors for expert vs non-expert bytes. Take KV from step 2.
2. **Set the reserve per card from measurement** (runtime, activations, graphs): from the engine's startup log or a measured run. There is no universal reserve value; if none is measured, say the plan is provisional.
3. **Dense or layer-split fit:** usable = cards x (card memory - reserve); need = weights + KV. Run `scripts/fit_plan.py fit ...`. Also check the largest per-card share: an even total can still overflow one card if the split is uneven.
4. **MoE expert offload:** room = VRAM - reserve - non-expert weights - KV; layers whose experts stay on GPU = floor(room / per-layer expert bytes); the rest go to system RAM. Run `scripts/fit_plan.py moe ... --ram-gib <free RAM>`. Check system RAM too: placement is two-dimensional.
5. **Report placement honestly.** "Runs fully on GPU" and "runs with experts in system RAM" are different results with different speeds; never merge them.
6. **If it does not fit, use a fit ladder in this order** and stop at the first rung that fits: shorter context or fewer streams, lower KV precision (with step 4's quality check), more expert layers in RAM (slower), a smaller quant within the quality contract, then a smaller model. Record which rung you used.

## Tools
`scripts/fit_plan.py fit|moe ...`: JSON with usable memory, need, headroom or expert split; exit 1 when it does not fit. `--reserve-gib` is required on purpose.

## Worked example
2 x 48 GiB cards, measured reserve 2.5 GiB per card; weights 71.0 GiB; KV for one 131,072-token window 9.0 GiB. Usable 2 x 45.5 = 91.0 GiB; need 80.0 GiB; headroom 11.0 GiB. Fits. Per card if even: 40.0 of 45.5 GiB. A second window adds 9.0 GiB: need 89.0, headroom 2.0 GiB, so it fits, but only with an even split; say so.

## Checklist
- [ ] Sizes taken from files or tensor descriptors
- [ ] Reserve measured (or plan marked provisional)
- [ ] fit_plan.py output saved
- [ ] Per-card share checked, not only the total
- [ ] MoE: system RAM checked; placement reported as GPU-only or GPU + RAM experts
- [ ] If not fitting: ladder rung named

## Output
Fits / does not fit, headroom or shortfall in GiB, the expert split for MoE, and the ladder rung used.

## Avoid
- Guessing a reserve and presenting the result as certain.
- Calling a GPU + system-RAM placement "fits on the GPU".
