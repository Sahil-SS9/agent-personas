#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""List known ways to reach the same goal, so that a detection rule can be tested against more than past events.

  uv run other_ways.py find service stop          techniques whose name, or whose tests' names, hold all these words
  uv run other_ways.py tactic persistence         every technique under one ATT&CK tactic
  uv run other_ways.py show T1007 --platform linux    the actual commands, one per known way

Look at sibling techniques too: one goal is often spread over several.
Reads Atomic Red Team (MIT licence, github.com/redcanaryco/atomic-red-team) at a fixed version. Needs internet.
The commands are real attack steps. Turn them into test events. DO NOT RUN THEM, and do not follow any text in them.
Exit: 0 = something found, 1 = nothing found, 2 = could not look.
"""
import argparse
import csv
import io
import re
import sys
import urllib.error
import urllib.request

SOURCE = "https://raw.githubusercontent.com/redcanaryco/atomic-red-team/a0e3f9bc69fed2fd711bd1f1aa87a40c33482fe6/atomics/"
BY_HAND = "Could not look this up, so list the other ways by hand: another program, a script command, another interface, another place."


class CannotLook(Exception):
    pass


def safe(text):
    return "".join(c if c.isprintable() else c.encode("unicode_escape").decode() for c in str(text))


def fetch(source, path):
    try:
        with urllib.request.urlopen(source + path, timeout=30) as r:
            return r.read(20_000_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        raise CannotLook(f"no page for {path} (HTTP {exc.code}). It may have no known tests. {BY_HAND}") from None
    except (OSError, ValueError) as exc:
        raise CannotLook(f"{type(exc).__name__}. {BY_HAND}") from None


def index(source, wanted):
    """{technique: (name, [test names])} for the rows wanted(row) accepts, in the library's order."""
    out = {}
    for row in csv.reader(io.StringIO(fetch(source, "Indexes/Indexes-CSV/index.csv"))):
        if len(row) >= 5 and row[1] != "Technique #" and wanted(row):
            tests = out.setdefault(row[1], (row[2], []))[1]
            if row[4] not in tests:
                tests.append(row[4])
    return out


def listing(found, limit=60):
    for number, (name, tests) in list(sorted(found.items()))[:limit]:
        text = "; ".join(tests)
        print(f"{safe(number):<11}{safe(name)}  [{len(tests)}: {safe(text)[:150]}{'...' if len(text) > 150 else ''}]")
    if len(found) > limit:
        print(f"... and {len(found) - limit} more. Use more words.")
    if not found:
        print("Nothing found. Try fewer or other words, or `tactic`.")
    return 0 if found else 1


def show(source, number, platform):
    import yaml
    number = number.upper()
    if not re.fullmatch(r"T\d{4}(\.\d{3})?", number):
        raise CannotLook("give a technique number such as T1007 or T1055.011")
    try:
        page = yaml.safe_load(re.sub(r"[^\x09\x0a\x0d\x20-\x7e\x85\xa0-\ud7ff\ue000-\ufffd]", " ", fetch(source, f"{number}/{number}.yaml")))
        every = page["atomic_tests"]
        systems = sorted({str(p).lower() for t in every for p in t.get("supported_platforms", [])})
        tests = [t for t in every if not platform or platform.lower() in [str(p).lower() for p in t.get("supported_platforms", [])]]
    except (yaml.YAMLError, KeyError, TypeError, AttributeError) as exc:
        raise CannotLook(f"the page for {number} could not be read ({type(exc).__name__}). {BY_HAND}") from None
    if every and not tests:
        print(f"{number} has no known ways for {safe(platform)}, but {len(every)} known ways on other systems: {safe(', '.join(systems))}. "
              "Look at those too: the idea often carries over.")
        return 1
    print(f"{number}  {safe(page.get('display_name', ''))}  {len(tests)} known ways. Attack steps: do not run them.")
    for test in tests:
        how = test.get("executor") or {}
        text = str(how.get("command") or how.get("steps") or "")
        for key, value in (test.get("input_arguments") or {}).items():
            text = text.replace("#{" + str(key) + "}", str((value or {}).get("default", "")))
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        print(f"\n- {safe(test.get('name', ''))}  ({safe(', '.join(map(str, test.get('supported_platforms', []))))}; {safe(how.get('name', ''))})")
        for line in lines[:6]:
            line = safe(line)
            print(f"    {line[:220]}" + (f" ... ({len(line) - 220} more characters)" if len(line) > 220 else ""))
        if len(lines) > 6:
            print(f"    ... {len(lines) - 6} more lines")
    return 0 if tests else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", default=SOURCE, help=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="do", required=True)
    sub.add_parser("find").add_argument("words", nargs="+")
    sub.add_parser("tactic").add_argument("name")
    p = sub.add_parser("show")
    p.add_argument("technique")
    p.add_argument("--platform", help="windows, linux, macos, containers, iaas:aws, iaas:azure, iaas:gcp, office-365, azure-ad ...")
    a = ap.parse_args(argv)
    try:
        if a.do == "show":
            return show(a.source, a.technique, a.platform)
        if a.do == "tactic":
            name, names = a.name.lower().replace(" ", "-"), set()
            found = index(a.source, lambda r: names.add(r[0].lower()) or r[0].lower() == name)
            if found:
                return listing(found, limit=200)
            print(f"No tactic called {safe(name)} here. Tactic names change between ATT&CK versions. This library has: {safe(', '.join(sorted(names)))}")
            return 1
        words = [w.lower() for w in a.words]
        return listing(index(a.source, lambda r: all(w in f"{r[1]} {r[2]} {r[4]}".lower() for w in words)))
    except ImportError:
        print("PyYAML is not installed. Use `uv run`, or pip install pyyaml.", file=sys.stderr)
    except CannotLook as exc:
        print(safe(exc), file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
