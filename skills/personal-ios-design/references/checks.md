# Personal design taste: checks

Rules a match on code can enforce. A product that builds one as a check lists it under Checks in its `DESIGN.md`.

| Where | Pattern | Rule |
| --- | --- | --- |
| SwiftUI outside `Ink.swift` and `Measure.swift` | `.font(.system(`, `Color(`, `NSColor(`, `.cornerRadius(`, `.shadow(`, gradients, materials, raw animation durations | Roles, tokens, scales, flat |
| SwiftUI pages outside the UI module | `.navigationBarTitleDisplayMode(.large)`, `Form {`, `.listStyle(.insetGrouped)`, `confirmationDialog(`, `ContentUnavailableView` | Our design draws the screen |
| every product string | ` — `, ` – `, ` - ` | Copy: no dash punctuation |
