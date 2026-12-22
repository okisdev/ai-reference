# Resolve language once per audience

- Define the precedence for each entry, including sign out. A public localized URL gets the requested variant. A signed-in application honors the explicit current choice, then the saved account or device preference, then the ordered system preferences, then the supported default. Do not add account storage for a choice that belongs to the device.
- Store the intent to follow the system separately from the effective tag, and preserve an explicit selection even if it equals today's automatic result. Keep a session's choice usable when it cannot be saved.
- Pass the ranked candidates to one supported-locale matcher shared with jobs, or use the same conformance fixture when runtimes differ. Reject malformed entries individually.
- Match an explicit script before inferring one from the region. Keep the region for formatting even if several regions share a translation. Never silently cross scripts on a missing message.
- When a pack fails, use the language actually loaded for document metadata, provider defaults, and language-specific requests, and keep the requested one for a retry.

## Conformance fixture

For an application that offers English, Simplified Chinese, and Traditional Chinese with English as the default, assert each expectation at the real boundary with equivalent inputs.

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
