# Report that cleared the bar

Why this is the bar: it extends the repository's own mechanisms, every fix names the planted failure that proved it, and what was not measured stays `unverified` with the command that measures it.

---

**Scope**: a keyboard app with a Rust core and Swift and Kotlin shells, plus a Workers server; both planes; 41 minutes. Stacks: Rust core (8 crates), SwiftPM and an Xcode project, Gradle, Workers.

**Existing mechanisms reused**: `make verify` with a per lane cache keyed on each lane's paths and native inputs (`verify.sh`), and a release that reuses that record.

**Pillars**

| Pillar | Before | After | Evidence |
|---|---|---|---|
| A1 shape | partial | partial | README records the processes, and crate and package dependencies hold the direction; no list of data owners |
| B1 boundaries | partial | partial | `clippy.toml` rejects sleeps and intervals only; the HTTP client has its three limits in one place, and Swift, Kotlin and the server have no lint |
| D1 scoped checks | partial | holds | instruction file names `swift test --filter`, `cargo test -p <crate> --test <binary>`, one Gradle class; inside the core crate one binary takes 2 to 20 s against 102 s for the crate |
| D2 result cache | holds | holds | second `make verify-generated` on an unchanged tree: cached |
| D3 machine lock | missing | holds | `verify.sh:78` `verify_lock`; two concurrent `make verify-generated`: the second printed `waiting for verify-generated` then `cached` |
| D4 device reuse | missing | holds | UI simulator erased on every run (`Makefile:71`) now erased only when the last UI run failed; emulator script reuses or resumes (create and cold boot 23 s and 970 MB, reuse 0 s, snapshot boot 4 s, the 2.6 GB snapshot not rewritten on exit) |
| D5 repo tools | partial | holds | a clean profile ran `make android-device-test` twice with the same isolated account and emulator. A missing fixture path named the setup step. One offline edit reproduced the sync failure without production access |
| D6 CI | n/a | n/a | every check run failed in 3 s on a billing hold; reported to the owner |
| D7 release | holds | holds | `make release` refuses a dirty or unpushed tree and reuses the verify record |
| D8 instructions | partial | holds | two lines added: wait for a running `make verify`; use the shared emulator, never `-no-snapshot` |
| R1 budgets | missing | unverified | defaults written to the instruction file; not measured in this pass |
| R2 to R4 | unverified | unverified | storage, idle work and migration tests exist and were not run |
| R5 diagnostics | partial | partial | build 42, delivery blocked, missing sample opened offline on both phones through the UI |

**R5 evidence**

| Platform | Support > Save report | Remaining work |
|---|---|---|
| iOS | Reopened the local text file. `open.failed` and operation `q7` matched the shell and core. Synthetic private markers absent at capture, on disk and in the file. | Cancel and denied save left no file. Retry succeeded. Measure burst and idle costs. |
| Android | The reporter saw `open.failed` for `p3`. The saved file contained only the previous operation. | Trace the export snapshot and repeat the fault, privacy and save checks. |

**Measured disk**: internal disk writes during two concurrent erasing UI runs: 5.6, 5.1, and 6.9 GB per minute; after they drained: 0.2 to 1.9 GB per minute. A clean after needs a window with agents on the new scripts.

**Left alone**: 107 files another session holds; its running UI runs used the old scripts and were not killed.

**For the owner**: the CI billing hold; whether heavy verification should run on a second Mac.

**Re-measure**: runtime, `python3 -I <this skill's directory>/scripts/usage.py <app> --minutes 10` idle in the background, idle in front, and while typing; disk, the per-minute write counter over an hour of normal agent work.

Tree left uncommitted: `Makefile`, `apps/apple/Scripts/verify.sh`, `apps/android/Scripts/test-emulator.sh`, `AGENTS.md`.
