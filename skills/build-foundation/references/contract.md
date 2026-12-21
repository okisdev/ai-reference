# Foundation contract

Looked up from SKILL.md steps 4 to 6. Each pillar states what must hold, the failure it prevents, the check that keeps it true without anyone remembering it, and the shape that has held in practice. A pillar that does not apply to the repository (no devices, no CI, no users yet) is marked `n/a` with the reason, never skipped silently.

## Development plane: what building, checking, and shipping cost the machine and the people waiting

### D1. One check entry, scoped to the change

- Holds: one command (`make check`, `pnpm check`, a script) derives what to run from the changed files or a base ref, prints its plan, and refuses a plan over a time budget unless narrowed; the full gate runs once before a commit, PR, or release, and in CI.
- Prevents: every edit paying for the whole suite, multiplied by every agent and every edit.
- Check: the entry's own budget gate; the instruction file names the scoped command per change and the gate before commit.
- Shape: `check --files <paths>` or `BASE=<ref>`, a `--plan` that prints the lanes without running them, a budget in seconds that fails with the estimate; per ecosystem scoped commands are in [fixes.md](fixes.md). A task runner whose filter and cache already scope the work (Turborepo, Nx, Bazel) holds this pillar once the instruction file names the filtered command; a budget gate built beside it is a second system. A whole gate that takes under about a minute warm is its own scoped check: name it once and add no plan, budget, or cache.

### D2. Results cached by content, reused by release

