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
- A Turborepo typecheck that replays a cached pass after a dependency's source changed: give it a `transit` task (`"transit": { "dependsOn": ["^transit"] }` and `"typecheck": { "dependsOn": ["transit"] }`), or `^typecheck`, so a dependency's inputs reach the dependent's cache key; prove it with a planted type error in the dependency.
- Tests that leave temporary folders: one helper creates them under a single parent and removes them when each test ends (`onTestFinished(() => rm(dir, { recursive: true, force: true }))` in Vitest, `tmp_path` in pytest, a global setup that deletes its parent in teardown); count the entries in `$TMPDIR` before and after a run to prove zero left.

## Agents collide on one machine

- A machine-wide lock per gate step in the gate's own script (a `mkdir` lock under the user cache holding the owner's pid, taken over when that pid is gone), and the result cache rechecked after the wait, so a second agent reuses the first one's result instead of running it again.
- One named simulator reused across runs, erased only after a failed run left it in an unknown state; one emulator image in the default AVD home, reused while running and resumed from its quick boot snapshot (`-no-snapshot-save` once the snapshot exists, so stopping it writes nothing).
- A repo script for each device a suite needs, named in the instruction file, because agents without one build a fresh image in their scratchpad every session.

## Scoped commands by ecosystem

| Stack | One file or target | What the change reaches |
|---|---|---|
| Vitest | `vitest run <file>` | `vitest related <changed files> --run` |
| Jest | `jest <file>` | `jest --findRelatedTests <changed files>` |
| Turborepo | `turbo run test --filter=<pkg>` | `turbo run test --affected` (the branch and the working tree, against the merge base; a `...[origin/main]` filter also picks whatever a stale local `origin/main` differs by) |
| Nx | `nx test <project>` | `nx affected -t test` |
| pnpm workspace | `pnpm --filter <pkg> test` | `pnpm --filter "...[$(git merge-base origin/main HEAD)]" test` |
| pytest | `pytest <file>::<test>` | `pytest --lf` after a failure; `pytest-testmon` when installed |
| Go | `go test ./<pkg>/ -run <Name>` | `go test $(go list ./... \| grep <area>)` |
| Cargo | `cargo test -p <crate> <name>` | the crates the diff touches, `-p` each |
| SwiftPM | `swift test --filter <Target or Suite>` | the test targets of the changed modules |
| Xcode | `-only-testing:<Target>/<Class>` with `test-without-building` after one `build-for-testing` | same |
| Gradle | `./gradlew :<module>:test --tests '<Class>'` | the changed modules' `test` tasks |
| Node test runner | `node --test <file>` | the files the change reaches |
| Playwright | `playwright test <spec> -g <title>` | the specs mapped to the changed routes |

## CI does more than the change needs

- Replay proposed filters against recent diffs, including shared inputs. Keep required checks reporting and run the full selection on uncertainty.
- Cancel superseded PR work only within the same workflow and PR. Keep releases and useful runs that a skipped successor cannot replace.
- Compare cold execution with restore, work and save together. Include every input that can invalidate a result in its key and test that changing it forces a miss.
- Compare the last required finish and total runner seconds before splitting a lane. Count setup on every shard.
- Match native architecture, event trust, credentials, service requirements and available capacity before changing a route. Test an untrusted event with no privileged access and preserve signing and publication boundaries.
- Inspect pinned tools and action caches on a clean image before installing again. Prove an offline hit and a safe miss. Share a credential free recipe only when repeated savings exceed extra startup, refresh and storage costs across the affected repositories.
- Prefer existing events or scheduler probes over holding an idle worker for external readiness. Keep the original gate pending, reject stale attempts and run the real consumer test before promotion.
- Pushes batched: fixes commit locally while a run is in flight and push once it settles, because each push restarts every check and review bot.

## A habit no rule covers

Add one line to the repository's instruction file, or to the global instructions when it recurs across repositories:

- Run a slow command once with its whole output in a scratchpad file and grep the file, never rerun it to see more.
- Wait on a condition (an until loop on a file, port, status, or log line), never `sleep N`.
- Wait on CI, a deploy, or a long build in the background and keep working.
- Run independent checks together.
