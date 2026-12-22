# Cross a process or audience boundary

## Errors and shared values

- Render a code with the current resources, even when the message was raised before a language switch. Never display arbitrary exception text or classify a failure by its punctuation.
- Check the oldest decoder before adding fields. If it rejects unknown fields, negotiate a new representation and preserve the exact old shape. Otherwise add codes beside the released fields before migrating readers.
- Test an old reader, a new reader against old responses, and an unknown future case. Do not guess an exact code from unstable prose.
- Preserve the raw enum value for commands, search filters, keys, telemetry, and stored records. Keep user project names, source code, model names, and logs verbatim even when a string resembles a message.

## Messages to a recipient

- **Verification the person started:** use the current flow's choice.
- **Password recovery:** honor a known recipient preference, with a documented fallback to the request. Keep the public response the same whether or not the address exists.
- **Invitation:** use an existing invitee's preference before the sender's. For an unknown recipient, choose an explicit invitation language or the documented product fallback. Never infer it from the address.
- **Group:** resolve each delivery independently.
- **Subscribed report:** honor the subscription setting.
- **Staff acting for a customer:** use the customer's receipt preference and documented fallback, independently of the staff device.
- **Delayed job:** decide whether the promise fixes the language at creation or uses the recipient's latest choice at delivery, and make retries honor that decision. Record the template version and the facts sent, and keep the sent artifact itself where an exact historical copy is required.

Resolve the whole template per recipient, including the subject, preheader, plain body, links, and landing pages. Keep the destination, token, expiry, and authorization unchanged across translations. Verify with a local capture sink.
