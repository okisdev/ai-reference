# Rust code that stays fast and fails well

Rust makes the work cheap and does nothing about work that should not happen. In a resident process most of the cost is waking, writing, and holding on, so check a change against these before tuning instructions.

## Boundaries

- A call to something outside, background work, stored state, the identity of a peer, and a state that is shown each go through one type that cannot be used without deciding how it fails. When the project has such types, use them and add no second one.
- Otherwise use the crate in <https://github.com/okisdev/foundation> by its latest tag: `Call` and `Program` need a deadline, `Work` restarts what died or went silent and rests while something it needs is missing, `Store` needs a version, replaces its file atomically and makes the world match it with `reconcile`, `Identity` compares the unique part, `View` has a state for turned off, and `Latest` lets a client in another process follow it. Its `clippy.toml` joins the project's own, so that a raw connection, process, or file write fails the build.
- Look the tag up, and never guess one. Read `standard/README.md` at that tag for the boundaries beyond these, because the list grows. When there is none, or the crate cannot take the dependency, keep the same decision in one place per boundary.
- Test every new call against a peer that accepts and never answers, whichever type makes the call, because the deadline that was passed is a decision of the app and not of the library.

## Idle work

- Block on the event (a descriptor, a channel, `Notify`, a file event stream). A loop on `sleep` or `interval` that checks state keeps the CPU from idling, however short the check is.
- Register a watch once. In the `notify` crate on macOS, each `watch()` call stops and restarts the whole event stream, so retrying a missing folder on a timer restarts every other watch with it.
- When the state matters only to answer a request, check it at the request: compare size and modification time, answer from the old state, and reload behind it. That needs no timer and no watcher.
- Watch the narrowest folder. FSEvents reports the whole tree below a folder even for a watch that is not recursive, so a watch on the home folder wakes the process for every file any program writes there.
- When the system offers no event, back off up to minutes while nothing changes, and stop while nobody is looking. A periodic resync that only guards against a missed event runs every few minutes, not every few seconds.
- With `AsyncFd`, wait for one interest and read through the guard's `try_io`, which clears the readiness when the read returns `WouldBlock`. Reading the descriptor directly leaves it set unless the code calls `clear_ready`, and the task then spins at full speed on a descriptor that has nothing left.
- On a busy event stream, drop what does not matter from the raw bytes, before allocating or calling `stat`.
- Check: ten idle minutes of the installed build show near zero CPU and no steady writes.

## Writes

- Write the rows that changed. State kept as one serialized blob costs its whole size on every small change.
- Compare before writing, so that saving an unchanged value writes nothing.
- Batch data that changes with every keystroke or event behind a window, and flush it when the app hides, suspends, or exits.
- SQLite in WAL mode uses `synchronous = NORMAL`, except for a commit that must survive a power cut.

## Async

- Move blocking work (waiting for a command, walking a folder, a database call, hashing a large file) to `spawn_blocking` or a thread, because it stalls every other task on that worker.
- Give each spawned task an owner that joins or aborts it (`JoinSet`, `TaskTracker`). A dropped `JoinHandle` hides a panic and lets the task outlive its connection.
- Never hold a lock across a download, a command, or a network call, even an async one, because every later caller waits for it.
- Bound every queue, buffer, and body that a client can grow, and decide what happens when it is full.
- On macOS, shut a socket down before dropping it when the peer waits for the end of the stream. Under load, closing alone can leave the peer waiting forever.

## Panics

- Under `unwind`, a panic outside the main thread ends one thread or task and the process lives on without it, which looks like a hang. A supervised process uses `abort`, so that its supervisor sees an exit and restarts it.
- Code behind bindings returns an error for anything input can cause, and leaves panics for bugs.
