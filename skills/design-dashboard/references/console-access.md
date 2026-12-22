# Internal consoles: access, members, secrets, settings

An internal console is gated at login, usually by an email domain. Everything below concerns what happens after that gate.

## Members and roles

- An access rule with one constant row (one domain may log in) gets a read-only line on the members page, never an editor.
- Ship the members page first (login method, second factor, sessions, last sign-in), and defer per-member visibility until a role model exists.
- Capabilities are a fixed code enum and roles bundle them, so only the role assignment is data. Reject a per-user per-permission matrix.
- Authorization lives at one data-layer choke point, where every read and write names its capability, because a route map in a proxy covers neither server actions nor route handlers.
- When a capability is introduced, exercise every existing read that returns names or lists with the lowest capability, and look for a second path to each protected result.
- A missing role row means the least privilege. Bootstrap the first owner row by hand before the access release ships, or the deploy locks everyone out.
- The role command locks owner rows and refuses to demote the last owner, and a role change is an audit event.

## Admin actions and self-serve

- An admin action on customers (approve, reject, revoke) goes into the console that is already gated to staff, never into the customer product behind a new permission layer.
- A self-serve action that belongs to the customer (link a device, rotate a key, connect an integration) goes into the product's own org settings behind the org's existing manage permission.
- Model grants as rows in one generic table keyed by subject and kind, so a new case is a seed row, not a migration.

## Secrets

- A staff-only console reveals a secret on demand, behind its own action, with its own audit event and a logging exclusion. Reveal-once is public SaaS hygiene applied to the wrong boundary.
- Decide the reveal policy before the form exists, because it sets the storage model: a digest only for reveal-once, a digest plus a sealed copy written together for reveal-on-demand. List and detail reads omit the secret either way.
- Secrets live in the organization's secrets manager, never in one built inside the console. Organize them by ownership (shared, then one folder per deployment unit), never by repository or product name, and verify values against the live system before they move.

## Settings surfaces

- A value earns a settings surface only when editing it changes real downstream behavior. Ship a value whose semantics another app's code defines, a hot-path value (a rate limit), or a low-churn display parameter as a constant instead.
- Move things into the console in this order: an existing table with no UI, then code registries and allow-lists, then policy numbers, then copy. Compare a hardcoded allow-list against production before removing it.
- A field the console can edit but another app's code writes is unfinished until the real write path is closed.
- Exactly one repository runs a schema's migrations. The others read through a read-only schema mirror, and read a field the owning app should still interpret through that app's API.
