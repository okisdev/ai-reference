# Trace a view to its read

## Place state

- Keep shareable search, sort, paging and selection in the URL where safe. Test a pasted link, refresh and browser history. Restore the relevant list position on return.
- Keep unsaved edits separate from fetched values. On refresh preserve a draft or expose a conflict. Clear private state when identity or scope changes.
- Keep a server record authoritative across clients. Scope cached reads by account, tenant, resource and query as applicable. Discard late replies from superseded scopes even when cancellation fails.
- Assign reuse to the shortest adequate lifetime, from request memoization to route or client cache, service cache, shared edge cache for public responses or a rebuildable summary. Name each key, freshness bound, invalidation event and fallback. Coalesce concurrent misses per key. Reject late writes to invalidated entries by checking the source revision. Count time spent filling a cache against the allowed age of the underlying data.
- Invalidate only affected reads on mutation. Include account changes, revocation, dependent preferences, time zone and local midnight when those change the meaning. Recheck restored pages and other tabs. Restrict speculative prefetch to safe, likely destinations and measure unused work.
- Choose static output for stable public content, server rendering when the first response must carry current content and client rendering for interactive local work. Check the first response, title, metadata and canonical link for indexed pages. Keep private content out of shared caches.

## Make each query answer one question

- List the fields needed to render the current route. Keep initial identity and navigation reads small. Trace request count, query count and response size on first load, after a mutation and while idle.
- Page a collection by its own stable ordering. Use an unambiguous cursor such as receipt time plus a unique ID. Check ties and inserts between pages for missing or duplicated items.
- Read detail by scoped identity. Fetch saved references independently of loaded rows. Order new activity by its own arrival even when its parent is old. Preserve required context independently of a truncated timeline.
- Filter and count across the eligible collection before paging. Drive incremental copies from changes to the facts they reflect, including corrections and withdrawals.
- Distinguish missing, partial, stale and confirmed empty results. Show when data was last current and a way to resume or reconnect. Never substitute a sample or zero for an unknown total.
- Reconcile optimistic changes to detail, lists and totals with the authoritative response. Roll back a failed edit without undoing a later successful one.

## Match freshness to the task

- Use a normal read for stable data. Refresh on a known change or return when that satisfies the freshness requirement.
- For active work with no notification channel, bound polling to the needed records. Avoid overlapping requests, back off on failures and stop on completion or departure. Reconcile on resume.
- For ongoing server events consider a one way stream. Use a bidirectional channel when both sides need to send continuously. Define a resume position or fetch a fresh snapshot after a gap. Measure the idle cost.
