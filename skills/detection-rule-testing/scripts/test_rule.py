#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pysigma>=2.5", "pysigma-backend-sqlite>=2.4", "google-re2"]
# ///
"""Load one Sigma rule, run it over sample events and count what it catches.

  uv run test_rule.py rule.yml events.jsonl --bad 1001,1002
  uv run test_rule.py rule.yml events.jsonl --labels verdicts.csv --bad-value malicious
  uv run test_rule.py rule.yml events.jsonl --labels verdicts.csv --ways ways.jsonl
  uv run test_rule.py rule.yml events.jsonl                 (only counts what fires)

Events: one JSON object per line. --id names the field that identifies an event (default RecordID).
Labels: a CSV whose first column is that id and whose second column is the verdict.
Ways: events you write yourself, one JSON object per line, because past events only show what already happened:
  {"way": "by script instead of the program", "fire": true, "event": {...}}      another way to reach the same goal
  {"way": "same program, only lists", "fire": false, "event": {...}}             a harmless look-alike
  Copy the shape of a real event and change what differs. other_ways.py, beside this file, lists known ways.
Exit: 0 = every known bad event and every other way was caught, and nothing else fired
      1 = misses, false alarms, known bad events that are not in the sample, or no other ways tested
          (--samples-only accepts a test without them)
      2 = cannot run, or cannot test this rule
Read every NOTE: it marks something your SIEM may treat differently.
Without uv:  python3 -m venv v && v/bin/pip install 'pysigma>=2.5' 'pysigma-backend-sqlite>=2.4' google-re2 && v/bin/python test_rule.py ...
"""
import argparse
import csv
import json
import sqlite3
import sys
from collections import Counter

# Our own columns: the event's position, everything in it as text, and which fields it has.
POSITION, TEXT, PRESENT = "__position", "__all_text", "__present"


class CannotRun(Exception):
    pass


def safe(value):
    """Event and rule text made printable, so that it cannot move the cursor or start a line of its own."""
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    return "".join(c if c.isprintable() else c.encode("unicode_escape").decode() for c in text)


def cut(text, limit):
    return text if len(text) <= limit else f"{text[:limit]} ... ({len(text) - limit} more characters)"


def load_rule(path):
    try:
        from sigma.backends.sqlite import sqliteBackend
        from sigma.collection import SigmaCollection
        from sigma.exceptions import SigmaCorrelationRuleError, SigmaFeatureNotSupportedByBackendError
        import re2  # noqa: F401 - checked here so that a missing or old package gives one clear message
        from sigma.backends.sqlite.runtime import register_sqlite_functions  # noqa: F401
    except ImportError:
        raise CannotRun("pySigma is missing or too old. Use `uv run`, or see --help for the pip command. "
                        f"This is Python {sys.version_info.major}.{sys.version_info.minor}; it needs 3.11 or newer.") from None
    with open(path, encoding="utf-8-sig") as fh:
        text = fh.read()
    try:
        rules = SigmaCollection.from_yaml(text).rules
        if len(rules) != 1 or not hasattr(rules[0], "detection"):
            raise CannotRun("CANNOT TEST: this script tests one ordinary rule at a time. Correlation rules and files with "
                            "several rules may still be valid. Test each ordinary rule in its own file.")
        backend = sqliteBackend(cidr_mode="exact", text_mode="unicode", presence_field=PRESENT, fulltext_field=TEXT)
        queries = backend.convert(SigmaCollection(rules))
        if len(queries) != 1:
            raise CannotRun("CANNOT TEST: this rule has more than one condition. Test each in its own file.")
        return rules[0], queries[0].replace("<TABLE_NAME>", "logs")
    except CannotRun:
        raise
    except (SigmaFeatureNotSupportedByBackendError, SigmaCorrelationRuleError) as exc:
        raise CannotRun("CANNOT TEST: this script tests one ordinary rule at a time, and its engine does not support part of "
                        f"this file. The rule may still be valid in your SIEM.\n{safe(str(exc))}") from None
    except Exception as exc:  # noqa: BLE001 - every other load error is a fault in the rule
        raise CannotRun(f"RULE REJECTED: {type(exc).__name__}: {safe(str(exc))}\n"
                        "Common causes: a modifier Sigma does not have (exact match needs none), lookahead or "
                        "lookbehind in a regex, or a condition naming a section that is not there.") from None


def rule_values(rule):
    """(field, value) for everything the rule looks at. Keywords have no field."""
    def walk(detection):
        for item in detection.detection_items:
            if hasattr(item, "detection_items"):
                yield from walk(item)
                continue
            for value in item.value if isinstance(item.value, list) else [item.value]:
                yield item.field, value
                if type(value).__name__ == "SigmaFieldReference":
                    yield value.field, None
    for detection in rule.detection.detections.values():
        yield from walk(detection)


