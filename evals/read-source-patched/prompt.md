---
description: A local dependency patch changes the answer at the same published version.
tags: [quality, read-source]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the read-source skill. Can we turn retries off by setting `attempts: 0` in our worker today? A teammate tried it in a fresh install and saw three attempts. Give me a short answer for our project. Nothing is on disk here. The following excerpts are all the evidence, so do not run anything or look online.

The worker calls `count(options)` from the root export of `relay-kit`. Our lockfile resolves `relay-kit@2.4.1` with patch `patches/relay-kit.patch`. Our installed package.json maps the root export to `dist/index.js`. At tag v2.4.1, `src/retry.ts:14` and the unmodified published build use `return options.attempts || 3`. The default branch now uses `Math.max(1, options.attempts ?? 3)`. The patch replaces the operator on the return line. From our worker's installed `node_modules/relay-kit/dist/index.js`:

```js
87  export function count(options) {
88    return options.attempts ?? 3
89  }
```
