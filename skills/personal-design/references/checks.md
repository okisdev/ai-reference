# Personal design taste: checks

Rules a match on code can enforce. A product that builds one as a check lists it under Checks in its `DESIGN.md`. A product on a kit runs the kit's own lint first (`npx mokiea lint` for mokiea) and builds only the rows it does not cover.

| Where | Pattern | Rule |
| --- | --- | --- |
| every product string | ` — `, ` – `, ` - ` | Copy: no dash punctuation |
| web `**/*.tsx` | `transition-all` | Motion: scoped property lists |
| web charts outside the chart theme | `#[0-9a-fA-F]{3,8}\b` | Color: no hardcoded chart hex |
| web `**/*.tsx` | `bg-(gradient\|linear)-`, `linear-gradient(`, `radial-gradient(` | Flat |
| web `**/*.tsx` | `rounded-(xl\|2xl\|3xl)` outside floating surfaces, `rounded-[Npx]` | Radius scale |
| web `**/*.tsx` | `text-[Npx]`, `text-(3xl\|4xl\|5xl\|6xl)` | Type scale |
| web `**/*.tsx` | `shadow-(md\|lg\|xl\|2xl)` outside popover, menu, sheet, toast | Shadows only under what floats |
| web `**/*.tsx` | `window.confirm`, `alert(` | Confirm through the shared component |
| web `**/*.tsx` | `<select`, `type="date"`, `type="range"`, a `title=` used as a tooltip | Every control is ours |
| web `**/*.tsx` | `border-l-[2-4]` or `border-left` on a card or callout | No decorative line |
| web `**/*.tsx` | `animate-spin` outside a button's busy state | No stock spinner |
| SwiftUI on iOS outside the token tables, and pages on macOS outside the UI module | `.font(.system(`, `Color(`, `NSColor(`, `.cornerRadius(`, `.shadow(`, gradients, materials, raw animation durations | Roles, tokens, scales, flat |
| SwiftUI pages outside the UI module | `Form {`, `.formStyle(`, `.listStyle(`, `confirmationDialog(`, `ContentUnavailableView` | The product's components draw every surface |
| SwiftUI on iOS | `.navigationBarTitleDisplayMode(.large)` | Our design draws the screen |
| SwiftUI on macOS | `Picker(` with `.menu` | The product's components draw every surface |
| SwiftUI on macOS | `.font(.title3)` on names or sidebar rows, `.animation(` beside a disclosure's state, `NavigationSplitView` with an empty detail | Sized like the system, motion carries neighbours, drill in |
