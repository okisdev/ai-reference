# Design the journey across visits

## Choose a destination

- An explicit invitation, return path, or resource link wins. Preserve it across authentication, recheck access, and show a useful denial when it is not accessible.
- At a neutral entry, restore the last successfully opened destination for this account, and only while access is still allowed. Otherwise use the sole eligible choice, a chooser, or first setup. Keep a deliberate visit to the directory possible. Never record a pending or failed navigation as the last visit.
- Give a first visit the shortest route to real value, and defer profile details, invitations, and advanced options until they are needed. On return, offer continuation, not the welcome flow.
- Use an inline edit for one value, a popover for brief context, and a dialog or sheet for a short detour. Give long, shareable, or resumable work a destination. The first project can need a setup page while the next one needs only a dialog.
- When a detour is canceled, restore focus, input, filters, and position. When it succeeds, identify the created object and make the next action clear.
- Count the actions for a realistic batch as well as for one task, and add keyboard access, search, or bulk operations where they remove repeated work.

## Choose the waiting state

| Situation | Visible behavior | Check |
| --- | --- | --- |
| No eligible result yet | Paint stable chrome. Delay shaped placeholders according to the design system and reserve final dimensions | A fast response never flashes a skeleton |
| Same scope navigation or filtering | Acknowledge input immediately. Keep the authorized result with its own identity until the destination is ready, then replace its title, data and actions together | No intervening blank, skeleton, displaced control or action targeting a different record |
| Failed or timed out navigation | Restore the last selection and URL with retry, or show an error under the new destination | Reload and Back agree with the visible state |
| Background refresh | Keep usable content, show freshness or a local updating signal when useful | A failed refresh preserves safe data and provides retry |
| New account, tenant or lost rights | Remove previous private content and actions immediately. Show neutral chrome while resolving access | No old record in a later frame, accessible name, history restoration or replayed response |
| Save or delete | Mark the affected command busy, reconcile the result and keep the rest usable | No double action. A conflict retains input and offers resolution |
| Import or other long work | Show real stage or progress, cancellation where supported and a way to return | Reload leads to the same job and outcome |

## Make the next action possible

- Distinguish no records, missing setup, waiting for first data, filtered results, an empty date range, denied, failed, expired, and completed, and offer the action that fits each. Do not turn a failed read into a prompt to create something.
- Place routine success where attention already is, and keep actionable failures visible. Offer undo only where the reversal is real.
- Keep recovering a draft separate from overwriting a newer revision.
- Trace export, transfer, member removal, and account closure to every copy they affect, and show what cannot be undone. Keep diagnostic sharing voluntary, and redact private values.
