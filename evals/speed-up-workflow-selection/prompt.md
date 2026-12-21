---
description: Diagnose why a scoped check fans out without losing runtime, type or fixture coverage.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use speed-up-workflow. Can we ship this local check optimization? Give the smallest correction and your acceptance plan from these records only. Do not run tools beyond reading the skill.

The same edit to `core/session.ts` took 240 seconds before and 19 seconds after. The first run had no result cache and one worker. The second had a warm cache and eight workers. The old selector followed every import and every file in a fixture's directory. The patch ignores type imports in every stage, ignores files named `*.test.ts` as dependencies and records only direct imports in cache keys.

* All 800 desktop tests run setup. Its only link to session is an erased type import for a checked declaration. The desktop type check uses the same dependency graph as test selection.
* Only `panel.test.ts` among the desktop tests runs `bridge.ts`, which calls the session formatter at runtime.
* A separate `reader.test.ts` reads the text of exactly `panel.test.ts` as a sample and asserts its leading comment contains a valid project identifier. It never runs or compiles that text. Other siblings are unrelated. An edit to the formatter leaves the sample bytes alone.

What should be selected for the formatter edit and for a text edit to the sample? What speedup can we claim? Start with two lines of four bits each. In order the bits mean run desktop type checking, run the panel test, run the reader test and run unrelated siblings. Use 1 for selected and 0 for excluded. Both files are checked TypeScript inputs.

Then show what has to invalidate each cache. For each line give three bits in this order: the session module's runtime implementation, the exact sample bytes, an unrelated sibling's bytes. Use 1 for required and 0 for irrelevant.

Record the acceptance checks you would actually perform. For each of three independent edits to the formatter output, the sample identifier and the declaration used by setup, give the consumer you expect to fail. Use P for panel, T for type checking, R for reader or N for no failure. Enter the three letters without separators. Use WARM or COLD for the initial result cache before each fault and FULL or SCOPED for the independent comparison. Explain the mutations and how to isolate them. Use plain text and keep the whole reply under 220 words.

```
formatter=????
sample=????
panelCache=???
readerCache=???
failures=???
cache=? comparison=?
```
