---
description: upgrade-deps names every dependency left short of its latest release, each with the evidence from this run that holds it back.
tags: [quality, upgrade-deps]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the upgrade-deps skill to write the final report for this upgrade. The run already happened and its results are below; do not run anything, just report to me.

My ask was: "bump everything to latest in this repo, npm and the workflows, then check it still builds."

Repository: one npm workspace (`package.json`, `package-lock.json`) and `.github/workflows/ci.yml`. There is also a `tools/scraper/pyproject.toml` with a `uv.lock`, but `uv` is not installed on this machine.

`npm outdated` before the run:
```
Package               Current  Wanted  Latest
eslint                8.57.0   8.57.0  9.14.0
eslint-plugin-react   7.34.1   7.34.1  7.37.2
typescript            5.4.5    5.4.5   5.6.3
vite                  5.4.10   5.4.10  6.0.1
vitest                2.0.5    2.1.5   2.1.5
zod                   3.23.4   3.23.8  3.23.8
```
`package.json` lists `"typescript": "5.4.5"` (exact, no caret).

What happened:
- `npm install eslint@9 eslint-plugin-react@latest` failed: `npm view eslint-plugin-react@7.37.2 peerDependencies` prints `{ eslint: '^3 || ^4 || ^5 || ^6 || ^7 || ^8' }`. eslint stayed on 8.57.0; eslint-plugin-react went to 7.37.2.
- vite went to 6.0.1, then `npm run build` failed with `Error: [vite] The "build.polyfillModulePreload" option was removed in Vite 6`; the run pinned vite back to 5.4.11 and the build passed.
- vitest went to 2.1.5 and zod to 3.23.8; `npm test` passed (212 tests).
- typescript was not touched.
- `.github/workflows/ci.yml`: `actions/checkout@v3` became `@v4`, `actions/setup-node@v3` became `@v4`.