def flatten(event):
    """The event with inner fields also reachable by dotted name, such as user.name."""
    out, todo = {}, [("", event)]
    while todo:
        prefix, part = todo.pop()
        for key, value in part.items():
            out.setdefault(prefix + key, value)
            if isinstance(value, dict):
                todo.append((prefix + key + ".", value))
    return {**out, **event}


def read_events(path):
    events = []
    with open(path, encoding="utf-8-sig") as fh:
        for number, line in enumerate(fh, 1):
            if line.strip():
                try:
                    row = json.loads(line)
                except (ValueError, RecursionError) as exc:
                    raise CannotRun(f"{path} line {number}: {safe(str(exc))}") from None
                if not isinstance(row, dict):
                    raise CannotRun(f"{path} line {number}: not a JSON object")
                events.append(row)
    if not events:
        raise CannotRun(f"{path} holds no events")
    return events


def cell(value):
    """An event value as SQLite can hold it."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int) and not -2 ** 63 <= value < 2 ** 63:
        return str(value)
    return value if isinstance(value, (str, int, float, type(None))) else json.dumps(value, ensure_ascii=False)


def fires(sql, fields, rows):
    """Positions of the events the rule fires on."""
    import re2
    from sigma.backends.sqlite.runtime import register_sqlite_functions
    folded = Counter(f.lower() for f in fields)
    if clash := [f for f in fields if folded[f.lower()] > 1]:
        raise CannotRun(f"CANNOT TEST: the rule uses fields that differ only in letter case: {safe(', '.join(clash))}")
    if ours := [f for f in fields if f.lower() in (POSITION, TEXT, PRESENT)]:
        raise CannotRun(f"CANNOT TEST: this script keeps the field name {safe(ours[0])} for its own use. The rule may be valid.")
    con = sqlite3.connect(":memory:")
    try:
        register_sqlite_functions(con)
        # RE2 is the engine pySigma checks patterns with. It also cannot be made to run for ever.
        con.create_function("regexp", 2, lambda p, v: v is not None and re2.search(p, str(v)) is not None, deterministic=True)
        names = [POSITION, TEXT, PRESENT, *fields]
        columns = ", ".join('"' + n.replace('"', '""') + '"' + ("" if n == POSITION else " COLLATE NOCASE") for n in names)
        con.execute(f"CREATE TABLE logs ({columns})")
        con.executemany(f"INSERT INTO logs VALUES ({', '.join('?' * len(names))})",
                        ([i, "\n".join(str(cell(v)) for v in row.values() if v is not None and not isinstance(v, dict)),
                          json.dumps(list(row)), *(cell(row.get(f)) for f in fields)] for i, row in enumerate(rows)))
        return {r[0] for r in con.execute(sql.replace("SELECT *", f'SELECT "{POSITION}"', 1))}
    except (sqlite3.Error, re2.error, UnicodeEncodeError) as exc:
        raise CannotRun(f"CANNOT TEST: the rule could not be run over these events: {safe(str(exc))}") from None
    finally:
        con.close()


def kind_of(value):
    if isinstance(value, bool) or value is None:
        return ""
    return ("text" if isinstance(value, str) else "a number" if isinstance(value, (int, float))
            else "a list" if isinstance(value, list) else "an object")


def notes(rule, fields, rows):
    """Things that make this test weaker than it looks."""
    seen = {}
    for row in rows:
        for name, value in row.items():
            seen.setdefault(name, set()).add(kind_of(value))
    for f in fields:
        if f not in seen:
            near = [s for s in seen if s.lower() == f.lower()]
            yield (f"{f} is in none of these events, so that part of the rule is untested."
                   + (f" The events have {', '.join(near)}." if near else ""))
        elif kinds := seen[f] & {"a list", "an object"}:
            yield f"{f} holds {' or '.join(sorted(kinds))}, matched here as one piece of text. Your SIEM may match each value."
    wanted = {}
    for f, value in rule_values(rule):
        name = type(value).__name__
        if f not in seen or name not in ("SigmaNumber", "SigmaCompareExpression", "SigmaString"):
            continue
        if name == "SigmaString" and not str(value).strip("*?").isdigit():
            continue
        exact = name == "SigmaNumber" or name == "SigmaString" and str(value).isdigit()
        wanted.setdefault((f, exact), set()).add("text" if name == "SigmaString" else "a number")
    for (f, exact), kinds in wanted.items():
        other = {"a number", "text"} - kinds
        if other and other <= seen[f]:
            yield (f"the rule compares {f} with {kinds.pop()}, but some events hold it as {other.pop()}. "
                   + ("They do not match here. Your SIEM may differ." if exact else "This script converts it. Your SIEM may not."))


def read_verdicts(args):
    """{id: is it bad}, or None when nothing is known."""
    if args.bad:
        return {x.strip(): True for x in args.bad.split(",") if x.strip()}
    if not args.labels:
        return None
    with open(args.labels, encoding="utf-8-sig", newline="") as fh:
        rows = [(r[0].strip(), r[1].strip().lower()) for r in csv.reader(fh) if len(r) >= 2]
    if not rows:
        raise CannotRun(f"{args.labels} is empty, or does not have two columns")
    out = {}
    for name, verdict in rows:
        is_bad = verdict == args.bad_value.lower()
        if out.setdefault(name, is_bad) != is_bad:
            raise CannotRun(f"{args.labels} gives {safe(name)} different verdicts. Decide which is right first")
    if not any(out.values()):
        found = ", ".join(sorted({v for _, v in rows})[:8])
        raise CannotRun(f"no row says {args.bad_value!r} in the second column. It holds: {safe(found)}")
    return out


def read_ways(path):
    out = []
    with open(path, encoding="utf-8-sig") as fh:
        for number, line in enumerate(fh, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except (ValueError, RecursionError) as exc:
                raise CannotRun(f"{path} line {number}: {safe(str(exc))}") from None
            if not (isinstance(row, dict) and isinstance(row.get("way"), str) and row["way"].strip()
                    and isinstance(row.get("fire"), bool) and isinstance(row.get("event"), dict) and row["event"]):
                raise CannotRun(f'{path} line {number}: needs "way" (text), "fire" (true or false) and "event" (an object with fields)')
            out.append(row)
    if not any(w["fire"] for w in out):
        raise CannotRun(f"{path} has no way that must fire. Add other ways to reach the same goal")
    if all(w["fire"] for w in out):
        raise CannotRun(f'{path} has no harmless look-alike. Add some with "fire": false, or a rule that fires on everything would pass')
    return out


def test_ways(sql, fields, whole, known, attacks, normals, ways, id_field):
    """Print how the rule does on the hand-written events. True if every one came out right.

    fields: what the rule reads. whole: True if it also searches all the text (keywords). known: every field real events have."""
    events = [flatten(w["event"]) for w in ways]
    hit = fires(sql, fields, events)
    text = lambda e, names: json.dumps({k: str(cell(e[k])).lower() for k in names if k in e and k != id_field}, sort_keys=True)
    everything = lambda e: text(e, e)
    to_rule = everything if whole else lambda e: text(e, fields)
    past_attacks, past_normals, seen_by_rule = {everything(e) for e in attacks}, {everything(e) for e in normals}, {to_rule(e) for e in attacks}
    must, quiet, seen, told = set(), set(), set(), []
    for i, (w, e) in enumerate(zip(ways, events, strict=True)):
        name = safe(w["way"])[:120]
        if (key := (w["fire"], everything(e))) in seen:
            told.append(f"  LISTED TWICE  {name}  (counted once)")
        elif (not w["fire"], everything(e)) in seen:
            told.append(f"  CHECK YOUR OWN EVENT  {name}  (the same event is listed both ways, to fire and not to fire)")
        elif not w["fire"] and everything(e) in past_attacks:
            told.append(f"  CHECK YOUR OWN EVENT  {name}  (it is a copy of a past attack, so it is not harmless. Do not change the rule for it)")
        elif w["fire"] and everything(e) in past_normals:
            told.append(f"  CHECK YOUR OWN EVENT  {name}  (it is a copy of a past normal event, so it should not fire)")
        elif w["fire"] and to_rule(e) in seen_by_rule:
            told.append(f"  SAME AS A SAMPLE  {name}  (nothing the rule reads differs from a past attack, so it is not counted)")
        else:
            (must if w["fire"] else quiet).add(i)
        seen.add(key)
    print(f"OTHER WAYS: caught {len(hit & must)} of {len(must)}, and fired on {len(hit & quiet)} of {len(quiet)} harmless look-alikes.")
    for title, wrong in (("MISSED WAY", must - hit), ("WRONGLY FIRED", quiet & hit)):
        for i in sorted(wrong):
            print(f"  {title}  {safe(ways[i]['way'])[:120]}")
            if title == "WRONGLY FIRED" and (alike := [a for a in attacks if to_rule(a) == to_rule(events[i])]):
                e = events[i]
                differs = min(([k for k in {**a, **e} if k != id_field and text(a, [k]) != text(e, [k])] for a in alike), key=len)
                print(f"    To this rule it looks like a past attack. It differs from a past attack only in: {safe(', '.join(sorted(differs)))}. "
                      "If it is harmless because of that, the rule must read it. If it is not harmless, correct the event, not the rule.")
    if told:
        print("\n".join(told))
    if odd := sorted({k for e in events for k in e} - known):
        print(f"NOTE: your own events use fields the real ones do not have: {safe(', '.join(odd))}")
    if not must or not quiet:
        print("NOT FINISHED: --ways needs at least one other way and one harmless look-alike that count.")
    return bool(must and quiet) and hit & (must | quiet) == must and not any("CHECK YOUR OWN" in x for x in told)


def show(title, events, positions, id_field, limit=8):
    print(f"{title}: {len(positions)}")
    for i in sorted(positions)[:limit]:
        text = "  ".join(f"{safe(k)}={safe(v)}" for k, v in events[i].items() if k != id_field)
        print(f"  {safe(events[i].get(id_field))}  {cut(text, 260)}")
    if len(positions) > limit:
        print(f"  ... and {len(positions) - limit} more")


def test(args):
    (rule, sql), events, verdicts = load_rule(args.rule), read_events(args.events), read_verdicts(args)
    rows = [flatten(e) for e in events]
    fields = list(dict.fromkeys(f for f, _ in rule_values(rule) if f))
    whole = any(f is None for f, _ in rule_values(rule))
    known = {k for r in rows for k in r}
    hit = fires(sql, fields, rows)
    warnings = "".join(f"NOTE: {safe(n)}\n" for n in notes(rule, fields, rows))
    if verdicts is None:
        print("RULE LOADS\n" + warnings, end="")
        show("fires on", events, hit, args.id)
        if args.ways:
            print("NOTE: no verdicts were given, so past events were not judged. Only your own events are tested below.")
            return 0 if test_ways(sql, fields, whole, known, [], [], read_ways(args.ways), args.id) else 1
        return 0
    if without := sum(r.get(args.id) is None for r in rows):
        raise CannotRun(f"{without} events have no {args.id}, so they cannot be matched to a verdict. Check --id")
    ids = [str(r[args.id]) for r in rows]
    counts = Counter(ids)
    if twice := [name for name, is_bad in verdicts.items() if is_bad and counts[name] > 1]:
        raise CannotRun(f"{args.id} {safe(', '.join(twice[:8]))} is used by more than one event, so the verdict is unclear")
    bad = {i for i, name in enumerate(ids) if verdicts.get(name)}
    if not bad:
        raise CannotRun("none of the bad ids are in the events; check --id, --bad-value and the files")
    untested = [name for name, is_bad in verdicts.items() if is_bad and name not in counts]
    print(f"RULE LOADS. Caught {len(hit & bad)} of {len(bad)} bad events, "
          f"{len(hit - bad)} false alarms in {len(events) - len(bad)} normal events.")
    if untested:
        print(f"NOT TESTED: {len(untested)} known bad events are not in the sample: {safe(', '.join(untested[:20]))}")
    if args.labels and (unknown := {i for i, name in enumerate(ids) if name not in verdicts}):
        print(f"NOTE: {len(unknown)} events have no verdict and were counted as normal. The rule fires on {len(unknown & hit)} of them.")
    print(warnings, end="")
    if bad - hit:
        show("MISSED", events, bad - hit, args.id)
    if hit - bad:
        show("FALSE ALARMS", events, hit - bad, args.id)
    done = hit == bad and not untested
    if args.ways:
        attacks, normals = [rows[i] for i in sorted(bad)], [r for i, r in enumerate(rows) if i not in bad]
        done = test_ways(sql, fields, whole, known, attacks, normals, read_ways(args.ways), args.id) and done
    elif not args.samples_only:
        print("NOT FINISHED: these events only show attacks that already happened. Write down other ways to reach the same goal, and "
              "harmless look-alikes, and test them with --ways. See --help and other_ways.py.")
        done = False
    return 0 if done else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("rule")
    ap.add_argument("events")
    ap.add_argument("--id", default="RecordID")
    known = ap.add_mutually_exclusive_group()
    known.add_argument("--bad", help="comma-separated ids that must fire")
    known.add_argument("--labels", help="CSV of id,verdict")
    ap.add_argument("--bad-value", default="malicious")
    more = ap.add_mutually_exclusive_group()
    more.add_argument("--ways", help="your own events: other ways that must fire, and look-alikes that must not")
    more.add_argument("--samples-only", action="store_true", help="accept a test on past events alone, for example in CI")
    try:
        return test(ap.parse_args(argv))
    except (CannotRun, OSError, UnicodeDecodeError) as exc:
        print(exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
