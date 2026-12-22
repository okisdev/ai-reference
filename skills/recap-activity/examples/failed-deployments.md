# List (failed deployments, a month)

The bar for a list: clusters 1 and 2 share one exit message and were split by the first error line of each build log, and records that only match the filter's wording sit in their own table. Condensed from a real run: five of eight clusters are shown, project names are replaced, and links are dropped.

---

````
## acme team deployments, list, 2026-10-01 00:00 to 2026-10-12 11:26 (+08:00)

This month the acme team had 34 failed deployments (state ERROR), all between 10-01 03:34 and 10-10 12:13, in 8 clusters by project, errorCode, and the first error line of the build log. 28 are `web` production builds on main, 5 belong to a docs project, 1 to `storefront`. The latest deployment of all three projects is READY, so no cluster is still failing. Another 56 BLOCKED and 69 CANCELED records matched the filter but are not failures; they are in the second table.

| # | Cluster | Count | First to last (+08:00) | Still failing | Sample | Cause |
|--:|---|--:|---|---|---|---|
| 1 | web, BUILD_UTILS_SPAWN_1, a runtime provider nested inside another | 9 | 10-10 11:24 to 12:13 | no, production READY 10-12 10:22 | `dpl_example1` | `Command "turbo run build" exited with 1`; prerendering `/docs/tools/runtime` threw `RuntimeProvider cannot be nested inside another RuntimeProvider` |
| 2 | web, BUILD_UTILS_SPAWN_1, `new Date()` | 7 | 10-09 16:43 to 17:29 | no, same | `dpl_example2` | same exit message; a Client Component on `/elements/[slug]` used `new Date()`, which Next.js rejects while prerendering |
| 3 | a docs project, BUILD_EXCEEDED_MAXIMUM_TIME | 5 | 10-01 03:34 to 10-08 13:52 | no, production READY 10-03 18:09, preview READY 10-10 06:05 | `dpl_example10` | `The build exceeded Vercel’s 45-minute limit.`; 1 production and 4 preview builds on 5 branches, and the latest log goes quiet right after `pnpm install` |
| 5 | web, BLOCKED_PACKAGE | 5 | 10-02 00:34 to 01:50 | no, same | `dpl_example4` | `Vulnerable TanStack Start package detected (@tanstack/react-start@1.168.59). Please update to a patched version.`; state ERROR, not state BLOCKED; versions 1.168.54 and 1.168.59 share the cluster because versions are normalized |
| 6 | web, out_of_memory | 1 | 10-08 19:08 | no, same | `dpl_example5` | `Command "turbo run build" exited with 137`; out of memory, which the errorCode settles without a log |

Not failures, grouped by the reason the record carries:

| State | Count | Projects | First to last (+08:00) | Reason on the record | Sample |
|---|--:|---|---|---|---|
| BLOCKED | 56 | 4 | 10-02 03:13 to 10-08 06:28 | the commit author has no access to the team (3 outside authors); never built, no log | 7jWcNc |
| CANCELED | 58 | 8 | 10-01 21:27 to 10-10 13:16 | `the commit didn’t affect this project`, a monorepo skip | `dpl_example8` |
| CANCELED | 8 | web | 10-01 17:48 to 10-12 07:58 | `Ignored Build Step command returned exit code 0` | `dpl_example9` |
| CANCELED | 3 | a docs project | 10-02 05:04 to 10-09 08:31 | no reason recorded; each has a later deployment of the same project and branch, so superseded | `dpl_example11` |

**Coverage**
- Vercel team acme, window 2026-10-01T00:00:00+08:00 to 2026-10-12T11:26:58+08:00.
- `state=ERROR` returned 90 rows (34 ERROR and 56 BLOCKED) and `state=CANCELED` returned 69, each under the 100 row cap.
- Build logs: 23 fetched and split by each log's first error line; BUILD_EXCEEDED_MAXIMUM_TIME, BLOCKED_PACKAGE, and out_of_memory were settled by errorCode.
- Skipped: GitHub, the local clones, and Vercel runtime logs, activity, and alerts, because the ask was about deployments.
- Not reached: the code fix behind each failure; whether the preview branches in cluster 3 recovered, since only each project's latest deployment was checked.
````
