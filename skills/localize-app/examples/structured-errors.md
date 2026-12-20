This migration lets an old client keep reading its error while a new client can redisplay the same failure after a language switch.

After verifying that the released decoder accepts unknown fields, a server adds fields alongside the existing error.

```json
{"error":"Team member limit reached.","code":"MEMBER_LIMIT","params":{"limit":10}}
```

The new client validates the payload at the boundary and keeps the parsed failure in state. Its presenter can run again when the locale changes.

```ts
type Failure =
  | { code: "MEMBER_LIMIT", params: { limit: number } }
  | { code: "UNKNOWN" }

type Messages = {
  full: (limit: number) => string
  unavailable: string
}

function explain(t: Messages, error: Failure) {
  return error.code === "MEMBER_LIMIT"
    ? t.full(error.params.limit)
    : t.unavailable
}
```

Verify a released client still receives its field. Change the English text on a fixture with the same code. The localized result must still show 10. An old payload, missing limit or new code takes the safe fallback with a way back to the member list. No exception text becomes a translation key.
