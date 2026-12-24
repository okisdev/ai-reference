# Cargo setup

Sections: [Template](#template), [Release size](#release-size), [Crate types and LTO](#crate-types-and-lto), [Bindings](#bindings), [Build cache](#build-cache), [Dependencies](#dependencies), [Compare release settings](#compare-release-settings).

Cargo's behavior here was checked on 1.99.1. Before changing a build because of one on another version, recheck it with a two-file crate.

## Template

The workspace root. `scripts/audit.py` reports no gap against it, and a repository that differs on purpose says why beside the line.

```toml
[workspace]
resolver = "3"
members = ["crates/*"]

[workspace.package]
edition = "2024"
publish = false

[workspace.dependencies]
serde = { version = "1", features = ["derive"] }
tokio = { version = "1", features = ["macros", "net", "rt-multi-thread", "sync", "time"] }

[workspace.lints.rust]
unsafe_op_in_unsafe_fn = "deny"

[workspace.lints.clippy]
disallowed_methods = "deny"

[profile.dev]
debug = "line-tables-only"

[profile.release]
lto = "fat"
codegen-units = 1
strip = "symbols"
```

Each member carries `[lints] workspace = true`, or the table above does nothing for it. `clippy.toml` at the root bans the calls that hide a race or a poll loop:

```toml
disallowed-methods = [
  { path = "std::thread::sleep", reason = "wait on the event or the condition", allow-invalid = true },
  { path = "tokio::time::sleep", reason = "wait on the event or the condition", allow-invalid = true },
  { path = "tokio::time::interval", reason = "wait on the event or the condition", allow-invalid = true },
  { path = "tokio::time::interval_at", reason = "wait on the event or the condition", allow-invalid = true },
]
```

A timer that is itself the behavior (a retry backoff, a debounce) keeps `#[expect(clippy::disallowed_methods, reason = "...")]` on its function. `allow-invalid` covers the crates that do not depend on tokio. A codebase that already holds dozens of justified sleeps starts with the two `interval` lines, because a periodic timer is what wakes an idle process, and a hundred new attributes would bury the few that matter.

Pin the toolchain in one tracked file and call cargo through it everywhere, because two toolchains in one `target` compile everything twice, and a floating `stable` turns a new clippy lint into a failed check on unchanged code. Use `mise.toml` when every command already runs through mise. Otherwise use `rust-toolchain.toml` with its `components`, which rustup, mise, and the maturin action all read. In CI, replace an action that installs `stable` with `rustup toolchain install && rustup target add <triple>`, because the file overrides what the action installed and the cross target would be missing.

## Release size

| Setting | Use | Trap |
|---|---|---|
| `lto = "fat"`, `codegen-units = 1` | Every shipped binary and library. `"thin"` links faster and came out larger where both were measured. | Dropped without a warning for some crate types; see the next section. |
| `strip = "symbols"` | Every shipped binary and dynamic library. | A static library keeps its symbols, and the app that links it strips them. An older toolchain's strip can write a dynamic library that macOS 27 refuses to load (`mis-aligned LINKEDIT string pool`): 1.95 does, 1.99.1 does not. |
| `opt-level = "s"` | Daemons, sync, networking, storage, bindings, and command line code. It saved more than LTO did wherever both were measured. | Keep `3` for an engine, a codec, or model inference. Measure the hot paths before shipping it, and judge the slowdown by what a person waits for: a cipher that runs five times slower can still outrun the network. |
| `panic = "abort"` | A process that something restarts on every platform it ships to. | Never for a library behind bindings; see [Bindings](#bindings). The setting is per workspace, so a mixed workspace sets it in the build command of the binary: `CARGO_PROFILE_RELEASE_PANIC=abort`. |
| `debug = "line-tables-only"`, `split-debuginfo = "packed"` | A binary whose crash reports someone reads. | It adds nothing to the stripped binary. Archive the `.dSYM` that lands beside it with the release, or the report has addresses without names. It is a link, so archive with `tar -L`. |

- `[profile.release.package.<crate>]` reaches only the code that crate compiles. A dependency's generic function (a cipher, a parser, a collection) is compiled into the crate that calls it, so pinning the dependency at `3` can change nothing. Pin the calling crate instead, which often keeps most of the size gain and recovers most of the speed, and measure both.
- The level also reaches C code that a build script compiles (SQLite, zstd). There a pin on the `-sys` package works, and a measurement often shows it is not needed.
- When one workspace ships a library that must be small and one that must be fast, give the small one its own profile (`[profile.release-compact]` with `inherits = "release"`) and name it in that library's build command.
- A profile counts only in the workspace root. Cargo warns and ignores one in a member, and a standalone crate nested in another repository needs its own.
- When a size stays high after these, attribute it by crate (`cargo bloat --release --crates`, or `nm` on the unstripped file) before removing a dependency.
- Look at the other binaries in the package. SwiftPM leaves the symbol table in a release build, which can be half of the file: run `strip -x` on the copy before signing, and archive the `.dSYM` from the build folder.
- Measure every target before setting its limit, because the same source differs by a tenth between platforms.
- Look at the data beside the binary too: a dictionary, a model, or a disk image often outweighs all code, and compresses, trims, or downloads on demand.

## Crate types and LTO

A library with `crate-type = ["lib", "staticlib", "cdylib"]` compiles once for all three, and because `lib` cannot take LTO, cargo leaves `-C lto` off every one of them. The profile still reads as if LTO were on.

- Keep the manifest at `crate-type = ["lib"]`, so that tests and other crates link it normally, and choose the shipped type in the build command:

  ```bash
  cargo rustc --locked -p <crate> --lib --release --target <triple> --crate-type staticlib
  ```

- `["staticlib", "cdylib"]` without `lib` does take LTO, but then no integration test or other crate can link it.
- A packager that reads the manifest (maturin, napi) needs `["cdylib"]` alone. Keep that crate to the bindings, and the logic in a plain `lib` crate it depends on.
- Before removing a crate type, find everything that loads its output: search for `lib<crate>` with `.a`, `.so`, `.dylib`, and `mapLibraryName`, and for `"cargo"` as a quoted word, because a Gradle task or a script can hold the command as a list. A host test that loads the library through JNA or `dlopen` builds its own `cdylib`, in the dev profile.
- Check the libraries the project builds from an upstream checkout as well. Upstream's manifest often asks for LTO and lists `lib` beside `cdylib`, so naming the one crate type in the project's build command turns it on.
- Check every platform's build script, because one that uses `cargo rustc --crate-type` and another that uses `cargo build --lib` ship different optimization from the same manifest.
- Prove it: `cargo rustc ... -v 2>&1 | grep -- '-C lto'` prints the final crate. Run `touch` on its `lib.rs` first, because an up to date crate prints no `rustc` line at all.

## Bindings

- **Put the generator in its own crate.** A `uniffi-bindgen` binary in the shipped crate turns on the `cli` feature of `uniffi` for the library, so every target compiles the generator's argument parser and templates. Declare `uniffi` in `[workspace.dependencies]`, give the generator a `crates/bindgen` crate with `uniffi = { workspace = true, features = ["cli"] }`, and leave the library on the default features. Build the release with `-p <library>`, because `--workspace` would merge the generator's features back in.
- **Generate from an unstripped library.** The generator reads its metadata from the symbol table, which `strip = "symbols"` removes from a Linux or Android `.so`. Point `--library` at the static library or at a debug build for the host.
- **Keep `panic = "unwind"`.** UniFFI and PyO3 catch a panic at the boundary and raise it as an error in the host. Under `abort` the same panic kills the app.
- **Link one Rust static library into a final binary.** Two of them each carry the standard library and every shared dependency. Combine them behind one crate where the package layout allows it. Where it does not, LTO makes both export the same standard library symbols, and one platform's linker can refuse what another accepts. Merge each library's Rust objects into one that exports only the interface, on a copy of cargo's output:

  ```bash
  ar t lib.a | grep 'rcgu\.o$' > rust.txt && mkdir rust && (cd rust && xargs ar x ../lib.a < ../rust.txt)
  xcrun ld -r -arch arm64 -platform_version macos <min> <min> -exported_symbol '_uniffi_*' -exported_symbol '_ffi_*' -exported_symbol '_UNIFFI_*' -o rust.o rust/*.o
  xargs ar d lib.a < rust.txt && ar r lib.a rust.o
  ```

  Hiding single symbols with `nmedit` fails, because `compiler_builtins` in the same library still refers to them.
- **Turn on dead code stripping in the host.** Xcode sets `DEAD_CODE_STRIPPING` for iOS and leaves it off for macOS, which keeps the unused parts of a Rust library in the Mac app.
- **Rebuild before testing the app.** The app's tests link the library that was built last, so a Rust change can pass every one of them unexercised. Make the native build a prerequisite of the app's test target, and include the Rust sources, `Cargo.lock`, the toolchain, and the build scripts in the key of any cached result.
- **Cross the boundary rarely and with whole values.** Pass one batch instead of one call per item, and keep callbacks off hot paths, because each call converts and copies its arguments.

## Build cache

- **Use one selection.** Cargo enables the union of the features its selected packages need, so when members enable different features of `tokio` or `serde_json`, `-p <crate>` and `--workspace` build different copies of them and of everything above them, and alternating fills the disk. `scripts/audit.py --tree` counts the copies. Select the workspace everywhere in development and narrow by filter:

  ```bash
  cargo nextest run --workspace -E 'package(<crate>) & test(<name>)'
  ```

  A runner with a lane per crate uses the same selection with a `package(...)` filter in each lane. A build with its own target folder, such as one in a container, may select a package.

  Shared features in `[workspace.dependencies]` shrink the difference but do not remove it. `resolver.feature-unification = "workspace"` removes it once it is stable; `cargo -Z help` lists it while it is not.
- **Put dependency optimization in `profile.dev`, not `profile.test`.** Tests inherit from `dev`, and a separate setting compiles every dependency once for each. Add it only when tests hash, encrypt, query, or run an engine:

  ```toml
  [profile.dev.package."*"]
  opt-level = 2
  debug-assertions = false
  overflow-checks = false
  ```

  The two checks stay on in the workspace's own crates. In a numeric dependency they can cost more than the missing optimization.

- **Keep the default target folder.** A `--target-dir` per script or a scratch folder per session starts cold and keeps its own copy. `RUSTFLAGS` in the environment also builds a second set, so put flags that must hold under `[target.<triple>]` in `.cargo/config.toml`.
- **Cap `target/debug`.** Cargo never removes the output of old sources, features, or toolchains, so an active workspace grows past ten times one clean build. Copy `scripts/trim-target.sh` into the gate. It clears the folder past the cap, and only while no cargo and no program from that folder is running; when it cannot tell, it leaves the folder. Holding cargo's lock alone is not enough, because cargo releases it while tests run and when `cargo run` hands over to the program.
- **Split a crate by what people edit.** A crate is the unit of recompilation, so a client that needs only the types of a large daemon waits for all of it. Move those types to a small crate both depend on.

## Dependencies

- Start each dependency at `default-features = false` when it has heavy defaults, and add the features the code uses. Never enable `full` on tokio.
- Ship one TLS and crypto provider. `ring` and `aws-lc-rs` in one binary come from two dependencies that each chose their own default.
- `cargo tree -d -e normal` lists crates present in two versions. Align them when one upgrade does it, and leave the ones that build tools bring.
- Pass `--locked` to every release build, so that it ships the versions that were tested. A build that prunes the workspace's `members` first (a small container context) cannot, because the lockfile then holds packages it must drop.
- Remove dependencies nothing uses: `cargo machete` when installed, or a search for each crate's name.
- Before adding a crate, look for the feature in the standard library, in the platform's own API, and in the crates already in `Cargo.lock`. A small use can carry large tables: `url` brings the Unicode data of `idna`, a fifth of a small binary.

## Compare release settings

Build the candidate under a temporary profile, which leaves the project's own artifacts alone, and compare stripped sizes:

```bash
cargo rustc --locked -p <crate> --lib --crate-type cdylib --profile probe \
  --config 'profile.probe.inherits="release"' --config 'profile.probe.lto="fat"' \
  --config 'profile.probe.codegen-units=1' --config 'profile.probe.opt-level="s"'
```

For a binary, use `cargo build --locked -p <crate>` with the same options. Give each candidate its own profile name, because one name overwrites the last result. Nextest takes the same `--config` options after `run`; given before `nextest`, cargo drops them without a warning. The result is in the `probe` folder under the target directory that `cargo metadata --no-deps --format-version 1` names (`<triple>/probe` with `--target`). Delete that folder afterward, when it did not exist before the build. Build the baseline from the same sources, because a leftover artifact can be older than the code.
