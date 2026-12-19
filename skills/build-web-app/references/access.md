# Trace effective access

- Name the authenticated actor and the resource's current owner. Distinguish human sessions, scoped machine credentials and delegated work. Resolve authority from trusted state for each operation.
- Record who can read, change and transfer the resource. Specify how inherited and direct grants combine. Keep authorization in the shared server operation so a second adapter cannot omit it.
- Scope lookups, joins, search, totals, exports, uploads and downloads to the permitted resource set. Check the parent relationship when both parent and child identifiers arrive in a request.
- For a move, verify authority on both sides and destination uniqueness before changing ownership. Apply the new ownership and associated policy changes atomically. Preserve identity, history and direct grants only according to the product contract.
- Recompute access after revocation or transfer. Invalidate affected client state, reconcile subscriptions and recheck delayed work before exposing protected data. Test with an already open session as well as a fresh request.
- Bound invitation and credential lifetimes according to policy. Keep server secrets out of browser bundles, URLs, logs and persisted drafts. Verify the intended recipient and scope when redeeming an invitation.
- For user files, check content limits, ownership, storage visibility and expiry independently of the upload control. Follow copies into previews, exports and cleanup.
- Prove denials with isolated identities at the service boundary. Verify a refused mutation left no data or queued side effect. Keep an allowed control beside each denial so a broken endpoint cannot pass as a permission check.
