# Foundation contract

What must hold for each pillar, and the check that proves it. [fixes.md](fixes.md) has the recipes.

## Boundary plane

### B1. Each kind of boundary has one type that decides how it fails

- There are five: a call to something outside, work in the background, stored state, the identity of a device, file or caller, and what a person is shown meanwhile. Each goes through one type that cannot be used without the decision: a deadline and a size limit, the longest silence and an owner, a version, a unique part, all five states of a view. A place that decides for itself is a gap even when its answer is right, because the next one is written without it.
- The rules, their cases, and a library for Rust and TypeScript are in <https://github.com/okisdev/foundation>. Read its README and `standard/` at the latest tag, and depend on the library at that tag instead of copying code out of it. Look the tag up, and never guess one. When there is none or it cannot be fetched, write one module per boundary in the app by the rule above, with a lint that rejects a raw connection, process, or file write elsewhere, and tell the owner.
- The library has a part and an example for each kind of app: a Rust daemon, a TypeScript service, an Electron window, a phone with Expo. A new app starts from the example of its kind. An app with several processes or devices takes the part of each, so that a call from a window to its app has a deadline like any other.
- What a person sees of another process is followed by asking for the newest value, never pushed as an event, because a window that is still loading and a phone that was asleep miss events.
- An app in another language keeps one module per boundary and runs the cases in `standard/*.json` against it, as "Add a language" in that README describes.
- The lint, the library's or the app's own, is on in the check entry. A raw call left on purpose carries its reason beside it.
- What the app needs and the library lacks is reported to the owner as a change to the library, because a second copy beside it ends the guarantee.
- Check: add a connection without a deadline and a file write that is not atomic to a feature file, and the check entry fails on both and names the type to use.

## Development plane

### D1. One check entry, scoped to the change

- One command derives what to run from the changed files or a base ref, prints its plan, and refuses a plan over a time budget unless narrowed. The full gate runs once before a commit, PR, or release, and in CI.
- A task runner whose filter and cache already scope the work (Turborepo, Nx, Bazel) holds this pillar once the instruction file names the filtered command. A budget gate built beside it is a second system.
- A whole gate that takes under about a minute warm is its own scoped check. Name it once, and add no plan, budget, or cache.

### D2. Results cached by content, reused by release

- Each lane records a key over exactly the inputs it reads, including tool versions, native artifacts, and the patches that produce them, because a build target that only checks for the built file never rebuilds when a patch changes. A release reuses the record for the commit it ships. The store has a cap and evicts its oldest entries.
- The record is written atomically, only after a pass, and only when the tree did not move during the run. The runner's own tests never write the real tree's record.
- Mark this `n/a` when no lane takes more than about a minute and no CI run or release would reuse a record, because keeping a cache then costs more than rerunning.
- Check: run the gate twice on an unchanged tree, and the second run is all cached. Then plant a failure in a source file the lane reads, not only in a test, and another in a dependency package, and confirm that the cached run fails each time. Leave a step uncached when its cache replays a pass over the planted failure.

### D3. One heavy step at a time per machine, and no fixed waits

- A heavy step (a full lane, a UI suite, an archive, a device boot) that drives a shared device or daemon, or that was seen running concurrently, takes a machine-wide lock. A second caller waits, then rechecks the cache and reuses the holder's result.
- A build tool that locks its own folder (cargo, SwiftPM, Gradle) already serializes, and its gap is reuse, not a lock. `pod install` does not: concurrent runs collide on the shared React Native cache.
- Every wait is on a condition with a bound, never `sleep N`.
- Check: start the same step twice at once. The second prints that it waits and ends cached.

### D4. Devices and build state reused

- A repo script per device reuses one named simulator or emulator, and creates it only when it is missing.
- Builds use the default DerivedData, `.build`, and package caches, never a scratch path. Electron end to end runs reuse the unpacked build, and package only for a release.
- A daemon or VM that the product's own tests and benchmarks restart is a shared device too: one lease, restarted only by the run that needs a fresh one.
- Check: a second run of the device script reports reuse. An interrupted run (send it SIGINT a few seconds in) leaves no orphaned helper and no temporary folder, because agents' shell timeouts interrupt long gates often.

### D5. A repo tool for every recurring manual task

- Every task an instruction asks agents to repeat (a screenshot of a page, a preview with sample data, seeding a database, signing in a test account) has a script, named in the instruction file, that waits on the real condition and restores what it changed. Local setup keeps live services out of its default, and covers database initialization and upgrade.
- Check: the exercise in SKILL.md step 6, and transcripts that show no scratch script reimplementing one of these tasks.

### D6. CI does only what the change needs

