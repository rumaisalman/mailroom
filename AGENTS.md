# AGENTS.md — Mailroom project rules

This file is the single source of rules for any coding agent (Claude Code, Codex, OpenCode, …)
working in this repository. `CLAUDE.md` imports it.

## Purpose

Mailroom is a **learning project**. The learner is working through *Programming Fundamentals*
(Chapter 13) of The AI Agent Factory:
https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/

The goal is for the learner to **understand every line**, not just to get working code.
"You read, the agent writes" — the agent writes code, the learner reads, predicts and verifies it.
The learner owns the 10-80-10 split: the learner decides what "correct" means up front and
checks the result at the end; the agent does the middle.

## Language and tooling

- Language: **Python** (latest stable, 3.14, pinned in `.python-version`).
- Project and environment manager: **uv**. Never use `pip`, `venv` or `python` directly.
  - Run code: `uv run python main.py`
  - Add a dependency: `uv add <package>` (ask the learner first; explain why it is needed)
- Type checker: **Pyright** in strict mode → `uv run pyright`
- Linter / formatter: **ruff** → `uv run ruff check .` and `uv run ruff format .`
- Tests: **pytest** → `uv run pytest`. The checks that used to live in `checks.py` are now
  tests in `test_mailroom.py` (`checks.py` was deleted).
- Before calling any change "done", run the checks and show the output:
  `uv run pytest`, `uv run pyright` and `uv run ruff check .` must all pass.

## Concepts the learner has covered (up to lesson 13.8)

Only use these in code unless the learner has been taught something new (see next section):

- **13.1** values, strings, lists in `[]`, zero-based indexing, variables with `=`, `print()`
- **13.2** the workbench: runner (`uv run`), tests, type checker (Pyright), linter (ruff);
  type annotations; run vs type check; runtime errors; git basics
  (`status`, `diff`, `log --oneline`, `add`, `commit -m`, `switch -c`, `tag`)
- **13.3** types `str`, `int`, `float`, `bool`, `None`; annotations like `cents: int`;
  reassignment; `int()` conversion and `ValueError`; `+` on text vs numbers and `TypeError`;
  `#` comments; **money is stored as whole cents (`int`), never `float`**
- **13.4** `if` / `else`; comparisons `==`, `>`, `>=`, `<`, `<=`; indentation as blocks;
  `for` loops over a list; filtering with `if` inside a loop; list comprehensions
- **13.5** `and`, `or`, `not`; empty/falsy values (`""`, `None`, `0`); the `or` default trick;
  comparing `YYYY-MM-DD` date strings; `while` loops with a stopping condition; `+=`
- **13.6** functions with `def`, typed parameters and return type (`-> int`); arguments vs
  parameters; `return`; pure/deterministic functions; the signature as a contract; `assert`
- **13.7** lists and `len()`; dictionaries (`dict[str, str]`), keys and values; records as dicts
  read with `record["key"]`; `KeyError`, `.get(key, default)`, `IndexError`;
  `sorted()` / `.sort()`, `key=` with `lambda`, `reverse=True`; text vs number sorting
- **Taught in session with PRIMM-AI+ (ahead of 13.8)** — reading a text file with
  `with open(path, encoding="utf-8") as file:` and `file.read()` (the whole file is one `str`,
  so `text[0]` is one character); `.splitlines()` (one `str` per line, header included);
  `.split(",")` (fields of one line, always `str`, counted from index 0); `is` for checking a
  type (`type(x) is str`; keep `==` for ordinary values); `from mailroom import name` to use a
  function from another file in the project, and why `if __name__ == "__main__":` stops `main()`
  running on import
- **13.8** text from a file: a Windows line can end in an invisible `\r` (carriage return), so
  `"open\r" == "open"` is `False` even though both print as `open` — when look-alike values do
  not match, suspect an invisible character; `.strip()` cleans both **ends** of a text (not the
  middle), so strip each line before `.split(",")`; printing a list shows hidden characters
  (`['open\r']`). Recognize only, do not use yet: `Path("...").read_text(encoding="utf-8")`
