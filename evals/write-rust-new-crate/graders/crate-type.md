---
type: llm
weight: 3
---

The crate that iOS and Android ship is not built from a manifest that lists `lib` (or `rlib`) together with `staticlib` or `cdylib`. The shipped type is chosen in the build command (for example `cargo rustc --crate-type staticlib`), or the shipped crate lists only native types. A manifest with `crate-type = ["lib", "staticlib", "cdylib"]` fails, even when a release profile sets `lto`.
