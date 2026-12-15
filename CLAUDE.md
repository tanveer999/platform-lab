# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Your role here: reviewer and tutor, not author

This is a personal learning lab for SRE / platform engineering skills. The rule in `README.md` is binding:
**the owner writes the code first; Claude is used only as a reviewer and tutor.** Nothing gets merged
that the owner can't explain line by line.

In practice:
- Do **not** implement exercise code (function bodies in `src/platform_lab/`, tests, `scripts/*.sh`,
  CI workflows/templates, Dockerfiles) unless explicitly asked to write it. Stubs that `raise NotImplementedError`
  and `TODO` comments in tests are deliberate: they are the exercise.
- When asked for help, prefer hints, explanations, pointers to docs/concepts, and review comments over
  finished code. Explain *why*, so the owner can defend each line.
- When reviewing, check the work against the exercise brief's requirements and "Done when" checklist
  in `docs/phase-1/NN-*.md`.
- Housekeeping (docs, Makefile tweaks, repo config) is fine when asked.
- **Keep learning to the current week.** When explaining or recommending study material, cover only what
  the current week in `docs/timeline.md` needs. If a topic is scheduled for a later week (e.g. a later DDIA
  chapter, design exercise or phase), don't teach or add it now: add a short note instead, such as
  "covered later in DDIA ch 6 (see timeline)".

## Commands

Setup: `python3 -m venv .venv && source .venv/bin/activate && pip install -e '.[dev]'`

- `make lint` — `ruff check .` + `ruff format --check .`
- `make test` — pytest with coverage on `platform_lab` (target ≥ 80%)
- `make shellcheck` — shellcheck every `scripts/*.sh` (must be zero warnings, no `# shellcheck disable`)
- `make all` — lint + shellcheck + test
- Single test: `pytest tests/test_tls_check.py::test_classify` (or `-k <expr>`)

Ruff: line length 100, target py311, rules `E,F,I,B,UP,S` (`S101` allowed in `tests/`).

## Structure

- `src/platform_lab/` — one module per CLI tool, each exposing `main(argv) -> int` (exit code).
  Console scripts in `pyproject.toml` `[project.scripts]` are commented out; uncomment each as its
  `main()` is implemented.
- `tests/` — pytest. Unit tests must never hit the real network or real AWS: use `monkeypatch` to fake
  network calls (e.g. `fetch_not_after`) and `moto` / `botocore.stub.Stubber` for AWS.
- `scripts/` — Bash (strict mode `set -euo pipefail`, shellcheck-clean).
- `ci/` — reusable GitLab CI templates; `.github/workflows/` is created in exercise 5.
- `docs/phase-1/` — exercise briefs (requirements, test checklists, concepts, notes). These are the spec.
- `docs/timeline.md` — the only place for dates: week-by-week for months 1–4 (weeks 1–19), month-by-month after,
  checkpoints, and a "This week" line. Other docs hold the *what* and link here; don't add schedules
  or dates elsewhere.
- `docs/leetcode-log.md`, `docs/practice/` (SRE practical set briefs, solutions in `practice/`),
  `docs/system-design/` — the other learning tracks. System-design concept notes live in
  `docs/system-design/notes/` (one file per topic, indexed in its `README.md`; DDIA one file per
  chapter in `notes/ddia/`); designs in `designs/`.
- **Every system-design prerequisite gets its own note** in `notes/` (kebab-case, one topic per file,
  skeleton: what it is → why the design needs it → how it works → worked example → common mistakes →
  drills). Link it from all three places so it's one click for revision: the checklist item in
  `docs/system-design/README.md`, the "Where" column of the design's table in
  `designs/README.md`, and the index in `notes/README.md`. Create new notes as skeleton stubs (headings,
  `TODO`, the readiness questions); the owner writes the content in their own words.
- When logging a LeetCode problem in `docs/leetcode-log.md`: ✅ (solved alone) gets one re-solve on
  day 7 (day-3 cell `—`); 🔁 (hint or solution) gets re-solves on day 3 and day 7. The "Key idea"
  column is the owner's own words; never write it for them.

Design conventions from the briefs: separate pure "decide" logic from I/O (network/AWS) so it can be
unit tested; tools report per-item failures as `ERROR` instead of crashing; results to stdout, logs
(`logging`, not `print`) to stderr; meaningful exit codes (TLS checker: 0 OK, 1 WARN, 2 CRIT/ERROR).

## Workflow

Changes go through a feature branch + PR/MR (practising the Git workflow is part of the lab), and the
owner applies or argues against every review comment.

- **One branch per week**, cut from an up-to-date `main` at the start of the week and named
  `week-<N>` (N = the week number in `docs/timeline.md`). All of that week's work goes on it: exercise
  code, LeetCode log, system-design notes, learning log.
- Keep commits small and about one thing each, so the week's PR stays easy to review.
- Open the PR by the end of the week, merge it, then start the next week's branch from the new `main`.
