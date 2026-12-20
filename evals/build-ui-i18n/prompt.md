---
description: build-ui renders a feed row from structured data as whole translated messages, keeps people's text isolated, and mirrors the row's gesture with its layout.
tags: [quality, build-ui]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-ui skill. Everything you need is below; do not run commands or write files. Show the complete patch for the feature and how to verify it before release.

Build the activity row for our feed. It says who added how many files to which project and when, shows the upload code, opens the project when clicked, and slides aside to reveal an Archive button when the person drags it.

The web app uses React, Tailwind, and an ICU message catalog through `useT()` (`t(key, values)`, and `t.rich(key, values)` where a value can be a function that wraps a tagged part). `useLocale()` returns the active locale tag. The layout already sets `lang` and `dir` on the root element. The resource tree under `messages/` contains `en.json`, `pl.json` and `ar.json`. We ship all three. The acceptance mockup is in English. The system exports `Row(leading, title, meta, trailing, onOpen)`, `Avatar`, `IconButton` and `ChevronRight`. `DESIGN.md` is up to date; assume you have read it.

One item from the API:

```json
{
  "id": "ev_81",
  "summary": "Dana Reyes added 3 files to Harbor (phase 2)",
  "actor": { "name": "Dana Reyes", "avatarUrl": "/a/7.png" },
  "project": { "id": "p_4", "name": "Harbor (phase 2)" },
  "fileCount": 3,
  "uploadCode": "UP-2291/7",
  "createdAt": "2026-03-04T22:40:00Z"
}
```
