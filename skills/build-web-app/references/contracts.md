# Select a contract per consumer

| Caller | Starting point | Proof |
| --- | --- | --- |
| Server code in the operation's process | Call the operation directly | Exercise the rule without transport |
| Browser code released with its server | Reuse the framework's server functions or typed client | Compile a real call and check a deliberately invalid argument is rejected |
| Installed app, remote hub or external SDK | Keep a documented wire contract such as HTTP with OpenAPI | Run the oldest supported client against a candidate response |
| Local helper in another process | Use the platform's IPC mechanism if both endpoints support it | Exercise disconnect and reconnect |
| File transfer, stream or callback | Preserve the protocol's status, body, delivery and restart semantics | Interrupt a transfer or replay a delivery |

Choose the database adapter independently. A cloud relay and local HTTP can carry one operation. Check both transports. Avoid adding a database process just to make a browser call typed.

## Define the exchanged values

1. Locate the authoritative definition for method, path, parameters, encoding, success variants and public errors. Derive types and validators where possible. Keep private columns out of the response. Share fixtures across languages when generated types would change a client's dependency contract.
2. Validate input before acting and decode untrusted responses before caching or using fields. Check the expected status, content format, envelope and payload for that operation. If a comparison requires a complete set, reject a partial payload. Show partial results only when the product permits them and clearly mark omissions. Keep malformed data distinct from an empty success (seen: an HTML sign-in page returned with status 200 reached the result view).
3. Map transport failures, invalid payloads and business rejections to distinct actionable states. Preserve documented status and stable error codes. Exercise a known duplicate through the real handler after changing drivers, including wrapped constraint errors.
4. For independent releases check both upgrade orders that can occur. Compare absent fields, explicit nulls, new enum values and unknown fields against actual decoders. Preserve meaningful old behavior or negotiate a supported capability.
5. Verify type inference at the final assembled router. A generic response assertion can typecheck an invalid endpoint. Pair a valid client call with a negative compile check and a malformed response fixture.
