# Check translation catalogs

Extend the existing check entry with the catalog library's own extractor, compiler or linter, and write a script only for what it cannot check. Derive shipped locales from the product registry. Distinguish them from work in progress. The check reads files only, so it needs no translation service, credential or network.

| Check | Result | Plant to prove it |
|---|---|---|
| A message used in code is absent from the source catalog | Fail with key and `file:line` | Use a new key without adding it |
| A catalog does not parse or repeats a key | Fail | Break one message's syntax |
| Placeholders, their types or markup tags differ from the source message | Fail in every locale, because it can break at runtime | Rename one placeholder in a translation |
| A plural message lacks a category its own language uses | Check the target language forms needed for the values the caller can supply against its plural rules | Remove `few` and `many` separately from Polish counts and test 2 and 5 respectively |
| A message is missing or empty | Fail in shipped locales, count in those in progress | Delete one key from each kind |
| The source text changed after its translation | Report with an owner. Fail only when the product sets that policy | Edit a source message and leave its translation |
| A message looks unused | Report, never delete automatically | Build a key at runtime and confirm it is not called missing or removed |

- Confirm each planted fault fails independently and restore the valid fixture to demonstrate a passing control. Exercise existing CI triggers with a catalog only change.
- List the possible values of a key built at runtime, or map each code to a literal key, so the extractor can see it.
- Regenerate extracted or compiled catalogs in CI and fail on a difference. Include catalogs, locale list and checker version in the lane's cache key, and make a change to a catalog alone trigger the lane.
- Render the main routes in a pseudolocale with longer text and a right to left direction to find text left in code and clipped layouts. Run it where the repository already runs browser checks.
- Leave wording to a reviewer who reads the language.
