# Contributing

This repository is a playground: its open issues labelled `good first issue` are small
bugs planted in `unitext` so that people and pgremlin have something real to fix. Anyone
is welcome to take one.

## Set up

You need Python 3.12 or later and [uv](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/<you>/pgremlin-playground
cd pgremlin-playground
git remote add upstream https://github.com/Pushkal-Gupta/pgremlin-playground
uv sync
```

## Run the tests and linters

```sh
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

All three must pass before you open a pull request. The GitHub Actions workflow runs the
same commands, but only when started by hand, so run them locally.

## How to work on an issue

1. Pick one of the
   [open good first issues](https://github.com/Pushkal-Gupta/pgremlin-playground/issues?q=is%3Aopen+label%3A%22good+first+issue%22)
   and comment on it to say you are taking it. If someone has already claimed it, or a
   pull request for it is open, pick another one.
2. Make a branch from an up-to-date `main`, for example `git switch -c fix-open-range`.
3. Write the test first. Add it to the test file for the module (`tests/test_ranges.py`
   for `src/unitext/ranges.py`, and so on), run `uv run pytest`, and watch it fail.
4. Fix the code in `src/unitext/` until the test passes, then run all three commands.
5. Open a pull request against `main` here. Put `Closes #N` in the description and fill
   in the checklist.

Keep each pull request to one issue: no unrelated renames, reformatting or extra fixes.
A small change is easier to review and quicker to merge.

## Commit email

GitHub credits a commit to you only when its email belongs to your account. If you do not
want to publish your own address, use the noreply address shown at
<https://github.com/settings/emails>:

```sh
git config user.email "<id>+<username>@users.noreply.github.com"
```

## Trying pgremlin here

pgremlin is the bot of [PGoblin](https://pgremlin.com). It reads an issue, writes a test
that fails, fixes the code, and opens a draft pull request in your own fork, never here.

```sh
curl -fsSL https://pgremlin.com/install.sh | sh
mkdir -p ~/.config/pgoblin/policy
cp pgoblin/playground.toml ~/.config/pgoblin/policy/
goblin init
goblin app-create
goblin fix Pushkal-Gupta/pgremlin-playground#N
```

`goblin app-create` makes your own bot, which can write only to your forks. `goblin init`
looks for your clone under `~/Desktop`; pass `--scan <folder>` if it is elsewhere. The
[README](README.md) walks through each step. pgremlin leaves claimed issues alone, so
claim the issue in a comment before you start, as a person would. If you then want the
change merged here, open the pull request yourself and disclose the AI use.

## AI use and conduct

AI-assisted contributions are welcome; [AGENTS.md](AGENTS.md) has the policy. Everyone
taking part follows the [code of conduct](CODE_OF_CONDUCT.md). Report security problems
as [SECURITY.md](SECURITY.md) describes.
