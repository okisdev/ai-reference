# Fixes by source

Looked up from SKILL.md step 6. Each fix lands where the cost recurs, so the next agent inherits it without being told.

## An instruction orders the whole gate per change

Rewrite the line into two: the scoped command for each change while iterating, and the whole gate once before a commit, PR, or release (or left to CI). Keep the gate's contents; move only its trigger.

- Before: `` `swift test`: gates every change under `Sources` or `Tests`. ``
- After: `` `swift test --filter <Suite>`: runs the suites a change reaches while iterating; `swift test` runs every suite once before a commit or ending the change. ``

A rule that orders a full run after every delegated package becomes a scoped acceptance per package plus one full run after the wave. A skill step that reruns the full verification at each phase runs it once against the head that ships.

## The tool cannot do less

- A test entry that always globs every file: make it take file arguments and fall back to the glob only without them (`const files = args.filter((a) => !a.startsWith("-")); [...(files.length ? [] : ["tests/*.test.mjs"]), ...args]`).
- A repository with many suites: one check entry that derives what to run from the diff (`check --files <paths>` or `BASE=<ref>`), prints its plan, and refuses a plan over a time budget unless narrowed; the budget is what keeps the next rule from regrowing the full run.
- Serial independent steps: run them in parallel in the script, unless the tool forbids concurrent runs (a package manager that installs before each run).
- Repeated builds of unchanged inputs: a content hash or the task runner's cache, and a record of the commit that last passed so a release reuses it.

## Scoped commands by ecosystem

| Stack | One file or target | What the change reaches |
|---|---|---|
| Vitest | `vitest run <file>` | `vitest related <changed files> --run` |
| Jest | `jest <file>` | `jest --findRelatedTests <changed files>` |
| Turborepo | `turbo run test --filter=<pkg>` | `turbo run test --filter='...[origin/main]'` |
| Nx | `nx test <project>` | `nx affected -t test` |
| pnpm workspace | `pnpm --filter <pkg> test` | `pnpm --filter '...[origin/main]' test` |
| pytest | `pytest <file>::<test>` | `pytest --lf` after a failure; `pytest-testmon` when installed |
| Go | `go test ./<pkg>/ -run <Name>` | `go test $(go list ./... \| grep <area>)` |
| Cargo | `cargo test -p <crate> <name>` | the crates the diff touches, `-p` each |
| SwiftPM | `swift test --filter <Target or Suite>` | the test targets of the changed modules |
| Xcode | `-only-testing:<Target>/<Class>` with `test-without-building` after one `build-for-testing` | same |
| Gradle | `./gradlew :<module>:test --tests '<Class>'` | the changed modules' `test` tasks |
| Node test runner | `node --test <file>` | the files the change reaches |
| Playwright | `playwright test <spec> -g <title>` | the specs mapped to the changed routes |

## CI does more than the change needs

- `paths` or `paths-ignore` filters per workflow, or a changed-files job that gates the heavy lanes.
- `concurrency: { group: ${{ github.workflow }}-${{ github.ref }}, cancel-in-progress: true }` on PR workflows.
- Dependency and build caches keyed on the lockfile.
- Independent lanes as parallel jobs, the slowest lane split by shard.
- Pushes batched: fixes commit locally while a run is in flight and push once it settles, because each push restarts every check and review bot.

## A habit no rule covers

Add one line to the repository's instruction file, or to the global instructions when it recurs across repositories:

- Run a slow command once with its whole output in a scratchpad file and grep the file, never rerun it to see more.
- Wait on a condition (an until loop on a file, port, status, or log line), never `sleep N`.
- Wait on CI, a deploy, or a long build in the background and keep working.
- Run independent checks together.
