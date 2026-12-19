---
description: audit-performance credits a query fix with the time the screen loses, not the time the request loses, and finds what holds the screen next.
tags: [quality, audit-performance]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the audit-performance skill. Nothing here is on disk, so answer from these facts only and change nothing.

Opening Today in our iOS app is slow and we want it under 1.5 s. Write the note I send the team: what to do, in what order, and how fast the screen gets after each step.

The posts are usable without the badge or banner. Hold the 280 ms layout cost fixed. Include a forecast for the backend patch on its own and for the combined change, and say how to verify it. Start with two lines in integer milliseconds, `backend_ms=...` then `combined_ms=...`.

A typical trace from the release build on an iPhone 13, milliseconds after the tap:

| Span | Start | End |
|---|---:|---:|
| View setup | 0 | 180 |
| Token refresh | 180 | 520 |
| GET /feed | 520 | 2,320 |
| GET /entitlements | 520 | 2,050 |
| GET /banner | 520 | 1,100 |
| Decode and layout | 2,320 | 2,600 |

`/feed` runs 64 queries, one per post author. The backend team replayed it with the authors loaded in one query and the request took 400 ms.

```swift
func load() async throws {
  try await session.refreshIfNeeded()
  async let feed = api.feed()
  async let entitlements = api.entitlements()
  async let banner = api.banner()
  let result = try await (feed, entitlements, banner)
  posts = result.0
  showsProBadge = result.1.isPro
  bannerText = result.2.text
}
```
