# pgremlin-playground

A safe place to make your first run with pgremlin, the PGoblin bot
([pgremlin.com](https://pgremlin.com)). Nothing here is anyone's production code, so a
draft that goes wrong costs nothing.

The repository holds `unitext`, a small MIT-licensed Python library with no dependencies:
durations such as `1h30m`, byte sizes such as `1.5 MiB`, number ranges such as `1-3,5`,
URL slugs and a few string helpers. Its open issues labelled `good first issue` are real
bugs, each one small enough for a first run and each one reproducible from the issue text.

It is also where the owner of PGoblin keeps public evidence of what the bot does: the
drafts it opens in forks of this repository show up on the issues they mention.

## Try pgremlin here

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
   `upstream` remote; `goblin app-create` makes your own bot, which can write only to
   your forks:

   ```sh
   goblin init
   goblin app-create
   ```

4. Pick an open issue and run:

   ```sh
   goblin fix Pushkal-Gupta/pgremlin-playground#N
   ```

   The run reads the issue, writes a test that fails on `main`, fixes the code, and stops
   with a bundle for you to look at. Once you approve it, your bot opens the pull request
   as a draft in your fork, never here. GitHub then shows a "mentioned this" line on the
   issue.

## Fixing an issue yourself

People are welcome here too, with or without pgremlin. To work on an issue:

1. Comment on it to say you are taking it, so nobody else starts the same one.
2. Fix it in your fork, add a test that fails before your change and passes after, and
   open a pull request here that says `Closes #N`.

pgremlin reads the same comments: before it starts, it checks whether someone has already
claimed the issue or opened a pull request for it, and leaves that issue alone. When an
issue is fixed, a new one takes its place over time, so there is always something to try.

## Working on the library by hand

```sh
uv sync
uv run pytest
uv run ruff check .
```

The GitHub Actions workflow runs only when started by hand from the Actions tab.

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) has the setup and workflow, [AGENTS.md](AGENTS.md) the
instructions and AI policy for coding agents, [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) the
code of conduct, and [SECURITY.md](SECURITY.md) how to report a vulnerability.

## License

MIT. See [LICENSE](LICENSE).
