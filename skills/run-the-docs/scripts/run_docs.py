#!/usr/bin/env python3
"""Follow Markdown pages the way a new reader would, and report what does not work.

  python3 run_docs.py --list README.md docs/*.md        show what would run, and run nothing
  python3 run_docs.py README.md docs/*.md               run it
  python3 run_docs.py --together docs/1.md docs/2.md    the pages are one course, read in order

Run it from the project folder. Every page starts in its own fresh copy of that folder, so your real files are not used,
and a page that quietly relies on an earlier one fails. READ THE --list OUTPUT FIRST: the copy does not stop a command from
using the network or a full path such as /srv/data. Links in the project that lead outside it are left out of the copy.
Needs bash.

What it runs and checks:
  ```python    blocks run in order and share names within a page. `# -> value` after an example is checked, and so is >>> style.
  ```console   lines starting `$ ` are commands; the lines under them are the expected output. `...` matches anything.
  ```bash, sh  run as they are, stopping at the first line that fails. The output is not compared.
  ```json, toml must be valid.
  Links        to files and headings must exist. Web links are listed, not opened.
Blocks in any other language, or with none, are not checked. The last line of the report counts them.
Put <!-- not run: reason --> on the line above a block to leave it out. Every block left out is reported.

Exit: 0 = everything worked, 1 = something is broken, 2 = could not start.
"""
import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

FENCE = re.compile(r"^(?P<pad>[ \t]*)(?P<mark>`{3,}|~{3,})[ \t]*(?P<info>[^\n`]*)\n(?P<body>.*?)^(?P=pad)(?P=mark)[`~]*[ \t]*$", re.M | re.S)
SKIP = re.compile(r"<!--\s*not run:\s*((?:(?!-->).)+?)\s*-->\s*\Z", re.S)
SHELL = {"bash", "sh", "shell", "zsh"}
PROMPT = {"console", "shell-session", "shellsession", "terminal"}

# Runs one Python block at a time in one process, so names carry over within the page.
WORKER = r'''
import ast, doctest, json, os, re, sys, traceback
names = {"__name__": "__main__"}; out = os.fdopen(os.dup(1), "w"); os.dup2(2, 1); sys.path.insert(0, os.getcwd())
NOTE = re.compile(r"#\s*(?:->|=>|\u2192)\s*(.+?)\s*$")
def run(code, label):
    if re.search(r"^\s*>>> ", code, re.M):
        t = doctest.DocTestParser().get_doctest(code, names, label, label, 0); said = []
        doctest.DocTestRunner(verbose=False, optionflags=doctest.ELLIPSIS).run(t, out=said.append, clear_globs=False); names.update(t.globs)
        return ["".join(said).strip()] if said else []
    lines, wrong = code.splitlines(), []
    for node in ast.parse(code).body:
        if not isinstance(node, ast.Expr):
            exec(compile(ast.Module([node], []), label, "exec"), names); continue
        value = eval(compile(ast.Expression(node.value), label, "eval"), names)
        note = NOTE.search(lines[node.end_lineno - 1])
        if not note and node.end_lineno < len(lines) and lines[node.end_lineno].lstrip().startswith("#"): note = NOTE.search(lines[node.end_lineno])
        if note and note[1] not in (repr(value), str(value)):
            wrong.append(f"{ast.get_source_segment(code, node)}  gives {value!r}, page says {note[1]}")
    return wrong
for line in sys.stdin:
    code, label = json.loads(line)
    try: r = run(code, label)
    except BaseException as e: r = ["".join(traceback.format_exception_only(type(e), e)).strip()]
    print(json.dumps(r), file=out, flush=True)
'''


