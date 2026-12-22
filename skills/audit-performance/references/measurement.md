# Measure what the user waits for

- Carry one operation ID from client to server to store so spans can be joined. Without it align by request, and say that clocks differ between machines.
- When edits are authorized, add temporary marks through the platform's own signpost or mark API where needed, and remove them afterwards. Otherwise state which spans remain unmeasured.
- Choose the sample count per state before measuring. With too few observations for a tail estimate, report the range and the count instead.
- Repeat the old build against itself first; that spread is the smallest difference worth claiming. Then alternate old and new builds in one session, with nothing else heavy running.
- Profile to find the cause, then time again with the profiler detached, because instrumentation changes the result.
- Record device, OS, build, network profile, power and thermal state, account size, and commit.

## Traps

| Where | Trap |
|---|---|
| Cold start | A relaunch can reuse a suspended process or file pages the OS still holds. Server caches, connection pools, a just-in-time compiler, and the database's page cache have cold states too, so report which layer was cold. |
| Revisit | A reload discards what the app held, so it does not measure a revisit. Open developer tools disable or slow caches and back/forward restore. |
| Resume | Switching straight back is not a resume. Stay in the background past the token and connection lifetimes. |
| Web | LCP can be a heading while the data is still loading. Client navigations are missing from page load metrics. |
| Android | `Displayed` ends at the first frame, which can be empty. A fresh install lacks profile-guided compilation. |
| iOS and macOS | The first launch after install does extra work. |
| Desktop on a web stack | A blocked main process stalls every window while the renderer looks idle. |
| Server | An average hides heavy accounts. A fast handler behind a full pool is still a slow request. |
| Store | A plan on a small copy differs from production. `EXPLAIN ANALYZE` executes the statement, writes included. |

A development build, simulator, emulator, or empty account never stands for what users get.

## Growth

- Build the test sizes from the real distribution of rows per account, children per row, and payload per row. Uniform fixtures hide one huge parent.
- Fit the counts before the time, because counts show the shape without the noise of caches and contention.
- For shared resources, step concurrency until wait time climbs while work time stays flat. That point is the capacity.