- Holds: each lane records a key over exactly the inputs it reads (its paths' tree hashes, native artifact hashes and the patches that produce them, tool versions); a lane whose key matches is skipped; a release reuses the record for the commit it ships; the store itself has a cap and evicts its oldest entries (seen: a result store that met every other clause grew 40 MB a day).
- Prevents: the same lane rerun on an unchanged tree, and a release that verifies again what was verified an hour ago.
- When: lanes that take more than about a minute, or a record a CI run or a release would reuse; below that, mark it `n/a`, because keeping a cache costs more than rerunning. Transcripts give the evidence: full runs with no edit since the previous full run are what a cache saves.
- Check: run the gate twice on an unchanged tree; the second run is all cached. Then plant a failure in a source file the lane reads (not only in a test) and confirm the cached run fails; a task runner's cache that replays a pass over it does not track that tool's inputs, so that step stays uncached (seen: a task cache replayed a passing typecheck over a planted type error while caching tests correctly). A failing run records nothing, and the runner's own tests never write the real tree's record (seen: a runner's test, run with the repository as its working folder, recorded a pass for a tree whose suite had 8 failures).
- Shape: a stamp per lane under the git directory, written atomically only when the tree did not move during the run, read by the release before it decides to verify.

### D3. One heavy step at a time per machine, and no fixed waits

- Holds: each heavy step (a full lane, a UI suite, an archive, a device boot) takes a machine-wide lock; a second caller waits, then rechecks the cache and reuses the holder's result. Every wait is on a condition with a bound, never `sleep N`.
- Prevents: several agents running the same gate at once, each multiplying load and disk writes, and waits that are either too short (flaky) or too long (slow).
- Check: start the same step twice at once; the second prints that it waits and ends cached.
- Shape: a `mkdir` lock under the user cache holding the owner's pid, taken over when that pid is gone or a pidless lock is older than a minute, released on exit.
- When: where a step drives a shared device or daemon, or where concurrent runs were measured; a build tool that locks its own folder (cargo, SwiftPM, Gradle) already serializes, and its gap is reuse, not a lock. A concurrency rule that only prose holds ("run these commands one at a time") is a gap: turn it into a setting or a check that fails fast where the tool offers one, and otherwise report it.

### D4. Devices and build state reused

- Holds: one named simulator, erased only after a run that failed left it unknown; one emulator image in the default AVD home, reused while running and resumed from its quick boot snapshot without saving it again; default DerivedData, `.build`, and package caches, never a scratch path; a repo script per device a suite needs. A daemon or VM that the product's own tests and benchmarks restart is a shared device too: one lease, reused, restarted only by the run that needs a fresh one. Tests remove every temporary folder they create, and build output another repository links to (a `dist`, a framework) is never deleted by a pass that did not create it (seen: a test suite left 16 folders per run, 2,108 in all; a pass deleted a library's `dist` and broke the app linking to it).
- Prevents: gigabytes rewritten per run by an erase, a cold boot, a new image, or a cold build, which wears the disk and slows everything else on the machine.
- Check: `audit.py` finds routine erases, `-no-snapshot`, per-run image creation, throwaway build paths, and scripts that change machine-wide state or kill by name; a second run of the device script reports reuse; an interrupted run (send it SIGINT a few seconds in) leaves no orphaned helper and no temporary root, because agents' shell timeouts interrupt long gates often (seen: an interrupted test run left a helper polling forever with no parent).
- Shape: a script that prints the device id, creating the device only when missing; a marker that a passing run leaves so the next run skips the erase.

### D5. A repo tool for every recurring manual task

- Holds: every task an instruction asks agents to repeat (a screenshot of a page, a preview with sample data, seeding a database, signing in a test account) has a script in the repository, named in the instruction file.
- Prevents: each session writing its own scratch script with guessed sleeps and leftover state, then repeating it next session.
- Check: transcripts show no scratch script reimplementing what an instruction demands; the instruction names the script.
- Exercise the supported bootstrap from an isolated profile using pinned tools and existing caches. Check dependency installation, configuration discovery, database initialization and upgrade, an isolated test identity and a reproducible fixture. Keep live services out of the local default.
- Remove one required value in the fixture. Require an actionable error naming the setting and setup entry without logging its value. Restore it and repeat setup without erasing edits or duplicating seed records.
- Reproduce one reported problem with synthetic inputs, trace one route or worker independently and run the smallest related test. Compare local and deployed bindings, engine behavior and service substitutes. Keep parity checks explicit for differences that a local pass cannot prove.
- Shape: one script per task that takes the target as an argument, waits on the real condition (a window drawn, a port open), and restores what it changed.

### D6. CI does only what the change needs

- Holds: docs-only changes skip heavy work where replay shows a real saving, all required checks still report and docs do not feed the job. Cancel superseded PR work where the successor replaces it. Limit installs to the packages a job uses. Keep caches only when restore, execution and save together beat a cold run. Exclude untrusted caches from releases and check for timestamp invalidation on fresh checkouts. Parallelize or shard when the measured wait justifies the repeated setup and runner use. Pin actions to commits, schedule work only as often as its result is read and check recent runs for failures before the gate starts.
- Prevents: runner minutes and wall time spent on runs nobody reads, and a PR waiting on a full install it does not need.
- Check: `audit.py` reports workflows without concurrency, path filters, caches, or commit pins; step timings from `gh run view` show where a job's time goes.
- Verify a cold native runner, the pinned tool versions and a cache miss. Check that a fork cannot obtain signing access or write a trusted cache. Keep approved publishing identities on compatible runners.
- Check that a cancelled or superseded job releases reservations and that a capacity or budget hold leaves the required result pending. Treat unknown or unsupported labels as a routing failure.

### D7. Release is one command that refuses unsafe states

- Holds: one release command refuses a dirty tree, an unpushed head, or a version not above the published one; verifies the commit it ships, by D2's record or by running the gate, because a release that verifies nothing ships whatever the last edit broke; times each phase; runs long external waits (store processing) in the background with a status command.
- Prevents: releases rebuilt from an unreproducible tree, reverified needlessly, or blocking a session for an hour of store processing.
- Shape: read the deploy records first (the platform's deployments list shows each deploy's source and time), so a guard matches how deploys actually happen, from a laptop or from CI after a merge.
- Require the release command to distinguish accepted uploads from retrievable content and a working consumer. Test a missing artifact and a wrong digest before trusting promotion.
- Check: the command's own refusals; its phase timestamps in the log. A release flow outside the repository (a tag and a release skill, or a package manager's publish) counts when its refusals are mechanical and the instruction file names the command that has them (`pnpm publish` refuses a dirty, unpushed, or off-branch tree; `npm publish` and `--no-git-checks` skip those refusals).

### D8. The instruction file points at mechanisms

- Holds: the repository's instruction file lists the scoped command per change, the gate before commit, the device and task scripts, and the release command; each rule a check enforces is a one-line pointer to that check.
- Prevents: agents following stale prose, or inventing their own procedure where the repository has one.
- Check: every command the file names runs; `audit.py` finds no instruction that orders a whole gate per change.

## Runtime plane: what the product costs the people who run it

### R1. Resource budgets per state, measured

