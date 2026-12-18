# Report that cleared the bar

Why this is the bar: every number names its source, the largest shares are traced to the line or script that makes them recur, the fixes land there and were run once, the full gate survives in its new place, and what cannot be measured yet comes with the command that will measure it.

---

**Scope**: the `ledger` repository, sessions of the last 14 days (41 sessions), CI runs of the last 200, local timings taken now. Took 22 minutes.

**Time budget**

| Phase | Minutes | Runs | Per run | Share | Source |
|---|---:|---:|---:|---:|---|
| CI watched in the foreground | 610 | 212 | 173 s | 34% | sessions.py |
| Whole suite after small edits | 402 | 398 | 61 s | 22% | sessions.py |
| Scoped tests | 188 | 1,140 | 10 s | 10% | sessions.py |
| Fixed sleeps around app launch | 96 | 310 | 19 s | 5% | sessions.py |
| Test reruns with no edit between | 71 | 84 | 51 s | 4% | sessions.py |
| CI per push (median `ci`) | 6.5 per run | 200 | | | `gh run list` |
| Push rounds per merged PR | 3.8 mean | 30 PRs | | | 114 push events matched to PR branches |

**Sources and fixes**

1. CI in the foreground (34%): 3.8 push rounds per PR, each a 6.5 minute run watched in the foreground. Two sources: `.github/workflows/ci.yml` had no `concurrency` group, so a fix pushed mid-run left the old run going beside the new one; and the agent pushed each review fix on its own. Fixed: `concurrency` with `cancel-in-progress` on the PR workflow (ci.yml:5), and `AGENTS.md:14` now says to commit fixes locally while a run is in flight and push once it settles.
2. Whole suite after small edits (22%): `AGENTS.md:7` read "`pnpm test` after every change", and `pnpm test` runs all six packages (61 s). Rewritten to `pnpm --filter <pkg> exec vitest run <file>` while iterating, `pnpm turbo test --filter='...[origin/main]'` for the branch, and `pnpm check` once before a commit. Ran each once: one file 2.1 s, the branch's three packages 24 s, `pnpm check` 74 s (unchanged).
3. Fixed sleeps (5%): `scripts/preview.sh` slept 15 s before taking a screenshot. It now waits until the app's port answers (until loop, 30 s bound), measured 3.4 s median over five launches.
4. Reruns with no edit between (4%): every one followed a `| tail -1` that cut the failure. The habit already has a global rule, so no repository line was added; it is reported for the re-measurement.

**Unchanged on purpose**: `pnpm check` keeps every lane and runs before each commit; the e2e lane stays in CI only. The 74 s check is a `prune-tests` candidate: 31 s of it is one Playwright spec, `export.spec.ts`.

**Re-measure** on December 5. Run `python3 -I <this skill's directory>/scripts/sessions.py --project ~/src/ledger --since 2026-11-28` and expect whole-suite runs after small edits near zero. Match push events to the next 30 merged PRs and check that mean push rounds per PR fall below 2.

Tree left uncommitted: `AGENTS.md`, `.github/workflows/ci.yml`, `scripts/preview.sh`.
