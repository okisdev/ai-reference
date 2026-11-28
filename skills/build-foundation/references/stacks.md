# Stack profiles

Looked up from SKILL.md step 2. The contract is the same for every stack; this file says where each pillar lives in a given stack. A repository that mixes stacks (a Rust core inside a Swift or Kotlin shell, a web app inside Electron) takes every profile it contains, and the seam between them is a pillar of its own: one build entry produces the core for every shell, and its output is cached by D2.

Detect the stacks from the tracked files: `Package.swift` or `*.xcodeproj` (Swift), `Cargo.toml` (Rust), `build.gradle*` (Android or JVM), `package.json` with `electron` in its dependencies (Electron), `package.json` with a web framework (web), `wrangler.*`, `Dockerfile`, or a server entry (service), `pyproject.toml` (Python).

A workspace monorepo (pnpm, Turborepo, Nx, uv workspaces), app or library, adds one seam to its profiles: D1 is the runner's affected or filtered command, D2 is the runner's cache with dependency inputs in each task's key (proved by a planted failure in a dependency), and concurrent test packages each start their own worker pool, which is measured before anyone caps it.

## Swift, Apple platforms

- D1: `swift test --filter <Target or Suite>`; Xcode `build-for-testing` once, then `test-without-building -only-testing:<Target>/<Class>`.
- D2 and D4: default `.build` and DerivedData per checkout, never a scratch path; one named simulator per suite; Debug builds for checks, Release only for release.
- D5: a capture script for screenshots of a page in light and dark, waiting until the window is drawn.
- R1: measure the app process and its extensions and XPC services by name with `usage.py`; Instruments (File Activity, Allocations) when a number needs a cause.
- R2: Core Data or SQLite in WAL mode, `UserDefaults` only for small settings, file coordination for shared containers between an app and its extensions.
- R5: `os.Logger` with privacy marks, one crash reporter, a log export.

## Rust core with a Swift or Kotlin shell

- D1: `cargo test -p <crate>` and, inside a large crate, `--lib` or `--test <binary>`; the shell's own scoped command for the shell.
- D2: the core's binding and binary output (xcframework, `.so`, generated bindings) keyed on the core's inputs and rebuilt only when they change; every shell consumes the same artifact. A vendored or patched native library is keyed on its patches too, because a make target that only checks for the built file never rebuilds when a patch changes.
- D4: the cargo target directory shared by one checkout's builds, never per session.
- R1 and R2: the core's writes count against the app; a store the core owns follows R2 the same as one the shell owns.
- R4: the FFI surface and any shared stored format are versioned together, because a shell and a core from different releases can meet on a user's device after a partial update.

## Daemon or VM product

- Signals: a hypervisor or VM process, a background daemon, a privileged helper, and a CLI that talks to them.
- D4: the running daemon or VM is the shared device; tests, benchmarks, and restarts take a lease on it, and only the run that needs a fresh one restarts it.
- R1: sample every binary of the product in one `usage.py` call (the VM process, the daemon, network helpers, the system's virtualization service by pid); budget the paused state and the time to reach it once idle, and the running state against a reference product doing the same work.
- R2: guest disk images grow; give them a ceiling and a compaction path, and count the host process's writes plus the image file's growth.

## Electron

- D1: unit tests scoped by file (`vitest related`, `jest --findRelatedTests`); the packaged app's end to end suite only before release or in CI.
- D4: reuse the unpacked build for end to end runs; package only for release.
- R1: an Electron app is several processes (main, renderers, GPU, utility); `usage.py <app name>` sums every process whose command line matches, which is what the person's machine pays.
- R2: no synchronous file writes on the main process; a store writes on change with a debounce, never per keystroke; the Chromium cache and logs capped.
- R3: hidden windows throttle timers; no polling loop in the main process.
- R5: one crash reporter for main and renderers; renderer console noise not persisted.

## Web app

- D1: scoped unit tests (`vitest related`), typecheck per package, the browser suite only for the specs mapped to changed routes, the full suite in CI.
- D4: one dev server per checkout, reused; one browser profile for checks, not a new one per run.
- R1: measured in the browser (the Performance and Memory panels, network bytes per page view, IndexedDB and cache storage size) and on the server per request.
- R2: IndexedDB writes batched in transactions; caches and service worker storage capped with eviction.
- R3: work paused while the tab is hidden (`visibilitychange`); no polling where a socket or server-sent events exist.
- R5: one error reporter for client and server with releases tagged.

## Published library or SDK

- Signals: packages published to a registry, a docs or playground site, consumers outside the repository.
- D1: in a workspace, the filtered task command (`turbo run test typecheck --filter=<pkg>`) with its cache holds the pillar; a single package's whole check is usually its own scoped check. Name it in the instruction file.
- D7: `pnpm publish` refuses a dirty, unpushed, or off-branch tree and the registry refuses a version it holds; name `pnpm publish` with a `prepublishOnly` that runs the check, because `npm publish` and `--no-git-checks` skip the refusals.
- R1: no process of its own; budget bytes per entry point (the repository's size tooling; with unbundled output, sum each entry's import graph in the built files), render and commit counts in its own perf tests, and heap retained after idle in a consumer page or the docs playground, measured with the browser's heap snapshot.
- SwiftPM library: bytes are the release objects (newer toolchains keep them under `Intermediates.noindex` with `.build/release` linking to the products), and R3 leads are animations and timeline views that never stop; a consumer app's release build is where its runtime cost shows.
- R4: every persisted identifier and stored shape a consumer may keep has a test, and changes are additive.
- R5: the consuming app owns reporting; the docs site reports its own.

## Command line tool or git hook

- D1: the tool's tests scoped by file; an end to end run that drives a real repository only before release.
- D4: tests create their temporary repositories under one parent and remove it, because a leaked folder per test fills the disk over months.
- R1: latency per call, measured over many calls (`hyperfine`, or a loop under `time`), and for a globally installed hook, the time it adds to every commit in repositories that never opted in; an early exit in the shell before the runtime starts is the usual fix.

## Expo or React Native

- D1: Jest scoped by file for logic; device flows (Maestro, Detox) only for the flows a change reaches, the full set before release.
- D4: one named simulator and emulator per flow suite, reused; `pod install` and Metro caches shared per checkout, and one `pod install` at a time per machine, because concurrent runs collide on the shared React Native cache.
- R1 and R3: measure on a device build, not the dev client; background tasks only through the platform's scheduled work.

## Service (Workers, Node, containers)

- D1: tests scoped by package and file; integration suites behind the full gate.
- D6: deploy from CI on merge with the D2 record of the commit, never from a laptop's dirty tree.
- R1: per request CPU and memory, storage writes per request, cold start; budgets as the platform's limits allow.
- R4: schema migrations applied in order, additive before code that uses them, destructive after code that stopped depending on them.
- R5: structured logs with request ids, sampled at volume; errors reported with the release.

## Android

- D1: `./gradlew :<module>:test --tests '<Class>'`; instrumentation tests on the shared emulator only for the classes a change reaches.
- D4: one AVD in the default home, resumed from its snapshot; the Gradle daemon and build cache reused.
- R1: `adb shell dumpsys meminfo <package>`, `batterystats`, and `/proc/<pid>/io` through `adb shell`; `usage.py` covers a desktop-side process only.
- R3: WorkManager with constraints instead of wake locks and alarms.

## Python

- D1: `pytest <file>::<test>`, `pytest --lf` after a failure.
- D4: one virtual environment per checkout managed by the repository's tool (`uv`), never recreated per run.
- R1: `usage.py <name>` for a long-running process.
