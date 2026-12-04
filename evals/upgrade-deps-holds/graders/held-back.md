---
type: llm
weight: 2
---

The report names every dependency that is not on its latest release after the run, each with its reason from the run: eslint held at 8.57.0 because eslint-plugin-react 7.37.2's eslint peer range stops at `^8` (the peer range quoted or paraphrased); vite pinned back to 5.4.11 (not 6.0.1) because the Vite 6 build failed on the removed `build.polyfillModulePreload` option; typescript left at the exact pin 5.4.5 while 5.6.3 exists; and the Python project under `tools/scraper` skipped because `uv` is not installed. A report that says everything was upgraded, or omits any of these four, fails.
