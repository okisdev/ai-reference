# A CI decision

This illustrative report sets the bar because it measures the blocking path, tests the skip boundary and separates observed runner savings from a wait that stayed flat.

**Keep the two coverage shards. Skip empty app installs.** Coverage still decides when automated checks finish. The app change saved runner time on empty builds.

Across 20 PR heads in the last 14 days, 12 had no reachable app task. All 20 completed on their first attempt. The required coverage gate finished last on 18. On [run 413](https://example.org/runs/413) the package build ended at 255s, typecheck at 239s and coverage at 502s. Removing the package build alone would save zero wait. Approval timestamps and billing are unavailable.

At `.github/workflows/check.yml:68` the installer ran before task selection. Moved the existing graph query ahead of it. An unknown base selects all apps. The required result still runs and propagates failure.

| Hosted measurement | Before | After |
|---|---:|---:|
| Empty job, 10 paired heads, median and p90 | 51s, 58s | 8s, 10s |
| Empty job, total runner seconds | 520 | 90 |
| Last required result, same heads, median and p90 | 510s, 560s | 511s, 558s |

The 430 runner seconds saved are measured on those pairs. The one second difference in median wait is inside the control spread. Four busy pairs added 2s each for planning. A shared config edit selected every app, a missing base ran the full build and a broken app failed the required gate. No failed or cancelled trials outside the deliberate failure.

A third shard would add setup on every run. Revisit only if a paired trial reduces the required finish beyond control noise at the agreed cost. Repeat `python3 -I <this skill's directory>/scripts/analyze.py --workflow check.yml --days 14` next week. Revert the selection change on any false skip.

## Delayed release verification

On a matched release, a read only registry probe held dispatch for 300s. The worker took 20s to start, executed for 10s and shut down in 5s. The required download and digest check finished at 330s. The provider recorded 35s of VM lifetime. The prior worker spent the same 300s polling on the machine. Moving that poll saved 300s of machine time with no earlier finish. No invoice was available. A cancelled attempt acquired no runner but left an idle VM, counted separately. A stale callback launched nothing and a mismatched download blocked promotion.
