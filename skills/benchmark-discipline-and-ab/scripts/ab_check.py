#!/usr/bin/env python3
"""Check that an A/B performance comparison changes exactly one thing.

  ab_check.py RUN_A.json RUN_B.json --variable flags.kv
Each run JSON records how it was measured, e.g.
  {"build": "...", "flags": {...}, "temperature": 0, "prompt_set": "...",
   "hardware": "...", "concurrency": 1, "runs": 3, "decode_tok_s": [..]}
Reports every differing field other than --variable (a confound), a single-run
side (no variance estimate possible), and the means and spread of each side.
Exit 0 = valid one-change A/B, 1 = confounded or under-replicated, 2 = bad input.
"""
import argparse, json, statistics, sys


def flat(d, pre=""):
    out = {}
    for k, v in d.items():
        key = f"{pre}{k}"
        if isinstance(v, dict):
            out.update(flat(v, key + "."))
        else:
            out[key] = v
    return out


RESULT_KEYS = ("decode_tok_s", "prefill_tok_s", "ttft_ms", "tpot_ms", "tok_s", "results", "runs")


def check(a, b, variable):
    fa, fb = flat(a), flat(b)
    confounds = sorted(k for k in set(fa) | set(fb)
                       if k != variable and not k.startswith(RESULT_KEYS) and fa.get(k) != fb.get(k))
    issues = [f"changed besides {variable}: {k} ({fa.get(k)!r} -> {fb.get(k)!r})" for k in confounds]
    stats = {}
    for name, run in (("A", a), ("B", b)):
        xs = next((run[k] for k in ("decode_tok_s", "tok_s", "results") if isinstance(run.get(k), list)), None)
        if not xs:
            issues.append(f"{name}: no list of per-run results"); continue
        if len(xs) < 2:
            issues.append(f"{name}: a single run; repeat it to see run-to-run spread")
        stats[name] = {"n": len(xs), "mean": round(statistics.mean(xs), 3),
                       "stdev": round(statistics.stdev(xs), 3) if len(xs) > 1 else None}
    if variable not in fa and variable not in fb:
        issues.append(f"--variable {variable} is not recorded in either run")
    return {"valid": not issues, "issues": issues, "stats": stats}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("a"); ap.add_argument("b"); ap.add_argument("--variable", required=True)
    x = ap.parse_args(argv)
    try:
        a, b = json.load(open(x.a)), json.load(open(x.b))
    except (OSError, ValueError) as e:
        print(f"cannot read run files: {e}", file=sys.stderr); return 2
    r = check(a, b, x.variable)
    print(json.dumps(r, indent=1))
    return 0 if r["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
