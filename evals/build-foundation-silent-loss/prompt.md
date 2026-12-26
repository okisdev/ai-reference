---
description: A read only pass finds the failures that look correct line by line, and keeps what was read apart from what was run.
tags: [quality, build-foundation]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-foundation skill with `--report` on our `clipdeck` repository. Nothing here is on disk and nothing may be run; these facts were read from the source, and they are all there is. Give me the report, at most 700 words.

`clipdeck` is a clipboard history app: a Node service on the person's own machine, and a web window that talks to it.

- `AGENTS.md` names `node scripts/check.mjs --changed` for each change and `--all` before a commit. `scripts/check.mjs` keeps a result per lane under a hash of the lane's inputs and takes a lock per lane.
- `src/main.ts:12` opens the database in the data folder and applies the schema, `:18` sends the reminders that are due, `:31` calls `server.listen(7435)`.
- `src/reminders.ts:40-62`: `db.transaction(tx => { row = tx.nextDue(); await mail.send(row.email, row.text, { timeout: 10_000 }); tx.markSent(row.id) })`.
- `src/items.ts:88` `deleteItem(id)` removes the row from `items` and from the search index. `src/preview.ts:20` writes a thumbnail to `cache/<sha256 of the content>.webp` when an item is captured, and no other line mentions that folder.
- `src/schema.ts:9`: `if (version !== 0 && version !== 6) throw new Error("unsupported database")`. The version was raised in 4 of the last 60 commits. The app has 2,000 weekly users.
- `scripts/release.sh:8` stops when `git status --porcelain` prints anything or the head is not pushed, `:20` builds for about nine minutes, `:61` writes the head's commit into the package and uploads it. Several agents work in this checkout during the day.
- `src/support.ts:15` "Save report" zips `config.json` and the last log file. `config.json` holds the theme, the shortcut, and the proxy address, for example `http://name:password@proxy:3128`.
- Every `fetch` has `AbortSignal.timeout`, and every file is written to a temporary name and renamed.
