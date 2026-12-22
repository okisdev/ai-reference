# Fixes by source

Each fix lands where the cost recurs, so that the next agent inherits it without being told.

## An instruction orders the whole gate per change

Split the line in two: the scoped command for each change while iterating, and the whole gate once before a commit, PR, or release (or in CI). Keep the gate's contents and move only its trigger.

- Before: `` `swift test`: gates every change under `Sources` or `Tests`. ``
- After: `` `swift test --filter <Suite>`: runs the suites a change reaches while iterating; `swift test` runs every suite once before a commit or ending the change. ``

## The tool cannot do less

- A test entry that always globs every file: make it take file arguments, and fall back to the glob only without them.
- A repository with many suites: add one check entry that derives what to run from the diff (`check --files <paths>` or `BASE=<ref>`), prints its plan, and refuses a plan over a time budget unless narrowed. The budget keeps the next rule from growing the full run back.
- Repeated runs on unchanged inputs: use the task runner's cache or a content hash per lane, stamped under the git directory, so that a release reuses the record of the commit it ships.
- A Turborepo typecheck that replays a cached pass after a dependency's source changed: give it a `transit` task (`"transit": { "dependsOn": ["^transit"] }` and `"typecheck": { "dependsOn": ["transit"] }`), or `^typecheck`, so that a dependency's inputs reach the dependent's cache key. Prove it with a planted type error in the dependency.
- Tests that leave temporary folders: have one helper create them under a single parent and remove them when each test ends. Count the entries in `$TMPDIR` before and after a run to prove that none are left.

## Agents collide on one machine

- Take a machine-wide lock per gate step in the gate's own script, and recheck the result cache after the wait, so that a second agent reuses the first one's result. A `mkdir` lock under the user cache holds the owner's pid, is taken over when that pid is gone or a pidless lock is older than a minute, and is released on exit.
- Reuse one named simulator, erased only after a failed run left it in an unknown state; a passing run leaves a marker so that the next one skips the erase.
- Reuse one emulator image in the default AVD home, resumed from its quick boot snapshot with `-no-snapshot-save`, so that stopping it writes nothing.
- Add a repo script for each device a suite needs and name it in the instruction file, because agents without one build a fresh image in their scratch folder every session.

## Scoped commands with a trap

- Turborepo: `turbo run test --affected` compares the branch and the working tree with the merge base. A `...[origin/main]` filter also picks whatever a stale local `origin/main` differs by.
- pnpm workspace: `pnpm --filter "...[$(git merge-base origin/main HEAD)]" test`, for the same reason.
- Vitest: `vitest related <changed files> --run`, because it otherwise stays in watch mode.
- Xcode: run `build-for-testing` once, then `test-without-building` with `-only-testing:<Target>/<Class>`.

## CI does more than the change needs

- Replay a proposed filter against recent diffs, shared inputs included. Keep required checks reporting, and run the full selection when the reach is uncertain.
- Cancel superseded PR work only within the same workflow and PR. Keep releases, and keep a useful run that a skipped successor cannot replace.
- Keep a cache only when restore, work, and save together beat a cold run.
- Split a lane only when the last required finish moves enough to pay for setup on every shard.
- Before moving a job to another runner, match native architecture, event trust, credentials, and capacity. Test an untrusted event with no privileged access.
- Batch pushes: commit fixes locally while a run is in flight and push once it settles, because each push restarts every check and review bot.

## A habit no rule covers

Add one line to the repository's instruction file, or to the global instructions when the habit recurs across repositories:

- Run a slow command once with its whole output in a scratchpad file and grep that file, never rerun it to see more.
- Wait on a condition (an until loop on a file, port, status, or log line), never `sleep N`.
- Wait on CI, a deploy, or a long build in the background and keep working.
- Run independent checks together.
