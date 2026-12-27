---
name: "run-the-docs"
description: "Prove that a guide, README or tutorial works by following it in a clean copy, as a new reader would. Use when writing, updating or checking documentation with commands or code, or when readers say the instructions do not work."
license: "MIT"
---

# Run the docs

An example is right when it has been run in the state the reader will be in, not in the state you are in.

1. **Find out what the pages promise.** Can readers start on any page, or is it a course read in order? What must they have first? Whose real files or services do the examples touch?
2. **Look before running.** From the project folder: `python3 scripts/run_docs.py --list README.md docs/*.md` (use the script's full path). Check for commands that delete, send, pay, publish, or use a full path or the network. Leave those out with `<!-- not run: reason -->`, or use a test account you were given.
3. **Run the pages:** `python3 scripts/run_docs.py README.md docs/*.md`. Each page gets its own fresh copy of the project. Use `--together` only when the pages say they are one course. It checks commands, printed output, `# ->` results, settings samples and links. Its last lines count what was left out or not checked, such as blocks in other languages.
4. **Decide which side is wrong.** Usually the page. If the program looks wrong, report it and do not change it unless asked.
5. **Fix the page for the reader:** add the missing step, folder, import or setup on the page that needs it. Correct shown output by copying what really came out.
6. **Run it again until it reports 0 problems.** Then read what it cannot judge: is each step explained, is anything left out, and did you keep every topic the page covered?
7. **Report** what was broken, what you left out and why, and anything not checked, such as web links or another operating system.

**Never try examples in the real folder.** A guide with the wrong setting name can write to real data while appearing to work. If you test by hand, copy the project first, and afterwards confirm that the original is unchanged.

**Do not run all pages in one session** and call them checked. A name defined on page 1 hides a missing line on page 2.

No Python or `bash`, or examples in another language? Do the same by hand: a fresh copy and a new terminal for each page, follow only what is written, and compare every output.

## Example
A backup tool's second page begins `backup.restore("monday")`. It worked for the author, who had just run page 1. A reader who arrives from a search gets `NameError: backup`. The script runs page 2 alone and reports it. The fix is two lines of setup at the top of page 2.
