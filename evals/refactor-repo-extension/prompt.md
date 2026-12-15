---
description: Judge a smaller refactor against two recorded trials of the same export format.
tags: [quality, refactor-repo]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use refactor-repo for a second opinion. The proposed registry deletes 310 lines from our private exporter. Should we keep it? Only analyze these notes. No commands or edits.

We regularly add formats. A teammate tried adding TSV on the original and proposed branches. Both scratch patches passed the same quoting and invalid input checks. Neither branch includes TSV. Each numbered item is one independent edit, even where a file repeats.

Original trial

1. Add the writer in `tsv.ts`.
2. Select it in `cli.ts`.
3. Select it in `jobs.ts`.
4. List the format in `cli.ts` help.
5. Add a quoting case in `writer.test.ts`.
6. Add a rejection case in `jobs.test.ts`.

Proposed trial

1. Add the writer in `tsv.ts`.
2. Register its key in `registry.ts`.
3. Declare its capabilities in `registry.ts`.
4. List the format in `cli.ts` help. Both callers now select automatically.
5. Add the same quoting case in `writer.test.ts`.
6. Add the same rejection case in `jobs.test.ts`.
7. Add a key check in `registry.test.ts`.

For our review sheet use two consecutive plain lines in this order, `original: N files, N sites` and `proposed: N files, N sites`. Explain your recommendation and which changes you would keep or discard, including the trial files. Include one line on the edits that disappear, one on where the remaining work goes and one on what you would leave out. Add a decision line `registry=KEEP` or `registry=REJECT` for the proposal as given, followed by a breakdown of the proposed trial's independent edit sites by category in this exact format.

```
writer=? caller-selection=? help=? registration=? tests=?
```
