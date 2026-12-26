# Foundation contract

What must hold for each pillar, and the check that proves it. [fixes.md](fixes.md) has the recipes.

Sections: A1 shape; B1 boundaries; D1 scoped checks, D2 result cache, D3 machine lock, D4 device reuse, D5 repo tools, D6 CI, D7 release, D8 instructions; R1 budgets, R2 storage, R3 background work, R4 stored data, R5 diagnostics.

## Architecture plane

### A1. The shape is decided before the parts

- One short record names each process or service and why it is separate, the one owner of each kind of data, who asks whom across a boundary, and which way dependencies point between modules. It lives in the architecture doc the repository has, or in the instruction file.
- Start from one process and the fewest modules. Split off another only for a different lifetime, privilege, crash domain, platform, or scaling need, because each split adds a boundary that can fail.
- One process writes each kind of data. The others ask it and keep at most a copy they can throw away, because two writers disagree after the first crash.
- A process that owns a data folder takes an exclusive lock on it before opening anything inside, and binds its port or socket before its first write, because a second copy started by accident otherwise writes the same files before it notices the first.
- Domain code depends on neither the interface nor the platform. The build holds that direction, through separate crates, packages, or targets, or an import lint inside one.
- Check: an import against the direction fails the check entry, and a search for writes to each kind of data finds only its owner. A second copy of the process, started on the same folder, refuses and leaves every file as it was.

## Boundary plane

### B1. Each kind of boundary has one type that decides how it fails

- A boundary is where the app calls, runs, stores, trusts, answers, or shows something, or keeps a connection open. Each kind goes through one type that cannot be used without its decision, at least a deadline and a size limit for a call, an owner and the longest silence for work in the background, and a version for stored data. A place that decides for itself is a gap even when its answer is right, because the next one is written without it.
- <https://github.com/okisdev/foundation> has the list of boundaries, their rules and cases, and the library, which covers at least Rust, TypeScript, and Swift. Look up its latest tag, never guess one, and read `standard/README.md` for the boundaries and `README.md` for the languages, parts, and examples at that tag, because both grow between versions. Depend on the library at that tag in every language it covers instead of copying code out of it, and check its coverage before planning a module of the app's own.
- When there is no tag or it cannot be fetched, write one module per boundary in the app by the rule above, with a lint that rejects a raw connection, process, or file write elsewhere, and tell the owner.
- A new app starts from the library's example of its kind. An app with several processes or devices takes the part of each, so that a call from a window to its app has a deadline like any other.
- Nothing outside is called while a database transaction or a lock on shared data is open, because a slow answer holds the lock, and a commit that fails afterwards repeats what was already sent. Commit the intent under a stable ID first, then send, then record the result, so that a repeat is recognized. Marking something as done before it succeeded loses it at the first failure. A slow caller's body is read, with a deadline, before the lock is taken.
- Judge an app without the library by what it has: one module per boundary with a lint is as good as the library, and is `holds` once the check below passed and `unverified` before. Calls that each decide on their own are `partial`, and calls without a decision are `missing`. A file that the app can rebuild and checks when it reads is no gap.
- What a person sees of another process is followed by asking for the newest value, never pushed as an event, because a window that is still loading and a phone that was asleep miss events.
- An app in a language the library lacks keeps one module per boundary and runs the cases in `standard/*.json` against it, as "Add a language" in that README describes.
- The lint, the library's or the app's own, is on in the check entry. An app with lint settings of its own keeps every entry of the library's beside them, because a tool that reads only the nearest file drops the rest. A raw call left on purpose carries its reason beside it.
- What the app needs and the library lacks is reported to the owner as a change to the library, because a second copy beside it ends the guarantee.
- Check: add a connection without a deadline and a file write that is not atomic to a feature file, and the check entry fails on both and names the type to use. A commit made to fail after a send leaves one delivery, not two, and a send that fails once still arrives.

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
- Every entry that writes a shared output or uses a shared port, subnet, or device takes the same lock, packaging and end to end runs included, because a lock around the check alone leaves them colliding.
- With nothing shared and no concurrent run seen, this pillar is `n/a`.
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
- Every platform that ships has its lane in CI, or a release gate that refuses without it, and the main branch requires the result. Compare the lanes of the local gate with the jobs, because one green job hides a platform that nothing checks.
- Every job has a time limit.
- A fork cannot obtain signing access or write a trusted cache.
- Actions are pinned to commits, and scheduled work runs only as often as its result is read.
- Check: the exercise in SKILL.md step 6.

