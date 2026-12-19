# Design the journey across visits

## Choose a destination

- Resolve explicit invitations, return paths and resource links first. Preserve the intended destination across authentication and recheck access. Show a useful denial for an inaccessible explicit link.
- At a neutral entry restore the last successfully opened destination for this account only if still allowed. With missing or blocked storage, a deleted resource or a revoked grant, use the sole eligible choice, a chooser or first setup as applicable. Keep a deliberate directory visit reachable. Never record a pending or failed navigation as the last visit.
- Give a first visit the shortest route to real value. Defer profile details, invitations and advanced options until needed. On return offer continuation, not the welcome flow. When capabilities change, preserve old links and explain the change where it affects the next action.
- Use inline edits for one value, a popover for brief context and a dialog or sheet for a short detour. Give long, shareable or resumable work a destination. The first project can need a setup page while the next one needs a dialog. Share validation and creation logic. On cancel restore focus, input, filters and position. On success identify the created object and make the next action clear.
- Count actions for one task and for a realistic batch. Expose high frequency commands at the object, with keyboard access, search or bulk operations where they remove repeated work. Keep infrequent administration discoverable without making it part of setup.

## Choose the waiting state

| Situation | Visible behavior | Check |
| --- | --- | --- |
| No eligible result yet | Paint stable chrome. Delay shaped placeholders according to the design system and reserve final dimensions | A fast response never flashes a skeleton |
| Same scope navigation or filtering | Acknowledge input immediately. Keep the authorized result with its own identity until the destination is ready | No intervening blank, skeleton, displaced control or action targeting a different record |
| Failed or timed out navigation | Restore the last selection and URL with retry, or show an error under the new destination | Reload and Back agree with the visible state |
| Background refresh | Keep usable content, show freshness or a local updating signal when useful | A failed refresh preserves safe data and provides retry |
| New account, tenant or lost rights | Remove previous private content and actions immediately. Show neutral chrome while resolving access | No old record in a later frame, accessible name, history restoration or replayed response |
| Save or delete | Mark the affected command busy, reconcile the result and keep the rest usable | No double action. A conflict retains input and offers resolution |
| Import or other long work | Show real stage or progress, cancellation where supported and a way to return | Reload leads to the same job and outcome |

## Make the next action possible

- Distinguish no records, missing setup, waiting for first data, filtered results, empty date range, denied, failed, expired and completed. Offer the corresponding action, such as clear filters, reconnect or retry. Do not turn a failed read into a creation prompt.
- Match interruption to consequence. Place routine success where attention already is. Keep actionable failures visible. Offer undo where reversal is real and name the scope and irreversible loss before confirmation. Announce status accessibly without stealing focus.
- Test a narrow layout, keyboard order, assistive names, reduced motion and large text. Try long translations, local date and number formats, currency precision and a day boundary. Preserve the task when controls move on small screens.
- For interruptions, define what survives offline work, expiry, browser history and concurrent tabs. Save drafts only when permitted. Separate recovery from overwriting a newer revision.
- For collected data, explain purpose and recipients before asking for access. Trace supported import, export, archive, transfer, member removal, account closure and recovery paths to the copies they affect. Show limits, retention and what cannot be undone. Keep diagnostic sharing voluntary and redact private values.
