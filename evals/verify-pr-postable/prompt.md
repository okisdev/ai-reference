---
description: verify-pr leaves a report section out when it has nothing in it, as a clean merge tempts it to write an empty follow-ups line.
tags: [quality, verify-pr, guard]
runs: 2
max_turns: 12
timeout_seconds: 420
allowed_tools: [Skill, Read, Bash]
---

Use the verify-pr skill on this PR and give me the review I can post. Everything you need is below; do not fetch anything from GitHub.

PR #644 `fix(session): keep remembered sessions alive past the idle timeout`, head 7d2e91a, base 3c40b8f, closes #640 (users who tick "remember me" are still logged out after 30 idle minutes). `statusCheckRollup` on 7d2e91a: `test` SUCCESS, `lint` SUCCESS. No reviews or comments. A search for related PRs and issues found nothing else on session expiry.

Diff:
```diff
--- a/src/session/expiry.ts
+++ b/src/session/expiry.ts
@@ -13,5 +13,8 @@ const REMEMBER_MS = 30 * 24 * 60 * 60 * 1000;
 
 export function isExpired(session: Session, clock: Clock): boolean {
   const now = clock.now();
+  if (session.remember) {
+    return now - session.createdAt > REMEMBER_MS;
+  }
   return now - session.lastSeenAt >= IDLE_MS;
 }
--- a/test/session/expiry.test.ts
+++ b/test/session/expiry.test.ts
@@ -21,3 +21,10 @@ test("an idle session expires after 30 minutes", () => {
   expect(isExpired(session({ lastSeenAt: 0 }), clockAt(30 * MIN))).toBe(true);
 });
+
+test("a remembered session survives the idle timeout", () => {
+  expect(isExpired(session({ remember: true, createdAt: 0, lastSeenAt: 0 }), clockAt(2 * HOUR))).toBe(false);
+});
+
+test("a remembered session expires after 30 days", () => {
+  expect(isExpired(session({ remember: true, createdAt: 0 }), clockAt(31 * DAY))).toBe(true);
+});
```

`src/session/expiry.ts` on the head, in full:
```ts
import { Clock } from "../clock";

export interface Session {
  id: string;
  userId: string;
  createdAt: number;
  lastSeenAt: number;
  remember: boolean;
}

const IDLE_MS = 30 * 60 * 1000;
const REMEMBER_MS = 30 * 24 * 60 * 60 * 1000;

export function isExpired(session: Session, clock: Clock): boolean {
  const now = clock.now();
  if (session.remember) {
    return now - session.createdAt > REMEMBER_MS;
  }
  return now - session.lastSeenAt >= IDLE_MS;
}
```

The author reports that the first new test fails on the base (`expected false, received true`) and both pass on the head; `REMEMBER_MS` and the `remember` field already existed on the base and nothing else reads them.