### D7. Release is one command that refuses unsafe states

- One command refuses a dirty tree, an unpushed head, or a version not above the published one. It verifies the commit it ships, by D2's record or by running the gate, times each phase, and runs long external waits (store processing) in the background with a status command.
- What ships is built from the commit it names: from a clean checkout of it, or, where the build needs what only the working folder holds, with the head and the tree compared again after packaging, because another session can edit the tree during a long build. The comparison misses an edit that was undone before it.
- Every target that reaches people has such a command, a server's deploy included. That one refuses while a migration the code needs is pending, and probes the live version afterwards.
- Read the platform's deployments list first, so that the guard matches how deploys happen: from a laptop, from CI after a merge, or by the host itself on each push, which does not wait for the check.
- The gate runs on the runtime version that ships, and the packaged image or app is started once before it is promoted.
- A flow outside the repository counts when its refusals are mechanical and the instruction file names the command that has them. `pnpm publish` with a `prepublishOnly` check refuses a dirty, unpushed, or off-branch tree; `npm publish` and `--no-git-checks` skip those refusals.
- The end to end tests run against the packaged artifact that will be uploaded, in every configuration the product supports, and the upload waits for them. A test that skipped itself counts as failed there, because a build folder and a green skip both hide what a person will download.
- Check: the refusals fire, also for a file changed while the build runs, and a missing artifact and a wrong digest each block promotion, because an accepted upload is not yet retrievable content or a working consumer.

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

### R2. Storage writes are batched and bounded, and deletion is complete

- Writes are coalesced, never one per keystroke, tick, or message, and every store (a cache, a log, a database, a disk image) has a cap.
- Deleting something of a person's deletes every copy made from it: thumbnails, previews, search indexes, caches, queued uploads, and synced copies. The owner of the data does it in one place, because a cache keyed by content hash does not know that its source is gone. A sweep takes what was written after the deletion.
- Check: delete a planted item with a unique marker, then search the app's whole container for the marker and for the names of its derived files.
- Check: R1's write rate under the main task stays proportional to the data, and a test or a startup check asserts the caps.

### R3. Background work is earned

- Nothing polls where the platform delivers a notification, work pauses when the window is hidden or the device is on battery saver, and a helper or VM stops when nothing needs it.
- Check: R1's idle wakeups and CPU.

### R4. Stored data is versioned and migrated

- Every stored format, cache formats and sync payloads included, carries a version, and each change ships a migration.
- For a service, additive migrations ship before the code that uses them, and destructive ones only after every reader and writer of the old form has retired.
- A native core and its shells version their bindings and shared formats together.
- Tables created only when they are missing have no version, so a new column never reaches the people who have the table.
- Where an update can be rolled back, the older build starts with what the newer one saved: it ignores what it does not know, keeps it in place, and names it in the log.
- A version check that refuses every other version is no migration, because it locks each person who updates out of their data. Dropping an old version is the owner's decision, and the app then offers a way to export or start over.
- Check: a migration test fed with a fixture written by the previous release, a start of the current build on a file with a key and a value from a later one, and a run of each supported mix of core and shell versions.

### R5. Runtime diagnostics and support exports

- One crash and error reporter with a versioned event schema serves all platforms. A fresh opaque operation ID passes through the UI, core, helpers, and service calls, so that support can join related events without a device or account identifier.
- Before any log, queue, breadcrumb, crash attachment, or disk write, the event is projected onto an allowlist of typed, bounded values. Unknown fields are dropped, raw exceptions map to safe codes, and secrets, headers, URL queries, paths, user content, and personal identifiers are excluded even inside allowed fields.
- A support export selects fields and never copies a file whole, configuration included, because an address can hold a user name and a password. Logs the app does not write itself, such as a guest's console, are filtered or named for the person to review.
- A feature whose purpose is to record user content asks for that consent by itself, shows what it holds, stays local, and is left out of the support report unless the person adds it. The words beside the export say exactly what it holds.
- Writes are batched off the UI thread, repeats are coalesced, queues are capped by bytes, and local files rotate by age and total bytes. The app stays usable when storage fails, and does not recursively log that failure.
- Each platform has a discoverable action to review the sanitized contents, save a readable report offline, and cancel. It explains an empty result and removes temporary copies. Sharing needs a separate explicit choice. A headless product uses a command, a self-hosted service a page or a command that saves the file, and a library leaves support UI to its host and tests its event boundary.
- Check: the exercise in SKILL.md step 6, on each platform.
