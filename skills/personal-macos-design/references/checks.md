# Personal design taste: checks

Rules of taste.md and the platform file a match on code can enforce. A product that builds one lists it under its `DESIGN.md` Checks; until then a review runs the pattern by hand.

| Where | Pattern | Rule |
| --- | --- | --- |
| SwiftUI pages outside the UI module | `.font(.system(`, `Color(`, `NSColor(`, `.cornerRadius(`, `.shadow(`, gradients, materials, raw animation durations | Roles, tokens, scales, flat |
| SwiftUI on macOS | `.font(.title3)` on names or sidebar rows, `.animation(` beside a disclosure's state, `NavigationSplitView` with an empty detail | Sized like the system, motion carries neighbours, drill in |
| SwiftUI pages outside the UI module | `Form {`, `.formStyle(`, `.listStyle(`, `confirmationDialog(`, `ContentUnavailableView`, `Picker(` with `.menu` | The product's components draw every surface |
| every product string | ` — `, ` – `, ` - ` | Copy: no dash punctuation |
