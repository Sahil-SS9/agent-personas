#!/usr/bin/env python3
"""Validate a serving-lane record before anyone calls the lane "validated".

  lane_record_check.py LANE.json
Required (a lane is reproducible only when someone else can rebuild it exactly):
  engine.commit or engine.image_digest     pinned engine, never "latest" or a branch name
  weights.file and (weights.sha256 or weights.revision)
  launch.command                           the full command line or config, with every flag
  hardware.gpu, hardware.count, hardware.driver
  bench.prompt_set, bench.runs, bench.concurrency, bench.results
  validation: list of passed checks, covering chat, tool_call, streaming,
              long_context_needle, concurrency_bench, tool_use_eval
Exit 0 = complete, 1 = missing items (listed), 2 = unreadable.
"""
import json, re, sys

REQUIRED_CHECKS = ["chat", "tool_call", "streaming", "long_context_needle", "concurrency_bench", "tool_use_eval"]
FLOATING = re.compile(r"^(latest|main|master|head|nightly|dev)$", re.I)


def get(d, path):
    for p in path.split("."):
        if not isinstance(d, dict) or p not in d:
            return None
        d = d[p]
    return d


def check(rec):
    missing = []
    eng = get(rec, "engine.commit") or get(rec, "engine.image_digest")
    if not eng:
        missing.append("engine.commit or engine.image_digest")
    elif FLOATING.match(str(eng).strip()):
        missing.append(f"engine pin is floating ({eng}); use a commit SHA or image digest")
    for p in ("weights.file", "launch.command", "hardware.gpu", "hardware.count", "hardware.driver",
              "bench.prompt_set", "bench.runs", "bench.concurrency", "bench.results"):
        if get(rec, p) in (None, "", []):
            missing.append(p)
    if not (get(rec, "weights.sha256") or get(rec, "weights.revision")):
        missing.append("weights.sha256 or weights.revision")
    passed = set(rec.get("validation") or [])
    missing += [f"validation:{c}" for c in REQUIRED_CHECKS if c not in passed]
    return missing


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print(__doc__); return 2
    try:
        rec = json.load(open(argv[0]))
    except (OSError, ValueError) as e:
        print(f"cannot read lane record: {e}", file=sys.stderr); return 2
    m = check(rec)
    print(json.dumps({"complete": not m, "missing": m}, indent=1))
    return 0 if not m else 1


if __name__ == "__main__":
    sys.exit(main())
