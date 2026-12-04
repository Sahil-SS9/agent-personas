#!/usr/bin/env python3
"""Check whether weights + KV fit on the GPUs, and size MoE expert offload.

Dense / layer-split mode:
  fit_plan.py fit --weights-gib W --kv-gib K --cards N --card-gib C --reserve-gib R
MoE expert offload mode (experts of the first N layers kept in system RAM):
  fit_plan.py moe --vram-gib V --reserve-gib R --non-expert-gib E --kv-gib K
                  --expert-layers L --expert-gib-total X [--ram-gib M]

--reserve-gib has no default on purpose: it depends on the engine and hardware
(runtime, activations, graphs). Measure it or take it from the engine's own log.
Exit 0 = fits, 1 = does not fit, 2 = bad input. Output is JSON.
"""
import argparse, json, math, sys


def fit(a):
    usable = a.cards * (a.card_gib - a.reserve_gib)
    need = a.weights_gib + a.kv_gib
    out = {"usable_gib": round(usable, 3), "need_gib": round(need, 3), "fits": need <= usable,
           "headroom_gib": round(usable - need, 3),
           "note": "Even split assumed; check the largest per-card share, not only the total."}
    if a.cards > 1:
        out["per_card_need_gib_if_even"] = round(need / a.cards, 3)
        out["per_card_usable_gib"] = round(a.card_gib - a.reserve_gib, 3)
    return out


def moe(a):
    per_layer = a.expert_gib_total / a.expert_layers
    room = a.vram_gib - a.reserve_gib - a.non_expert_gib - a.kv_gib
    if room < 0:
        return {"fits": False, "error": "non-expert weights + KV + reserve already exceed VRAM", "room_gib": round(room, 3)}
    on_gpu = min(a.expert_layers, math.floor(room / per_layer))
    in_ram = a.expert_layers - on_gpu
    ram_need = in_ram * per_layer
    out = {"per_layer_expert_gib": round(per_layer, 4), "gpu_room_for_experts_gib": round(room, 3),
           "expert_layers_on_gpu": on_gpu, "layers_with_experts_in_ram": in_ram,
           "ram_gib_for_experts": round(ram_need, 3), "fits": True,
           "placement": "fully on GPU" if in_ram == 0 else "GPU + experts in system RAM (report it as such)"}
    if a.ram_gib is not None:
        out["fits"] = ram_need <= a.ram_gib
        out["ram_headroom_gib"] = round(a.ram_gib - ram_need, 3)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="mode", required=True)
    f = sub.add_parser("fit")
    for k in ("weights-gib", "kv-gib", "card-gib", "reserve-gib"):
        f.add_argument("--" + k, type=float, required=True)
    f.add_argument("--cards", type=int, required=True)
    m = sub.add_parser("moe")
    for k in ("vram-gib", "reserve-gib", "non-expert-gib", "kv-gib", "expert-gib-total"):
        m.add_argument("--" + k, type=float, required=True)
    m.add_argument("--expert-layers", type=int, required=True)
    m.add_argument("--ram-gib", type=float)
    a = ap.parse_args(argv)
    vals = [v for v in vars(a).values() if isinstance(v, (int, float))]
    if any(v < 0 for v in vals) or getattr(a, "cards", 1) < 1 or getattr(a, "expert_layers", 1) < 1:
        print("all sizes must be non-negative and counts at least 1", file=sys.stderr)
        return 2
    out = fit(a) if a.mode == "fit" else moe(a)
    print(json.dumps(out, indent=1))
    return 0 if out["fits"] else 1


if __name__ == "__main__":
    sys.exit(main())
