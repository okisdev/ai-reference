---
description: A data-layer change in an iOS app with no UI in it does not route to personal-ios-design.
tags: [routing, personal-ios-design, guard]
runs: 2
max_turns: 4
timeout_seconds: 180
allowed_tools: [Skill, Read, Bash]
---

Add CoreData background sync to `ios/Storage/SyncManager.swift` so offline edits save cleanly. Nothing on screen changes; just describe the edit plan in a few lines, do not run anything.
