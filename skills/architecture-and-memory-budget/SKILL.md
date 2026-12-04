---
name: "architecture-and-memory-budget"
description: "Use to compute KV-cache size, per-window and total memory from the model config, and to check it against the memory the engine actually granted."
license: "MIT"
---

# Architecture and memory budget

Step 2. Memory is computed from the model's own config and checked against what the engine reports at startup. Rules of thumb from other architectures are wrong for hybrid and latent-attention models.

## Use when
- Sizing context length, parallel conversations or KV precision.
- A plan was made from a sizing sheet and the server is now up.

## DO NOT use when
- Deciding which GPU holds which layers, or MoE offload: that is placement-and-offload-planning.

Follow the persona hard rules: read every input file before answering; compute from the artefact, not from memory; trust measured and logged values over predictions; one change at a time; state every number with its unit and where it came from.

## Procedure
1. **Read `config.json`** (use `text_config` inside multimodal configs). Note `num_hidden_layers`, `num_attention_heads`, `num_key_value_heads`, `head_dim` (or `hidden_size / num_attention_heads`), any `layer_types` / `full_attention_interval`, and MLA fields `kv_lora_rank`, `qk_rope_head_dim`.
2. **Count KV by layer type.** Full-attention layers keep KV for every token. Sliding-window layers keep at most `sliding_window` tokens. Linear-attention and state-space layers keep a fixed-size state, not per-token KV. A hybrid with 1 full-attention layer in 4 pays per-token KV on a quarter of its layers.
3. **Compute bytes per token (full-attention layers):**
   - GQA/MHA: full-attention layers x 2 (K and V) x KV heads x head_dim x bytes per element;
   - MLA: KV layers x (kv_lora_rank + qk_rope_head_dim) x bytes per element;
   - bytes per element: bf16/fp16 = 2, fp8 = 1.
   Run `scripts/kv_budget.py config.json --kv-bytes 2 --tokens 131072 --streams 2 --pool-gib <granted>` and keep its JSON.
4. **Use KV heads, not attention heads.** Grouped-query models share K/V across heads; using attention heads overstates KV by the group factor.
5. **Window and total:** GiB per window = (full-layer bytes per token x tokens + sliding-layer bytes per token x min(tokens, window)) / 1024^3; total = per window x concurrent full windows.
6. **Check against the granted pool, not the plan.** After start-up, read the engine's own line for the KV pool or number of streams. On unified-memory machines the pool is what was available after weights loaded, minus the engine's reserve, so other processes and containers shrink it. If the granted pool is smaller than planned, report actual capacity and the cause; do not repeat the plan's number.
7. **State the KV-precision trade** if fp8 KV is considered: it roughly halves KV bytes but is lossy (measured top-1 agreement against bf16 is below 100%), so replays are not byte-identical. Hand quality decisions to quantisation-with-quality-contract.

## Tools
`scripts/kv_budget.py CONFIG --kv-bytes B [--tokens N --streams S --pool-gib G]`: JSON with KV layers, bytes per token, GiB per window, total, windows that fit. Exits 2 and names the field when the config lacks one; it never guesses.

## Worked example
A 48-layer model repeats 5 sliding-window layers (window 4,096) then 1 full-attention layer: 8 full, 40 sliding. 8 KV heads, head_dim 128, bf16: 2 x 8 x 128 x 2 = 4,096 bytes per layer per token. One 131,072-token window: full layers 8 x 4,096 x 131,072 = 4.0 GiB; sliding layers 40 x 4,096 x 4,096 = 0.625 GiB; total 4.625 GiB. Charging all 48 layers at full length would claim 24 GiB. The engine log then says `pool 13.1 GiB: 2 streams`; the sheet promised 3. Report 2 streams and the cause: the pool is smaller than planned (13.1 / 4.625 = 2.8).

## Checklist
- [ ] Config read; KV-bearing layers counted from layer types
- [ ] KV heads (not attention heads) and head_dim used
- [ ] kv_budget.py output saved
- [ ] Granted pool read from the startup log and compared with the plan
- [ ] Any shortfall reported with its cause
- [ ] KV precision trade stated if lower precision is proposed

## Output
Bytes per token, GiB per window, total GiB, windows that fit in the granted pool, and any gap between plan and reality with the cause.

## Avoid
- Charging KV on every layer of a hybrid model.
- Quoting the sizing sheet after the engine has reported a different pool.
