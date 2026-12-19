# Measure what the user waits for

Use the tools the session and the repository already have. The names below are options, so check that a command exists in the installed version before relying on it.

## Method

1. Mark the start at the input event and the finish when the correct content is visible and answers input. With edits authorized, add temporary marks through the platform's own signpost or mark API when needed and remove them afterwards. Otherwise state which spans remain unmeasured.
2. Carry one operation ID from client to server to store so spans can be joined. Without it align by request, and say that clocks differ between machines.
3. Choose a finite sample count per state before measurement. Retain errors and timeouts. With too few observations for a tail estimate, report the range and count instead.
4. Alternate old and new builds in one session. Repeat the old build against itself first; that spread is the smallest difference worth claiming.
5. Let nothing else heavy run while timing. Record device, OS, build, network profile, power and thermal state, account size and commit.
6. Profile to find the cause, then time again with the profiler detached, because instrumentation changes the result.

## States

| State | Make it repeatable | Commonly confused with |
|---|---|---|
| Cold start | Process ended, isolated test caches named and cleared, connection closed | Relaunch while the OS still holds file pages or a suspended process |
| First visit | App running, this task not opened since launch | Cold start, which also pays startup |
| Revisit | Leave and return with no change in between | Reload, which discards what the app held |
| Return after edit | Change one item and go back | Revisit; this one has to show the edit |
| Resume | Background past the token and connection lifetimes | Switching straight back |

Server caches, connection pools, a just-in-time compiler and the database's page cache have cold states too. Report which layer was cold.

## Platforms

| Platform | Evidence | Traps |
|---|---|---|
| Web | Field LCP, INP and CLS, browser performance trace, resource and server timing, framework profiler | LCP can be a heading while the data is still loading. Client navigations are missing from page load metrics. Open developer tools disable or slow caches and back/forward restore. |
| iOS and macOS | Instruments (Time Profiler, SwiftUI, Hangs, Network), signposts, `XCTMetric`, MetricKit for field data | Simulators use the Mac's CPU. Debug builds skip optimization. The first launch after install does extra work. |
| Android | Perfetto, Macrobenchmark, `adb shell am start -W`, `reportFullyDrawn`, Play vitals for field data | `Displayed` ends at the first frame, which can be empty. Debuggable builds run slower. A fresh install lacks profile-guided compilation. |
| Desktop on a web stack | Browser trace per renderer, main process CPU profile, IPC counts and payload sizes | A blocked main process stalls every window while the renderer looks idle. |
| Server | Request traces, time in queue, pool wait, CPU and allocation profiles, downstream spans | An average hides heavy accounts. A fast handler behind a full pool is still a slow request. |
| Store | Query count per request, the plan with actual rows and buffers, lock waits | A plan on a small copy differs from production. `EXPLAIN ANALYZE` executes the statement, writes included. |

## Growth

- Build sizes from the real distribution of rows per account, children per row and payload per row. Uniform fixtures hide one huge parent.
- Generate data in a disposable store, never in a shared one.
- Fit the counts before the time. Counts are exact and show the shape with little noise, while time adds caches and contention.
- For shared resources step concurrency until wait time climbs while work time stays flat. That point is the capacity. Do this only in an environment you own or were cleared to load.
