#!/usr/bin/env python3
"""Speed-up of each draft setting against the no-draft baseline, per concurrency.

  spec_breakeven.py RESULTS.csv [--baseline "no draft"]
CSV columns: setting,concurrency,tok_s[,acceptance]   (tok_s = per-stream decode speed,
same binary, model, prompts and sampler for every row; average of repeated runs).
Prints JSON: for each concurrency, each setting's speed-up and whether it beats baseline.
A setting "pays" only where speed-up > 1.0 at the concurrency you actually serve.
Exit 2 when a concurrency level has no baseline row (cannot compare).
"""
import argparse, csv, json, sys


def analyse(rows, baseline):
    by = {}
    for r in rows:
        by.setdefault(int(r["concurrency"]), []).append(r)
    out, missing = {}, []
    for c, rs in sorted(by.items()):
        base = [float(r["tok_s"]) for r in rs if r["setting"].strip().lower() == baseline.lower()]
        if not base:
            missing.append(c); continue
        b = base[0]
        out[c] = {r["setting"]: {"speedup": round(float(r["tok_s"]) / b, 3),
                                 "pays": float(r["tok_s"]) > b,
                                 "acceptance": (float(r["acceptance"]) if r.get("acceptance") not in (None, "", "-") else None)}
                  for r in rs if r["setting"].strip().lower() != baseline.lower()}
    return out, missing


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv"); ap.add_argument("--baseline", default="no draft")
    a = ap.parse_args(argv)
    rows = list(csv.DictReader(open(a.csv)))
    out, missing = analyse(rows, a.baseline)
    print(json.dumps({"by_concurrency": out, "concurrency_without_baseline": missing}, indent=1))
    return 2 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
