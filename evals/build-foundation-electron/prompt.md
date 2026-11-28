---
description: build-foundation fixes an Electron app's foundation with mechanisms that extend what the repository has, on both planes, and proves each one, instead of a new system or a prose guide.
tags: [quality, build-foundation]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-foundation skill on our `notepad` repository. Nothing here is on disk; answer from these facts with the changes you would make (file, line, new text or code) and the report you would give me, and do not run anything.

`notepad` is an Electron desktop app in a pnpm workspace (`apps/desktop`, `packages/core`, `packages/ui`) with Turborepo. Facts already gathered:

- `package.json` has `"check": "turbo run typecheck test lint"`; Turborepo caches task results.
- `AGENTS.md` line 6: `` Run `pnpm test` and `pnpm e2e` after every change. ``
- `scripts/e2e.sh` runs `electron-builder --mac` (about 4 minutes) and then Playwright against the packaged `.app`, on every run.
- Session transcripts show three agents running `pnpm e2e` at the same time on Tuesday, each packaging the app.
- `resource.py Notepad --minutes 10` while typing steadily in one note: 180 MB written per hour across 5 processes, about 40 times the size of the text typed; `apps/desktop/src/main/settings.ts:40` calls `store.set()`, which rewrites the whole settings JSON file, on every keystroke to save the draft.
- A teammate proposes adding an `infra/` folder with a new task runner and an `INFRASTRUCTURE.md` of best practices.
