# Read only report that cleared the bar

Why this is the bar: it changes nothing and claims nothing it did not see. A fault read in the source is `partial`, a mechanism nobody ran is `unverified`, and the gaps that touch a person's data come first.

---

**Scope**: a sync app with a Rust daemon, a command line tool and a Swift app; both planes, read only. Nothing was built or run, and 30 files belong to another session, so the boundary rows describe unfinished work.

**Existing mechanisms**: `tests/check.py` (scoped lanes, cache, one lock per lane), `release.sh` with its refusals, an end to end runner with a daemon of its own.

| Pillar | Verdict | Evidence |
|---|---|---|
| A1 shape | partial | `ARCHITECTURE.md` names each process; no list of data owners, and nothing rejects an import against the direction |
| B1 boundaries | partial | Swift runs the full library lint, and each allowance carries a reason; the daemon's `clippy.toml` rejects one of the two process types |
| D1 scoped checks | unverified | the instruction file names `check.py` and `--plan`; settle with `check.py --plan` after one edit |
| D2 result cache | partial | the key holds files and command, not the Xcode version (`check.py`, `key()`) |
| D3 machine lock | partial | lanes lock; packaging and end to end runs share one output folder and a fixed port without it |
| D4 device reuse | unverified | default build folders and a capped `target`; an interrupted run was not tried |
| D5 repo tools | unverified | `make setup` exists; settle on a clean checkout |
| D6 CI | missing | no workflow; only a release runs the gate |
| D7 release | partial | gap 2 |
| D8 instructions | unverified | every command points at a script; none was run |
| R1 budgets | missing | only binary size has a limit |
| R2 storage | partial | logs are cut at their limit, but only once a day |
| R3 background work | unverified | long polls, and each timer carries a reason; settle with `usage.py` |
| R4 stored data | partial | `settings.json` has no version, and saving drops unknown keys |
| R5 diagnostics | partial | gap 1; blocks safe sharing |

**Gaps, in order.** The order is an estimate from who is affected and from `git log`, because nothing was timed.

1. **The support export can contain a proxy password (R5).** `export.rs:52` copies `settings.json` whole, and a proxy address with `user:pass@` is valid (`settings.rs:210`). Export an allowlist of fields. Proof: plant a marked password, export, and search the archive.
2. **A release can hold code nobody checked (D7).** `release.sh:30` reads the tree once, and `:44` builds from the live tree minutes later. Build from a clean checkout of the commit. Proof: change a file during packaging, and the release refuses.
3. **One hung system tool blocks the privileged helper (B1).** `helper/src/main.rs:88` waits for a system tool without a deadline in a loop with one thread. Proof: replace the tool with one that sleeps, and the next request is answered in time.

**For the owner**: whether to add CI, and the budget for an idle daemon.

**Not checked**: every timing, R1, a clean checkout, planted failures, a real export, and call sites in the plugins beyond the two traced.
