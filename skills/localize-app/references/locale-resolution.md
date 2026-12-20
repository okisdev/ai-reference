# Resolve language once per audience

- Define precedence for each entry. On a public localized URL, respect the requested variant. For a signed in application honor the explicit current choice, applicable saved account or device preference, ordered system preferences and supported default. Specify conflicts and sign out behavior. Avoid adding account storage for a device only choice.
- Store the intent to follow the system separately from the effective tag. Preserve explicit selection even if it equals today's automatic result. Validate old preferences, migrate recognized aliases and tolerate unavailable storage. Keep a session choice usable when persistence fails.
- Parse inputs at their boundary. For HTTP handle weights, zero quality exclusions, wildcards and equal priorities with a tested parser. For platform lists preserve order. Reject malformed entries individually. Pass ranked candidates to one supported locale matcher shared with jobs, or use the same conformance fixtures when runtimes differ.
- Canonicalize supported tags. Match explicit script before inferring it from region or likely subtags. Keep region for formatting even if several regions share a translation. Define a deterministic parent and default for partial support. Never silently cross scripts on a missing message.
- Keep content language distinct from UI preference. A report may preserve its original language or allow a separate audience choice. An unknown recipient needs a documented delivery fallback.
- Keep requested, resolved and actually loaded languages distinct when a pack fails. Use the active language for document metadata, provider defaults and language specific requests. Keep the original preference available for retry.

## Conformance fixture

For an application offering English, Simplified and Traditional Chinese with English as default, assert each expectation at the real boundary with equivalent inputs.

| Input | Expected messages |
| --- | --- |
| Automatic with `fr, zh-TW, en` | Traditional Chinese |
| `zh-Hant-TW`, `zh-Hant-CN`, `zh-HK`, `zh-MO` | Traditional Chinese |
| `zh-Hans-TW`, `zh-Hans-CN`, `zh-SG` | Simplified Chinese |
| `en;q=0.2, zh-TW` over HTTP | Traditional Chinese |
| `zh-Hant;q=0, en;q=0.5` over HTTP | English |
| Explicit English with a Traditional Chinese device | English |
| Malformed entry followed by `zh-HK` in a device list | Traditional Chinese |

Test the raw request and the normal client separately. A client that always sends a short canonical tag can hide a service mismatch.
