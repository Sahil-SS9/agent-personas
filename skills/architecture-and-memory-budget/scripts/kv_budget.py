#!/usr/bin/env python3
"""KV-cache and memory budget from a Hugging Face style config.json.

Counts per-token KV only on full-attention layers; sliding-window layers are capped at
their window; linear-attention / SSM layers keep no per-token KV, so hybrid linear-attention / SSM models are not over-charged. Handles GQA
(num_key_value_heads) and MLA (kv_lora_rank + qk_rope_head_dim, one latent per layer).

Usage:
  kv_budget.py CONFIG --kv-bytes {2,1,0.5} [--tokens N] [--streams S] [--pool-gib G]
Output: JSON with per-token bytes, per-window GiB, total GiB and how many windows fit.
Errors: exits 2 with a message when the config lacks the fields needed (never guesses).
"""
import argparse, json, math, sys

GIB = 1024 ** 3
FULL_TYPES = {"full_attention", "attention", "global"}
SLIDING_TYPES = {"sliding_attention", "local"}


def layer_counts(cfg: dict) -> tuple[int, int]:
    """(full-attention layers, sliding-window layers); other layer types keep no per-token KV."""
    lt = cfg.get("layer_types")
    if lt:
        lt = [str(t).lower() for t in lt]
        full = sum(t in FULL_TYPES for t in lt)
        sliding = sum(t in SLIDING_TYPES for t in lt)
        if sliding and not cfg.get("sliding_window"):
            full, sliding = full + sliding, 0  # no window size given: charge them in full (safe side)
        return full, sliding
    if "full_attention_interval" in cfg:
        return cfg["num_hidden_layers"] // cfg["full_attention_interval"], 0
    return cfg["num_hidden_layers"], 0


def kv_layers(cfg: dict) -> int:
    return sum(layer_counts(cfg))


def per_layer_elems(cfg: dict) -> int:
    if cfg.get("kv_lora_rank"):  # MLA: one compressed latent + rope key per layer
        return cfg["kv_lora_rank"] + cfg.get("qk_rope_head_dim", 0)
    heads = cfg.get("num_attention_heads")
    kvh = cfg.get("num_key_value_heads", heads)
    hd = cfg.get("head_dim") or (cfg["hidden_size"] // heads)
    return 2 * kvh * hd


def window_bytes(cfg: dict, kv_bytes: float, tokens: int) -> float:
    full, sliding = layer_counts(cfg)
    per = per_layer_elems(cfg) * kv_bytes
    return full * per * tokens + sliding * per * min(tokens, cfg.get("sliding_window") or tokens)


def bytes_per_token(cfg: dict, kv_bytes: float) -> float:
    """Marginal bytes per token once past any sliding window (full-attention layers only)."""
    full, _ = layer_counts(cfg)
    return full * per_layer_elems(cfg) * kv_bytes


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config")
    ap.add_argument("--kv-bytes", type=float, required=True, help="bytes per KV element: bf16/fp16=2, fp8=1")
    ap.add_argument("--tokens", type=int, default=None)
    ap.add_argument("--streams", type=int, default=1)
    ap.add_argument("--pool-gib", type=float, default=None, help="KV pool GRANTED at startup (read the engine log)")
    a = ap.parse_args(argv)
    try:
        cfg = json.load(open(a.config))
    except (OSError, ValueError) as e:
        print(f"cannot read config: {e}", file=sys.stderr)
        return 2
    if "num_hidden_layers" not in cfg:  # multimodal/speech wrappers nest the language model config
        nested = [k for k, v in cfg.items() if isinstance(v, dict) and "num_hidden_layers" in v]
        if nested:
            key = "text_config" if "text_config" in nested else nested[0]
            print(f"using nested language-model config '{key}'", file=sys.stderr)
            cfg = cfg[key]
    try:
        bpt = bytes_per_token(cfg, a.kv_bytes)
    except KeyError as e:
        print(f"config is missing {e}; cannot compute KV size without it", file=sys.stderr)
        return 2
    full, sliding = layer_counts(cfg)
    out = {"full_attention_layers": full, "sliding_window_layers": sliding, "kv_layers": full + sliding,
           "layers": cfg.get("num_hidden_layers"), "kv_bytes_per_token": bpt}
    if a.tokens:
        win = window_bytes(cfg, a.kv_bytes, a.tokens) / GIB
        out.update(gib_per_window=round(win, 4), total_gib=round(win * a.streams, 4))
        if a.pool_gib is not None:
            out.update(windows_that_fit=math.floor(a.pool_gib / win), fits=win * a.streams <= a.pool_gib)
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
