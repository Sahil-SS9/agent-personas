#!/usr/bin/env python3
"""Read a server startup/run log (and optional nvidia-smi output) for silent failures.

  boot_check.py LOG [--smi NVIDIA_SMI_TXT] [--weights-gib W] [--expect-draft]

Findings (each one is evidence to confirm, not a verdict):
  gpu_not_used          offload requested/expected but GPU memory in use is below the weight size
                        (needs --weights-gib and --smi), or GPU utilisation is 0 while tokens are generated
  draft_not_loaded      speculative decoding requested but the log says no draft, or 0 drafted tokens
  draft_low_acceptance  acceptance is reported; printed so you compare speeds (no threshold is set here)
  granted_pool          the KV pool / streams the engine actually granted (copy these into the plan)
  thinking_truncation   finish_reason "length" with empty content: hidden reasoning used the token budget
  toolcall_markup_leak  raw <tool_call> text in assistant output
Exit 1 when any of gpu_not_used, draft_not_loaded, thinking_truncation, toolcall_markup_leak is found.
"""
import argparse, json, re, sys

MIB_RE = re.compile(r"(\d+)\s*MiB\s*/\s*(\d+)\s*MiB")
ACC_RE = re.compile(r"accept\w*\s*[=:]\s*([\d.]+)?\s*\(?\s*(\d+)\s*accepted\s*/\s*(\d+)\s*(?:generated|drafted)", re.I)
POOL_RE = re.compile(r"pool\s+([\d.]+)\s*GiB[^\n]*?(\d+)\s+streams?", re.I)


def check(log: str, smi: str | None, weights_gib: float | None, expect_draft: bool) -> dict:
    f = {}
    if smi:
        used = [int(a) for a, _ in MIB_RE.findall(smi)]
        util = [int(u) for u in re.findall(r"Util\w*\s*:?\s*(\d+)\s*%", smi)]
        if weights_gib is not None and used and sum(used) / 1024 < weights_gib:
            f["gpu_not_used"] = f"GPU memory in use {sum(used)/1024:.1f} GiB < weights {weights_gib} GiB"
        elif util and max(util) == 0 and re.search(r"tok/s|tokens per second", log):
            f["gpu_not_used"] = "GPU utilisation 0% while the log shows generation"
    spec_requested = expect_draft or re.search(r"spec(ulative)?[-_ ]?(type|decod)|draft", log, re.I)
    if spec_requested:
        if re.search(r"no draft|continuing without|draft model not found|none found", log, re.I):
            f["draft_not_loaded"] = "log says the draft was not loaded"
        for m in ACC_RE.finditer(log):
            acc, gen = int(m.group(2)), int(m.group(3))
            if gen == 0:
                f["draft_not_loaded"] = "0 drafted tokens: speculative decoding never ran"
            else:
                f["draft_low_acceptance"] = f"acceptance {acc}/{gen} = {acc/gen:.2f}"
    p = POOL_RE.search(log)
    if p:
        f["granted_pool"] = {"pool_gib": float(p.group(1)), "streams": int(p.group(2))}
    if re.search(r'"finish_reason"\s*:\s*"length"', log) and re.search(r'"content"\s*:\s*""', log):
        f["thinking_truncation"] = "empty content with finish_reason length"
    if re.search(r"<tool_call>", log):
        f["toolcall_markup_leak"] = "raw <tool_call> markup in output"
    return f


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("log"); ap.add_argument("--smi"); ap.add_argument("--weights-gib", type=float)
    ap.add_argument("--expect-draft", action="store_true")
    a = ap.parse_args(argv)
    try:
        log = open(a.log, errors="replace").read()
        smi = open(a.smi, errors="replace").read() if a.smi else None
    except OSError as e:
        print(f"cannot read input: {e}", file=sys.stderr); return 2
    f = check(log, smi, a.weights_gib, a.expect_draft)
    print(json.dumps(f, indent=1))
    bad = {"gpu_not_used", "draft_not_loaded", "thinking_truncation", "toolcall_markup_leak"}
    return 1 if bad & f.keys() else 0


if __name__ == "__main__":
    sys.exit(main())
