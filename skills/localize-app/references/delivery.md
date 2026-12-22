# Deliver consistent variants

- **Server rendering.** Bind the locale to each request, never to a process-wide variable. Carry the same effective locale, direction, time zone, initial clock, and resource version into hydration.
- **Caching.** Key a rendered result by every dimension that changes it, such as language, market, permissions, and version, and normalize the language first. Keep private variants out of shared caches. Test a warmed cache in both language orders.
- **Bundles.** Load the selected catalog and its required fallback. Split by route only when the measured savings justify the extra requests.
- **Releases.** Tie lazy assets to compatible builds. Test an old tab after a deploy and a missing chunk. Recover without losing drafts or looping on automatic reloads.
- **Offline packs.** Mark a new language ready only when all its resources are stored together, including fonts and component text, and retain the last complete version across interruptions.
- **Queued operations.** Bind each one to its original account, a stable operation ID, the entered values, and the recipient. Preserve pending work across sign out without exposing it to the next account.
- **Public pages.** Give each translated page a stable address with language alternates for the translations that exist, and preserve deep links and query state on a switch. Never redirect an explicit locale because of detection.
- **Missing text.** For ordinary copy, show a marked fallback and report its identifier without private values. When no approved version of a consent text exists in a language the person reads, provide an approved path instead of a fallback.
