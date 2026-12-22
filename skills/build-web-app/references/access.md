# Protect shared data

- Resolve the actor, the resource's current owner, and the actor's rights from trusted state on every operation, inside the shared server operation, so that a second adapter cannot omit the check.
- Scope lookups, joins, search, totals, exports, uploads, and downloads to what the actor may see. When a request carries both a parent and a child identifier, verify that the child belongs to that parent, because authorizing the parent alone returns another tenant's child.
- For a transfer, verify the caller's authority over the source and the destination and the item's uniqueness there, then change the ownership and its associated policies in one transaction.
- When an invitation is redeemed, enforce its expiry, its intended recipient, and its scope.
- After a revocation or a transfer, recheck links already issued, queued work, subscriptions, and cached data against the current grants, not against what the session held at sign-in.
- Check the content limits, ownership, visibility, and expiry of a user's file on the server, and follow its copies into previews, exports, and cleanup.
- Test one actor who lost access and one who gained it, through the service, in sessions that were already open. Pair each denial with an allowed control, and verify that a denied change left no record and queued no effect.
