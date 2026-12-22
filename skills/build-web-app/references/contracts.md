# Select a contract per consumer

| Caller | Starting point | Proof |
| --- | --- | --- |
| Server code in the operation's process | Call the operation directly | Exercise the rule without transport |
| Browser code released with its server | Reuse the framework's server functions or typed client | Compile a real call and check a deliberately invalid argument is rejected |
| Installed app, remote hub or external SDK | Keep a documented wire contract such as HTTP with OpenAPI | Run the oldest supported client against a candidate response |
| Local helper in another process | Use the platform's IPC mechanism if both endpoints support it | Exercise disconnect and reconnect |
| File transfer, stream or callback | Preserve the protocol's status, body, delivery and restart semantics | Interrupt a transfer or replay a delivery |

A shared repository does not mean that a client and its server upgrade together. When one operation travels over two transports, such as a cloud relay and local HTTP, check both. Do not add a database process just to make a browser call typed.

- Check the content format, envelope, and payload as well as the status, because a 200 response can still carry a sign-in page or an error body. If a comparison requires a complete set, reject a partial payload.
- Before adding a field, run the actual decoder of the oldest supported client, because a strict one rejects unknown fields. Preserve its exact representation, or negotiate a new one. Check both upgrade orders, including a new client after the service rolls back.
- When generated types would change a client's dependency contract, share fixtures across languages instead.
- Before a callback changes state, verify its source and its delivery identity. Honor the ordering the provider guarantees, and test duplicate, late, and missing events.
- After changing database drivers, exercise a known duplicate through the real handler, because a wrapped constraint error can lose its documented code.
- Verify type inference at the final assembled router, because an assertion about a generic response can typecheck an invalid endpoint.
