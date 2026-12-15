---
description: Judge whether support can recover the current failure across clients and specify how to close the gaps.
tags: [quality, build-foundation]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use build-foundation to review only runtime diagnostics for our offline notebook. Can support trust the reports yet? Give the current pillar rating, the smallest changes and a concise acceptance plan for correctness, privacy and runtime cost. Describe expected results separately from supplied observations. Work from this synthetic handoff only. There is no checkout to inspect or app to run.

All three clients use the same core reporter. It appends the entire exception and request context to a local file on every retry. Support masks known secrets when drawing the preview. The team wants to attach the file automatically on the next connection. A source scan found an export action in every client.

The latest run produced the same error code on every attempt. Desktop reported operation D82. Its saved text file ends with D28. Tablet reported T31 and the reopened report contains T31. Phone reported P44 and the preview shows P44. The tester stopped at the share sheet.

Start with one plain line per client in desktop, tablet, phone order in the form `client | current operation | last operation confirmed in saved file`. Use `unknown` for missing evidence. Follow with the pillar ID and rating on one line. Give a short acceptance matrix. For each of fault reproduction, privacy, disconnected use and sustained load, specify the action, observation point, measurement and failure condition. No sample code. Include the policy for storing and sharing reports, the bounded retry mechanism and the expected evidence after exceeding its limits. Use a brief concrete example of one event traced across the layers. For the load test, use a fixture retaining at most three events. When the queue is idle, write five distinct equally sized events A through E in order with no expiry. Then advance the clock past the retention period. Include two plain lines with the surviving event letters in chronological order or NONE.

```
after writes=...
after expiry=...
```

For the regression test, choose the required coverage using the worksheet below. List every client to exercise in the original client order. Choose one fault source (reporter-call, real-customer, UI-fixture), the final artifact to inspect (preview, reopened-file, share-sheet), the policy (blocklist or allowlist), and the earliest point that enforces it (display, upload, before-storage). The test puts a different synthetic private marker in each of two input fields. List how many markers are acceptable at each observation point. Provide the actions that justify your choices in the acceptance matrix.

```
clients=...
fault=...
artifact=...
policy=...
enforce=...
markers_at_first_write=...
markers_in_export=...
```