- The rules, and shared GitHub workflows that check and release an app, are in <https://github.com/okisdev/foundation> (`standard/ci.md` and the README section on checking and releasing). A repository on GitHub calls them at the commit of the latest tag and gives them its own commands. It writes a job of its own only for what they cannot do, and the whole workflow when there is no tag.
- Docs-only changes skip heavy work only where a replay shows a real saving, every required check still reports, and docs do not feed the job.
- A cache stays only when restore, execution, and save together beat a cold run, and a fresh checkout's timestamps do not invalidate it. Releases take no untrusted cache.
- A fork cannot obtain signing access or write a trusted cache.
- Actions are pinned to commits, and scheduled work runs only as often as its result is read.
- Check: the exercise in SKILL.md step 6.

### D7. Release is one command that refuses unsafe states

- One command refuses a dirty tree, an unpushed head, or a version not above the published one. It verifies the commit it ships, by D2's record or by running the gate, times each phase, and runs long external waits (store processing) in the background with a status command.
- Read the platform's deployments list first, so that the guard matches how deploys happen, from a laptop or from CI after a merge.
- A flow outside the repository counts when its refusals are mechanical and the instruction file names the command that has them. `pnpm publish` with a `prepublishOnly` check refuses a dirty, unpushed, or off-branch tree; `npm publish` and `--no-git-checks` skip those refusals.
- The end to end tests run against the packaged artifact that will be uploaded, in every configuration the product supports, and the upload waits for them. A test that skipped itself counts as failed there, because a build folder and a green skip both hide what a person will download.
- Check: the refusals fire, and a missing artifact and a wrong digest each block promotion, because an accepted upload is not yet retrievable content or a working consumer.

### D8. The instruction file points at mechanisms

- It lists the scoped command per change, the gate before commit, the device and task scripts, and the release command. Each rule a check enforces is a one-line pointer to that check.
- Check: every command the file names runs, and none orders a whole gate per change.

## Runtime plane

### R1. Resource budgets per state, measured

- The product has a written budget per state (idle in the background, idle in front, its main task) for disk bytes written per hour, memory footprint, CPU, and wakeups per second, rechecked with `usage.py` before each release.
- Defaults until the product sets its own: idle under 10 MB written per hour, under 1 percent CPU, and under 5 wakeups per second; a main task's writes proportional to what the person saved.
- A task with no natural size (a terminal streaming agents, a sync engine, a player) is budgeted per unit of work it handles (per streamed megabyte, per synced item, per hour played) or against a reference product doing the same work, never left unjudged.
- A product that runs a VM or a long-lived helper cannot meet the idle defaults while the guest runs. Budget the paused state, the time to reach it once idle, and the running state against a reference product.
- A library is budgeted in bytes per entry point and heap retained in a consumer after idle.

### R2. Storage writes are batched and bounded

- Writes are coalesced, never one per keystroke, tick, or message, and every store (a cache, a log, a database, a disk image) has a cap.
- Check: R1's write rate under the main task stays proportional to the data, and a test or a startup check asserts the caps.

### R3. Background work is earned

- Nothing polls where the platform delivers a notification, work pauses when the window is hidden or the device is on battery saver, and a helper or VM stops when nothing needs it.
- Check: R1's idle wakeups and CPU.

### R4. Stored data is versioned and migrated

- Every stored format, cache formats and sync payloads included, carries a version, and each change ships a migration.
- For a service, additive migrations ship before the code that uses them, and destructive ones only after every reader and writer of the old form has retired.
- A native core and its shells version their bindings and shared formats together.
- Check: a migration test fed with a fixture written by the previous release, and a run of each supported mix of core and shell versions.

### R5. Runtime diagnostics and support exports

- One crash and error reporter with a versioned event schema serves all platforms. A fresh opaque operation ID passes through the UI, core, helpers, and service calls, so that support can join related events without a device or account identifier.
- Before any log, queue, breadcrumb, crash attachment, or disk write, the event is projected onto an allowlist of typed, bounded values. Unknown fields are dropped, raw exceptions map to safe codes, and secrets, headers, URL queries, paths, user content, and personal identifiers are excluded even inside allowed fields.
- Writes are batched off the UI thread, repeats are coalesced, queues are capped by bytes, and local files rotate by age and total bytes. The app stays usable when storage fails, and does not recursively log that failure.
- Each platform has a discoverable action to review the sanitized contents, save a readable report offline, and cancel. It explains an empty result and removes temporary copies. Sharing needs a separate explicit choice. A headless product uses a command, and a library leaves support UI to its host and tests its event boundary.
- Check: the exercise in SKILL.md step 6, on each platform.
