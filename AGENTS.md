# AGENTS.md

Instructions for AI coding agents working in this repository, and for the people who run
them.

## The project

`unitext` is a small Python library with no runtime dependencies, for Python 3.12 and
later. The code is in `src/unitext/`, one module per topic (durations, sizes, ranges,
slugs, text), and each module has its tests in `tests/test_<module>.py`.

## Commands

```sh
uv sync
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

Run all of them before you call a change finished.

## Conventions

- Work on one claimed issue at a time. Read the issue's comments first: if someone has
  claimed it or a pull request for it is open, stop and pick another.
- Write a test that fails on `main` before you change any code, and keep it in the
  module's test file.
- Use the standard library only. Keep to the ruff settings in `pyproject.toml` (line
  length 100).
- Make the smallest change that fixes the issue. No unrelated refactors or reformatting.
- The pull request description says `Closes #N` and fills in the template's checklist.
- Commit messages have a short subject in the imperative. Put AI disclosure in the pull
  request description, not in commit trailers.

## What to leave alone

- The seeded bugs. Each open `good first issue` is a planted bug, and its test is not in
  the repository on purpose: write your own from the issue text. Fix only the issue you
  claimed, even if you notice another seeded bug, since each one is meant for someone's
  first contribution.
- `pgoblin/playground.toml`, the policy pack people copy to try pgremlin.
- `.github/workflows/`: the workflow runs only when started by hand (`workflow_dispatch`)
  and stays that way.
- `uv.lock` and `pyproject.toml`, unless the issue is about them.
- `LICENSE`.

## AI policy

AI-assisted contributions are welcome here. Disclose AI use in the pull request
description: say which tool helped and what you checked yourself. The person who opens the
pull request is responsible for all of it, must understand the change, and must have run
the tests and linters locally before opening it.
