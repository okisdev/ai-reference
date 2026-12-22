# Preserve meaning across regions

- A change of region may alter grouping, digits, and symbol placement. It must never convert a USD charge or reinterpret minor units. Check a currency without fractions, and a value with more precision than the default display.
- Distinguish an instant, a calendar day, and a recurring wall time. Test midnight, daylight saving transitions, and a fixed clock for relative dates.
- Keep a partially typed decimal, date, or composition session under its input locale through a switch. Reject an ambiguous pasted value visibly, and reformat only when the underlying value is known.
- Keep machine exports stable, and label localized human reports.
- Reset or reissue pagination when a language change alters the collation. Never sort one page locally as if it were the entire dataset.
- Store filter codes, not their visible labels. Define what happens after a switch to free text that matched a translated role, and keep the query visible if the matching changes.
