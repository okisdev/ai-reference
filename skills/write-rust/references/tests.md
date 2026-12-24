# Rust tests

## Runner

Use `cargo nextest`, pinned beside the toolchain, once tests touch processes, sockets, or an engine, or the run passes a few seconds. A small suite of pure functions gains nothing from it. It runs each test in its own process, which removes three causes of failures that appear only in a full run: shared statics, a `waitpid(-1)` that takes another test's child, and a socket that stays open because a test in the same process was starting a command.

`.config/nextest.toml`:

```toml
[profile.default]
fail-fast = false
slow-timeout = { period = "30s", terminate-after = 4 }
```

- `terminate-after` ends a hung test and names it, where `cargo test` waits until the session's own timeout.
- Leave `retries` unset, because a retry reports a race as a pass.
- Tests that share a real device or engine go in a `[test-groups]` entry with `max-threads = 1`, not behind a global `--test-threads=1`.
- Nextest does not run doctests. When the crate has any, the gate also runs `cargo test --workspace --doc`.
- A fixture in a `OnceLock` or `LazyLock` is now built once per test. Build an expensive one once on disk and open it read only, instead of copying it into each test.

## Layout

- Give a new crate one integration binary: `tests/it/main.rs` with a module per area. Each file directly under `tests/` is its own binary and links every dependency again. Merge existing ones only when `touch src/lib.rs` and `cargo test --no-run` show that linking costs seconds, because a fast linker makes the move pure churn.
- Test decisions as pure functions beside the code. An integration test covers what crosses a socket, a process, a database, or the binding.
- Code behind `#[cfg(target_os = "...")]` needs a run on that system (a container, a simulator). A cross-compiled clippy proves that it compiles, and its tests can stay unrun for months.
- A benchmark or an accuracy evaluation is `#[ignore]` and runs optimized from its own command, outside the gate.

## Time

- Pass each timeout and interval in as a value, so that a test can set it. When tokio owns the timer, use `#[tokio::test(start_paused = true)]`, which needs its `test-util` feature.
- Wait on the condition: a channel, a `Notify`, the child's exit, or the end of the stream. A deadline only stops a hang, so make it generous (30 s) and never assert on how much of it was used.
- To prove that code gave up on a slow peer, hold the peer on a channel until the assertion passes, instead of sleeping longer than the timeout.

## Sockets and processes

- Bind port 0 and hand the listener itself to the code. Picking a free port and binding it later loses the race under load.
- A test that must rebind a port retries until a deadline, because macOS can hold a port that was just closed.
- Read whole frames, because a single `read` can return part of one. `read_exact` does it on a blocking socket, with a read timeout that is generous and ends the test. It loses the bytes it already took when that timeout expires (`WouldBlock`), so a reader that keeps waiting loops on `read` and keeps its own offset.
- `kill()` returns before the process is gone. Wait for its exit before asserting on what it held.

## A test that fails only under load

1. Decide whose fault it is. An end of file that never arrives, a task that never stops, or a lock held too long is a product bug that users meet on a busy machine. Fix the product and keep the assertion. When the test assumed an order or a duration, make it wait on the condition.
2. Prove the fix with a test that holds the bad condition in place (a second descriptor kept open, a reply withheld) and fails every time on the old code.
3. When the condition cannot be held, compare failures out of runs before and after: `cargo nextest run --workspace -E 'test(=<name>)' --stress-count 200`, while another build keeps the machine busy. A single pass, or a loop on an idle machine, proves nothing.