def slug(heading):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)|[`*]", lambda m: m[1] or "", heading).strip().lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def anchors(text):
    seen, out = {}, set(re.findall(r"<a\s+(?:id|name)=[\"']([^\"']+)", text)) | set(re.findall(r"\bid=[\"']([^\"']+)", text))
    for h in re.findall(r"^ {0,3}#{1,6}[ \t]+(.+?)[ \t]*#*$", FENCE.sub("", text), re.M):
        s = slug(h)
        out.add(s if s not in seen else f"{s}-{seen[s]}")
        seen[s] = seen.get(s, 0) + 1
    return out


def blocks(text):
    for m in FENCE.finditer(text):
        pad = m["pad"]
        body = "".join(x[len(pad):] if x.startswith(pad) else x for x in m["body"].splitlines(True))
        skip = SKIP.search(text[:m.start()])
        yield (m["info"].split() or [""])[0].strip("{}.").lower(), body, text.count("\n", 0, m.start()) + 1, skip and skip[1]


def commands(lang, body):
    """[(command, expected output or None)] for a shell block, or [] if it is only sample output."""
    if lang in SHELL and not re.search(r"^\$ ", body, re.M):
        return [(body, None)] if body.strip() else []
    if lang not in SHELL | PROMPT:
        return []
    out = []
    for line in body.splitlines():
        if line.startswith("$ "):
            out.append([line[2:], []])
        elif out and (out[-1][0].endswith("\\")) and not out[-1][1]:
            out[-1][0] += "\n" + line.removeprefix("> ")
        elif out:
            out[-1][1].append(line)
    return [(c, "\n".join(e)) for c, e in out]


def same(want, got):
    tidy = lambda s: "\n".join(x.rstrip() for x in s.strip("\n").splitlines())
    if not want.strip():
        return True
    return bool(re.fullmatch(".*?".join(map(re.escape, tidy(want).split("..."))), tidy(got), re.S))


def stop(group):
    """End a command and everything it started. True if there was anything to end."""
    try:
        os.killpg(group, signal.SIGKILL)
        return True
    except (ProcessLookupError, PermissionError):
        return False


def alive(group):
    try:
        os.killpg(group, 0)
        return True
    except (ProcessLookupError, PermissionError):
        return False


class Session:
    """One reader: one fresh folder, one shell and one Python process."""

    def __init__(self, project, seconds):
        self.root = Path(tempfile.mkdtemp(prefix="run-docs-"))
        self.dir, self.seconds = self.root / "project", seconds
        shutil.copytree(project, self.dir, symlinks=True, ignore=shutil.ignore_patterns(".git", "node_modules", ".venv", "__pycache__"))
        # A link that leaves the copy would let an example change the real file behind it.
        for folder, names, files in os.walk(self.dir):
            for path in (Path(folder, n) for n in names + files):
                if path.is_symlink() and not path.resolve().is_relative_to(self.dir.resolve()):
                    path.unlink()
                    print(f"LEFT OUT  {path.relative_to(self.dir)}  a link that leads outside the copy")
        home = self.root / "home"
        home.mkdir()
        # A small environment, so that keys in yours are not handed to the examples.
        self.env = {"PATH": os.environ.get("PATH", ""), "HOME": str(home), "LANG": "C.UTF-8", "PYTHONDONTWRITEBYTECODE": "1", "TMPDIR": str(home)}
        self.state, self.py, self.background = self.root / "state", None, []

    def shell(self, command, strict):
        """(exit code, output). Variables, functions and the folder carry over to the next command."""
        script = (f'[ -f "{self.state}" ] && . "{self.state}"\n{"set -e" if strict else ":"}\n{command}\n__code=$?\nset +e\n'
                  f'{{ export -p; declare -f; printf "cd %q\\n" "$PWD"; }} > "{self.state}"\nexit $__code\n')
        # Output goes to a file: a pipe would keep us waiting for anything left running in the background.
        with tempfile.TemporaryFile(dir=self.root) as out:
            p = subprocess.Popen(["bash", "-c", script], cwd=self.dir, env=self.env, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, start_new_session=True)
            try:
                code = p.wait(self.seconds)
            except subprocess.TimeoutExpired:
                stop(p.pid)
                p.wait()
                return None, f"did not finish in {self.seconds} seconds"
            if alive(p.pid):
                self.background.append(p.pid)  # such as a server that the next step talks to
            out.seek(0)
            return code, out.read().decode("utf-8", "replace")

    def python(self, code, label):
        if self.py is None:
            self.py = subprocess.Popen([sys.executable, "-c", WORKER], cwd=self.dir, env=self.env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, start_new_session=True)
        timer = threading.Timer(self.seconds, stop, [self.py.pid])
        timer.start()
        try:
            self.py.stdin.write(json.dumps([code, label]) + "\n")
            self.py.stdin.flush()
            line = self.py.stdout.readline()
        except OSError:
            line = ""
        finally:
            timer.cancel()
        if line:
            return json.loads(line)
        stop(self.py.pid)
        self.py.wait()
        self.py = None
        return [f"stopped, or did not finish in {self.seconds} seconds"]

    def close(self):
        if self.py:
            stop(self.py.pid)
            self.py.wait()
        for group in self.background:
            stop(group)
        shutil.rmtree(self.root, ignore_errors=True)


def check_links(page, text, project):
    bad, web = [], 0
    plain = FENCE.sub(lambda m: "\n" * m[0].count("\n"), text)
    targets = re.findall(r"(?<!\\)\]\(\s*<?([^)\s>]+)>?(?:\s+[\"'][^)]*)?\)", re.sub(r"`[^`\n]*`", "", plain)) + re.findall(r"^\s*\[[^\]]+\]:\s*(\S+)", plain, re.M)
    for t in targets:
        if re.match(r"[a-z][a-z0-9+.-]*:|//", t, re.I):
            web += 1
            continue
        path, _, anchor = t.partition("#")
        path = re.sub("%20", " ", path.split("?")[0])
        target = page if not path else (project / path.lstrip("/") if path.startswith("/") else page.parent / path)
        if not target.exists():
            bad.append(f"link to {t}: no such file")
        elif anchor and target.suffix.lower() in (".md", ".markdown") and anchor not in anchors(target.read_text(encoding="utf-8")):
            bad.append(f"link to {t}: no such heading")
    return bad, web


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pages", nargs="+")
    ap.add_argument("--list", action="store_true", help="show the commands and code, and run nothing")
    ap.add_argument("--together", action="store_true", help="read all pages in one folder, in the order given")
    ap.add_argument("--project", default=".", help="folder to copy (default: this one)")
    ap.add_argument("--seconds", type=float, default=60, help="limit for each block or command")
    a = ap.parse_args(argv)
    project, pages = Path(a.project).resolve(), [Path(p) for p in a.pages]
    missing = [str(p) for p in pages if not p.is_file()]
    if missing or not project.is_dir():
        print("cannot find: " + ", ".join(missing or [a.project]), file=sys.stderr)
        return 2
    broken = ran = left_out = web = other = 0
    session = None
    for page in pages:
        text = page.read_text(encoding="utf-8")
        if not a.list and (session is None or not a.together):
            if session:
                session.close()
            session = Session(project, a.seconds)
        bad = []
        for lang, body, line, skip in blocks(text):
            here = f"{page}:{line}"
            steps = commands(lang, body)
            runs = lang in ("python", "py", "python3", "pycon") or bool(steps)
            if skip:
                left_out += 1
                print(f"LEFT OUT  {here}  {skip}")
            elif a.list:
                if runs:
                    print(f"--- {here} ({lang})\n{body.rstrip()}")
            elif steps:
                for command, want in steps:
                    ran += 1
                    code, got = session.shell(command, strict=want is None)
                    if code != 0:
                        bad.append(f"{here}  {command.strip()}\n      failed ({'no exit' if code is None else code}): {got.strip()[-300:]}")
                    elif want is not None and not same(want, got):
                        bad.append(f"{here}  {command.strip()}\n      page says: {want.strip()!r}\n      really:    {got.strip()[:400]!r}")
            elif runs:
                ran += 1
                bad += [f"{here}  {x}" for x in session.python(body, here)]
            elif lang in ("json", "toml"):
                try:
                    if lang == "json":
                        json.loads(body)
                    else:
                        import tomllib
                        tomllib.loads(body)
                    ran += 1
                except ValueError as exc:
                    bad.append(f"{here}  not valid {lang}: {exc}")
            elif lang != "text":
                other += 1
        if not a.list:
            links, n = check_links(page, text, project)
            web += n
            bad += [f"{page}  {x}" for x in links]
            print(f"{'BROKEN' if bad else 'OK    '}  {page}")
            print("".join(f"    {x}\n" for x in bad), end="")
            broken += len(bad)
    if session:
        session.close()
    if not a.list:
        print(f"{broken} problems. {ran} blocks and commands checked, {left_out} left out, {web} web links not opened.")
        if other:
            print(f"{other} blocks in other languages, or with no language, were not checked.")
        if not ran and not broken:
            print("Nothing here could be run, so this proves nothing about the examples.")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
