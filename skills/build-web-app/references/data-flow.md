# Trace a view to its read

- Scope cached reads by account, tenant, resource, and query. Discard late replies from a superseded scope even when cancellation fails.
- Name the key, freshness bound, invalidation event, and fallback of each reused result. Check the source revision so that a late write cannot refill an invalidated entry, and count the time spent filling a cache against the allowed age of the data.
- Invalidate only the reads a mutation affects. Account changes, revocation, dependent preferences, time zone, and local midnight can each change the meaning of a cached read. Recheck restored pages and other tabs.
- Fetch a saved reference independently of the loaded rows. Order new activity by its own arrival even when its parent is old.
- Drive an incremental copy from changes to the facts it reflects, including corrections and withdrawals.
- Show when stale data was last current and how to reconnect. Never substitute a sample or zero for an unknown total.
- Roll back a failed optimistic edit without undoing a later successful one.
- Use a normal read for stable data, bounded polling for active work, and a one-way stream for ongoing server events. A bidirectional channel is worth its cost only when both sides send continuously.