- Holds: the product has a written budget per state (idle in the background, idle in front, its main task) for disk bytes written per hour, memory footprint, CPU, and wakeups per second, measured on a real build with `usage.py` and rechecked before each release.
- Prevents: a product that wears out its users' disks, drains batteries, or holds gigabytes of memory while doing nothing (seen: a VM helper holding 10.9 GB and waking 421 times a second while its app sat idle).
- Check: `usage.py <app> --minutes 10` in each state, compared with the budget; a release that exceeds it is a finding.
- A hosted service has no local process to sample: read the telemetry destination the product already sends to (Workers analytics through the platform CLI, the host's metrics, a log or tracing service) for CPU and memory per request and cold starts, and mark R1 `partial` when that destination needs a sign-in the pass cannot make.
- Defaults until the product sets its own: idle under 10 MB written per hour, under 1 percent CPU, and under 5 wakeups per second; a main task's writes proportional to what the person saved.
- A task with no natural size (a terminal streaming agents, a sync engine, a player) is budgeted per unit of work it handles (per streamed megabyte, per synced item, per hour played) or against a reference product doing the same work, never left unjudged.
- A product that runs a VM or a long-lived helper cannot meet idle defaults while the guest runs; budget the paused or stopped state, the time to reach it once idle, and the running state against a reference product.
- A library's budgets are bytes per entry point and heap retained in a consumer after idle; the consuming app owns the rest.

### R2. Storage writes are batched and bounded

- Holds: writes are coalesced (a debounce or a transaction per batch, never a write per keystroke, tick, or message); a database runs in WAL mode with checkpoints it controls; caches have a size cap and eviction; logs rotate with a cap; disk images and stores have a ceiling and compaction.
- Prevents: write amplification that multiplies a tiny change into megabytes, and stores that grow until the disk fills.
- Check: R1's write rate under the main task stays proportional to the data; a test or a startup check asserts the caps.

### R3. Background work is earned

- Holds: no polling where the platform delivers a notification (file events, push, reachability); timers coalesced with tolerance; work pauses when the window is hidden or the device is on battery saver; a helper or VM stops when nothing needs it.
- Prevents: wakeups and CPU that cost battery and heat with nothing on screen.
- Check: R1's idle wakeups and CPU.

### R4. Stored data is versioned and migrated

- Holds: every stored format (a database schema, a settings file, a cache format, a sync payload) carries a version, and each change ships a migration tested against the previous release's data.
- Prevents: users losing data, or the app failing to start, after an update.
- Check: a migration test fed with a fixture written by the previous version.

### R5. Runtime diagnostics and support exports

- Extend one crash and error reporter with a versioned event schema shared by all platforms. Record UTC time, severity, component, stable event and error codes, platform and build. Carry a fresh opaque operation ID through the UI, core, helpers and service calls so support can join related events without a device or account identifier.
- Mark field privacy in the schema. Before any log, queue, breadcrumb, crash attachment or disk write, project onto an allowlist of typed, bounded values and redact sensitive parts. Drop unknown fields and map raw exceptions to safe codes. Exclude secrets, headers, URL queries, paths, user content and personal identifiers even inside allowed fields.
- Batch writes off the UI thread, cap queue bytes, coalesce repeats and rotate private local files by age and total bytes. Persist nothing per frame or keystroke. Keep the app usable when storage fails without recursively logging the failure.
- Give users a discoverable support action on each platform to review the scope and sanitized contents, save a readable local report offline and cancel. Require a separate explicit choice to share. Explain empty results and failed saves, offer retry and remove temporary copies on exit. Use the equivalent command for a headless product. A library leaves support UI to its host and tests its event boundary.
- Prove the route in an isolated build with delivery disabled and synthetic inputs. On each platform, trigger a harmless known fault such as opening a deliberately absent fixture from the UI. Confirm the reporter receives it, then use the product's support action, reopen the saved file independently, unpack if needed and read the event in context. Match build, code and operation ID across layers and reject stale, empty or opaque output.
- Plant distinct fake private markers in a nested field and in error text. Assert their absence at the first sink, in rotated files and in every exported member. Repeat offline, cancel and simulate an unwritable destination. Check truthful feedback, successful retry, no leftover partial file and no attempted transmission.
- Drive a repeat burst past the caps and advance the test clock through expiry. Assert eviction and compare idle and busy writes, memory, CPU and wakeups against R1 under equal workloads. Record each platform's build, action, observed result and remaining gaps without copying private payloads.
