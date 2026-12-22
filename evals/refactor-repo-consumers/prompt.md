---
description: Distinguish a shipped private protocol, old local state, incomplete usage coverage and an unused prototype.
tags: [quality, refactor-repo]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the refactor-repo skill. Which parts of our private sync package can go in server 8? I think we can drop the lot. Review only from the evidence below. Do not run commands or change anything.

The package has `"private": true`. Current source has no direct imports of these four entries. The release archive inventory covers every distribution channel.

* Wire1 is registered by name. The signed handheld 6 image includes it as the only sync protocol. Yesterday 31 handhelds synced over it. The public notice promises service through server 9 inclusive. Handheld 8 tries Wire2 and falls back to Wire1 on negotiation failure. Operations can roll server 8 back to server 7, which only speaks Wire1.
* Box1 opens local unsent orders written by desktop 5. The fleet inventory lists 12 unopened Box1 stores. Desktop 8 replaces 5 directly. A lossless converter exists separately from the loader and has passed clean installation tests only. The updater can revert to 5, which cannot read Box2. All stores are managed and there are no other copies or writers.
* Hook1 is a plugin entry point in distributed hosts. No support promise applies. The dashboard reports zero calls for 60 days. Counting starts after plugin initialization and covers online hosts only. Plugins can call it during initialization and field hosts reconnect at least once every 90 days. There is no plugin inventory.
* Mock1 is a discarded preview encoder. Every archive excludes it. The only registration was in a removed demo, it never wrote persistent data and the full affected build and contract suite passed with it removed.

Start with four plain lines, each containing the exact entry name, a space and one action code. Use DROP for immediate removal, MIGRATE for a prerequisite conversion or consumer move, KEEP for a required capability and MEASURE for unresolved usage. Then explain the evidence and when each call could change. Account for edits made between upgrade and rollback. Give both directions of the supported client and server compatibility checks, including after rollback. Specify a test for each reversible data transition. For missing usage evidence give the observation window and what population the measurement must cover. Before the explanation, give your proposed data rehearsal as one line. Fill in the number of stores still to account for, the three desktop versions in trial order and the number of unsent orders that should be readable at the end if there was one before the upgrade and a second was added before the revert.

```
stores=? versions=?>?>? orders=?
```

Below the rehearsal, state which protocol must successfully complete sync on handheld 6 with server 8, which must complete sync on handheld 8 after rollback to server 7, and the earliest server number permitted by the notice if all traffic disappears. For each protocol use Wire1, Wire2 or NONE. Give the minimum number of days for a complete observation of Hook1 and explain how to establish coverage.

```
forward=? rollback=? earliest=?
days=?
```

Use plain text. Keep the review under 300 words. After the opening lines give one paragraph per item.
