# pgremlin-playground

[![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)

A safe place to make a first contribution, by hand or with pgremlin, the PGoblin bot
([pgremlin.com](https://pgremlin.com)). The repository holds `unitext`, a small
MIT-licensed Python library with no dependencies: durations such as `1h30m`, byte sizes
such as `1.5 MiB`, number ranges such as `1-3,5`, URL slugs and a few string helpers. Its
open issues labelled `good first issue` are real bugs, planted on purpose, each small
enough for a first run and each reproducible from the issue text. Nothing here is anyone's
production code, so a change that goes wrong costs nothing.

## First run, in one block

Fork this repository on GitHub first, then replace `<you>` with your GitHub login and `N`
with the number of an open, unclaimed issue:

```sh
curl -fsSL https://pgremlin.com/install.sh | sh
git clone https://github.com/<you>/pgremlin-playground ~/Desktop/pgremlin-playground
cd ~/Desktop/pgremlin-playground
git remote add upstream https://github.com/Pushkal-Gupta/pgremlin-playground
git fetch upstream
mkdir -p ~/.config/pgoblin/policy
cp pgoblin/playground.toml ~/.config/pgoblin/policy/
goblin init
goblin doctor
goblin app-create
goblin app-install
goblin fix Pushkal-Gupta/pgremlin-playground#N --remote upstream
```

The GitHub App that `goblin app-create` makes is yours, on your account, and `goblin
app-install` puts it only on your forks. When the run passes and you confirm you have read
and reviewed the change, your App opens the pull request as a draft in your fork, never in
this repository. The policy pack copied above ships with this repository; for a project
that has none, `goblin learn owner/name` drafts one. The steps are explained one by one
under [Try pgremlin here](#try-pgremlin-here).

It is also where the owner of PGoblin, Pushkal Gupta, keeps public evidence of what the
bot does: the drafts it opens in forks of this repository show up on the issues they
mention.

## Quick start

You need Python 3.12 or later and [uv](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/Pushkal-Gupta/pgremlin-playground
cd pgremlin-playground
uv sync && uv run pytest
uv run ruff check .
uv run ruff format --check .
```

All three checks pass on `main`. The GitHub Actions workflow runs the same commands, but
only when started by hand from the Actions tab, so run them locally.

## Project layout

```
src/unitext/          the library, one module per topic
  durations.py        parse and format durations such as 1h30m
  sizes.py            parse and format byte sizes such as 1.5 MiB
  ranges.py           number ranges such as 1-3,5
  slug.py             URL slugs
  text.py             small string helpers
tests/                one test file per module (tests/test_<module>.py)
pgoblin/playground.toml   the policy pack for trying pgremlin here
```

## Try pgremlin here

pgremlin works an issue from its text to a tested change, and your own bot opens the pull
request as a draft in your fork, never here. First install PGoblin:

```sh
curl -fsSL https://pgremlin.com/install.sh | sh
```

1. Fork this repository on GitHub, then clone your fork next to your other projects and
   point an `upstream` remote at this one:

   ```sh
   git clone https://github.com/<you>/pgremlin-playground ~/Desktop/pgremlin-playground
   cd ~/Desktop/pgremlin-playground
   git remote add upstream https://github.com/Pushkal-Gupta/pgremlin-playground
   git fetch upstream
   ```

2. Copy the policy pack in `pgoblin/playground.toml` to where PGoblin reads your own packs.
   It tells PGoblin how to set up, test and lint this project:

   ```sh
   mkdir -p ~/.config/pgoblin/policy
   cp pgoblin/playground.toml ~/.config/pgoblin/policy/
   ```

3. Set up PGoblin. `goblin init` writes `goblin.toml` and finds the clone through its
   `upstream` remote (it looks under `~/Desktop`; pass `--scan <folder>` if your clone is
   elsewhere); `goblin doctor` checks the sandbox, the tools and your sign-ins;
   `goblin app-create` makes your own bot, a GitHub App on your account, and
   `goblin app-install` installs it on your forks only:

   ```sh
   goblin init
   goblin doctor
   goblin app-create
   goblin app-install
   ```

4. Pick an open issue and run:

   ```sh
   goblin fix Pushkal-Gupta/pgremlin-playground#N --remote upstream
   ```

   `--remote upstream` bases the run on this repository's `main`, not your fork's.

   The run reads the issue, writes a test that fails on `main`, fixes the code, and runs
   the checks and a blind review. When it passes, `goblin fix` asks you to confirm you
   have read and reviewed the change; this repository welcomes AI help on conditions
   (disclosure), so it asks here. If you say no, confirm later with `goblin consent ack
   Pushkal-Gupta/pgremlin-playground#N` and open the draft with the `goblin draft` line it
   prints. Once you confirm, your bot opens the pull request as a draft in your fork, never
   here, and GitHub shows a "mentioned this" line on the issue. Projects that welcome AI
   help with no conditions, and your own repositories, skip the confirmation.
   Approving and opening the draft can be separate steps: with `auto_draft = false` under
   `[publish]` in `goblin.toml`, nothing reaches your fork until you approve the bundle on
   your machine with `goblin approve` and open the draft with `goblin stage`.

Do not let a bot submit fixes here: the bot's drafts stay in your fork. If you then want
the change merged here, open the pull request from your fork yourself, as a person, and
disclose the AI use.

## Fixing an issue yourself

Human contributions are welcome too, with or without pgremlin: pull requests #6 and #7,
fixes made by hand by a contributor, were merged. To work on an issue:

1. Pick one of the
   [open good first issues](https://github.com/Pushkal-Gupta/pgremlin-playground/issues?q=is%3Aopen+label%3A%22good+first+issue%22)
   and comment on it to say you are taking it, so nobody else starts the same one.
2. Fix it in your fork, add a test that fails before your change and passes after, and
   open a pull request here that says `Closes #N`.

pgremlin reads the same comments: before it starts, it checks whether someone has already
claimed the issue or opened a pull request for it, and leaves that issue alone. When an
issue is fixed, a new one takes its place over time, so there is always something to try.
[CONTRIBUTING.md](CONTRIBUTING.md) has the full workflow.

Want more? The Shapeshifter ports are ports of Python libraries proved by replaying calls
recorded from the original, and each has open good first issues for people:
[shapeshift-inflection](https://github.com/Pushkal-Gupta/shapeshift-inflection) (Rust),
[shapeshift-semver-ts](https://github.com/Pushkal-Gupta/shapeshift-semver-ts) (TypeScript)
and [shapeshift-humanize-go](https://github.com/Pushkal-Gupta/shapeshift-humanize-go) (Go).

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) has the setup and workflow, and everyone taking part
follows the [code of conduct](CODE_OF_CONDUCT.md).

**AI policy:** AI-assisted contributions are welcome with disclosure in the pull request;
see [AGENTS.md](AGENTS.md).

## Security

Please report a vulnerability privately, as [SECURITY.md](SECURITY.md) describes, not in a
public issue.

## Licence

MIT. See [LICENSE](LICENSE).

## About pgremlin

pgremlin is the bot of PGoblin, made by Pushkal Gupta: it works an issue from the issue
text to a tested draft in your own fork, and waits for a person to review it. Install it
and read more at [pgremlin.com](https://pgremlin.com).
