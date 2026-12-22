# Check translation catalogs

Extend the existing check entry with the catalog library's own extractor, compiler, or linter, and write a script only for what those cannot check. Take the shipped locales from the product's own registry, and keep them apart from the locales still in progress.

| Check | Result | Plant to prove it |
|---|---|---|
| A message used in code is absent from the source catalog | Fail with key and `file:line` | Use a new key without adding it |
| A catalog does not parse or repeats a key | Fail | Break one message's syntax |
| Placeholders, their types or markup tags differ from the source message | Fail in every locale, because it can break at runtime | Rename one placeholder in a translation |
| A plural message lacks a category its own language uses | Fail, judged by the target language's own plural rules for the values the caller can supply | Remove `few` and `many` separately from Polish counts and test 2 and 5 respectively |
| A message is missing or empty | Fail in shipped locales, count in those in progress | Delete one key from each kind |
| The source text changed after its translation | Report with an owner. Fail only when the product sets that policy | Edit a source message and leave its translation |
| A message looks unused | Report, never delete automatically | Build a key at runtime and confirm it is not called missing or removed |

- Exercise the existing CI triggers with a change that touches only a catalog, and put the catalogs, the locale list, and the checker version in the lane's cache key.
- List the possible values of a key built at runtime, or map each code to a literal key, so that the extractor can see it.
- Regenerate extracted or compiled catalogs in CI and fail on a difference.
