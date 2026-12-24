# Report that cleared the bar

Why this is the bar: it says how much of the problem is Rust before changing any Rust, measures the archives that ship on every platform, states what the smaller library costs in speed, and names the failures that only a real archive and the full gate exposed.

---

The Mac app is 15% smaller, the iPhone app 7%, and the Android app 4%. The full gate passes on all ten lanes. The iPhone app stays near 200 MB, because about 138 MB of it is dictionaries and a model that no build setting reaches.

**Shipped size** (release archives of the same source, nothing uploaded)

| | Before | After |
|---|---|---|
| iPhone app | 212.7 MB | 198.8 MB |
| iPhone keyboard binary | 25.0 MB | 20.1 MB |
| iPhone share extension binary | 12.1 MB | 7.5 MB |
| Mac app | 211.9 MB | 179.5 MB |
| Mac input method binary | 17.4 MB | 7.0 MB |
| Android package | 139.2 MB | 133.6 MB |

**What did it**

| Change | Effect | Proof |
|---|---|---|
| Fat LTO, with one crate type per build | sync engine 10.8 to 8.5 MB | `-C lto=fat` is on the final `rustc` line. The old `crate-type` list left it off |
| `opt-level = "s"` for the sync engine alone, with the crate that holds the ciphers at `3` | 8.5 to 6.1 MB | history and capture 3 to 7% slower, opening a record 19%, a 20 MB file encrypts in 7.6 ms instead of 4.0 |
| Dead code stripping on the Mac, which only iOS had | 1.0 MB | archive before and after |
| Dependencies built without debug checks in tests | slowest test 41 s to 26 s, whole run 58 s to 44 s | same 1,313 tests |

**What broke on the way**
- The Mac archive failed to link, while the iPhone archive and a command line link passed: two LTO libraries exported the same standard library symbols. The build script now merges each library's Rust objects and exports only the interface.
- 358 Android unit tests failed, because a Gradle task loaded a `.dylib` the manifest no longer produced. It now builds its own, in the dev profile.

**Guards**

| Guard | Planted fault | Result |
|---|---|---|
| Size limits between archive and upload | share extension limit set below its size | stops and names the binary |
| Clippy with the timer ban, in the gate | `thread::sleep` in a test | the lane fails on that line in 5 s |
| `target/debug` cap | cap of 0 with a build running, then idle | left alone, then cleared |

**Left alone**: 27 integration test binaries that could merge into four. A warm rebuild takes 5 s, so the gain is small.

**Your decision**: on the Mac, packing the model's weights once at load would make each prediction faster and use more memory. The phone keeps them mapped on purpose, because its keyboard has a memory limit.

**Not measured**: speed on a phone, idle CPU and writes of the installed app, and CI, which has not run on this change.

Tree left uncommitted.