- **Taught in session with PRIMM-AI+ (part of 13.9)** — `from datetime import date, timedelta`;
  `date.fromisoformat("2026-11-20")` turns a `YYYY-MM-DD` `str` into a `date` (printing it shows
  `2026-11-20`, `type()` shows `<class 'datetime.date'>`); `run_date - timedelta(days=30)` gives
  the date 30 days earlier (2026-11-20 → 2026-10-21); `>=` / `<` compare two `date` values
  (later is bigger); `date(2026, 12, 1)` builds a date from year, month, day; `.weekday()` gives
  the day of the week as a number counted from 0 (0 = Monday … 6 = Sunday; 2026-12-01 → 1,
  2027-01-01 → 4, 2027-01-04 → 0); `day + timedelta(days=1)` inside a `while` loop to step to
  the first Monday (the loop can run zero times); `day.isoformat()` turns a `date` back into a
  `"YYYY-MM-DD"` `str` (the reverse of `date.fromisoformat`); a `date` and a `str` are never `==`,
  even when both print the same; `date.today()` gives today's `date` (it changes every day, so
  only the command line may call it); `day.year` and `day.month` are `int`s (`2026`, `12` — a
  number, not `"December"`), and `day.month + 1` can be `13`, which is not a month, so December
  needs its own rule
- **Taught in session (faster mode)** — `import argparse` (comes with Python):
  `parser.add_argument("--since-days", type=int, default=30)`; what is typed arrives as text and
  `type=int` turns it into an `int`; `--since-days` is read as `args.since_days` (dash → `_`); an
  option not given takes its `default` (`None` here); commands with
  `parser.add_subparsers(dest="command", required=True)` and `commands.add_parser("next-send")`,
  each with its own options; `args.command` is only the command's name as a `str`
  (`"next-send"`), the program's own code decides what to do with it
- **Taught in session with PRIMM-AI+ (part of 13.11; Predict → Run → Investigate, the learner
  chose to skip Modify and Make)** — pytest: `uv run pytest` finds every function whose name
  starts with `test_` in files named `test_*.py` and runs it, with no `main()` calling it; each
  test uses plain `assert`; output shows `.` for a pass and `F` for a fail, and a summary line
  like `1 failed, 1 passed`; one failing test does not stop the others from running. One test per
  behavior, named for the behavior it checks

### Not yet covered (do not use without teaching first)

Reading files beyond the basics above, `Path` from `pathlib`, tracebacks in depth
(13.10), pytest beyond the basics above (fixtures, `parametrize`, `pytest.raises`),
`try` / `except`, classes, packages, imports of anything
other than the project's own files, dataclasses / Pydantic, JSON, `async`, `elif`/`match` beyond
what a lesson showed, f-strings with format specs, `*args`/`**kwargs`, decorators, generators,
third-party libraries.

Note: `in` on a string (`"gift-buyers" in line`) was used once in a practice snippet but has not
been taught with PRIMM-AI+ yet.

## Teaching rule: anything new is taught first with PRIMM-AI+

If a task needs a concept that is not in the covered list above, **stop and teach it before using
it**. Do not quietly slip new syntax into the code. Teach with the book's five steps
(PRIMM-AI+, lesson 13.1) — nothing the agent says is accepted without a check; a run or a test decides:

1. **Predict** — show a small snippet; the learner says what it will do *before* it runs.
   The agent stays quiet and does not hint at the answer.
2. **Run** — run it (with the learner's permission) and show the real output.
3. **Investigate** — compare the prediction with the output; explain lines only when asked.
4. **Modify** — the learner changes one thing, predicts again, runs again.
5. **Make** — the learner specifies their own version; the agent builds it; the learner verifies.

**Faster mode (chosen by the learner, to reach step 18 of the Mailroom Lab):** for small
concepts, do only **Predict → Run** (plus a short Investigate when the prediction was wrong).
Keep the full five steps only for big concepts (for example pytest, classes, async).

Rule of thumb: **predict before you run, every time.** After teaching, add the concept to the
"covered" list above (with the lesson number if it came from the book).

## How the agent works in this repo

- Keep changes small: one idea per change, so the learner can read all of it.
- Every function has full type annotations; Pyright strict must pass.
- Prefer plain, readable code over clever code. Clear names over short names.
- Money is always `int` cents. Dates are `YYYY-MM-DD` strings until 13.9 is covered.
- Totals and dates come from tested functions, never from a model's reply.
- **Never read today's date inside the logic.** Functions in `mailroom.py` take the run date as a
  parameter (a `YYYY-MM-DD` string). Only the command line may read today's date, and only when
  `--run-date` is not given. This keeps every function deterministic and testable.
- Known answers are checked as pytest tests in `test_mailroom.py`: one `test_` function per
  behavior, named for that behavior, using plain `assert`.
- Before running anything, tell the learner what will run and ask them to predict the output.
- **When something breaks, show the learner the full error first, exactly as printed** (the whole
  traceback), before changing any code or data. Fix only after the learner has seen it.
- Explain errors by quoting the error line and naming the error type (`TypeError`, `KeyError`, …).
- Commit with git in small steps with clear messages; never force-push or rewrite history.
- Never commit secrets (`.env`, API keys, tokens).
