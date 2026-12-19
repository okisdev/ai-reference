# Personal design taste: Swift layer

What the Swift apps share beyond [taste.md](taste.md): a native row and control contract, and how a product's own components carry its look. A product's `DESIGN.md` names its component package and its exemplars.

## Principles
1. **The product's components draw every surface.** Pages compose the product's component package (its tokens, type roles, rows, cards, menus, confirmations); a system list, form or control style appears only where the platform owns the surface outright (a share sheet, a photo picker), because a page that mixes stock and product components disagrees on row height, radius and ink (seen: "many of these need our own components rather than the system's").
2. **A row is one element.** A row of a name, facts and marks is combined into one accessibility element, because VoiceOver otherwise reads each fragment as a separate stop.
3. **A glyph control says its name.** An icon only control carries a `.help` tag and an accessibility label with the same words.
4. **A confirmation names the loss.** A command that deletes or ends work asks first through the product's confirm component, in one sentence on what is lost, with the destructive role on its button and Cancel as the default.
5. **No literal color in a view.** A view takes color from the token tables or an asset; a literal hex lives only where the color is the content (a copied swatch, rich text).
6. **The system font.** Text is SF through the product's type roles built on the platform's text styles; monospace only for code and copyable identifiers, because a second family breaks Dynamic Type.

## Tokens
- The product's tables (`Ink`, `Tone`, `Measure`, `TypeRole`, `Motion`) hold the values taste.md and the platform file name, reached only through `.role(_:tone:)` and those types; a value a page needs that no table holds is added to the table, never written inline.

## Registers
- A row is an `HStack` with 12 between its leading mark and its text and a `VStack` of the name over one meta line spaced 2 or 3; its trailing marks are one value, then at most one control; a row with a meta line is at least 44 high.
- A state is a dot or symbol in a state tone beside its word, never hue alone.
- Numbers that change use `.monospacedDigit()`.

## Mechanics
- Content that opens in place is driven by an animated binding or `withAnimation` on the state change, never a scoped `.animation(_:value:)`, because a scoped animation leaves the ancestors and siblings to jump; the opening view is clipped with `.clipShape` to its own bounds.
- A row that is focusable for the keyboard uses `.focusable(interactions: .activate)`, so a mouse click leaves no focus fill behind.
- Tabs and pages keep authorized data and scroll position in a model scoped to the active account and workspace. Discard private state on lost access. A view that holds heavy content (charts, long lists) is not kept alive in a hidden `ZStack`, because every kept view still updates and slows each switch (seen: hidden tabs kept alive by opacity made switching between analysis pages stall for hundreds of milliseconds).
- A header or bar over scrolling content takes the platform's soft scroll edge effect where the OS offers one, else a material layer the bar's height under a linear gradient mask from opaque to clear, never a divider or a tinted fill (taste principle 7).
- A card's inset hairlines come from `Group(subviews:)` over its rows, so callers never draw dividers.
- An app on both iPhone and Mac draws its shared pages through one file of small views that each pick the platform's way, so a shared page never branches per control.
- A change to a shared component package made for one product is run on every product that depends on it before it ships, because a fix for one layout can break a sibling (seen: an alignment change for one Mac app moved another app's sidebar against its traffic lights).

## Components
- **Row**: the name over one meta line, a trailing detail in the tabular meta style, at most one trailing control; secondary moves in the context menu.
- **Confirmation**: the product's confirm component; the message is one sentence.
- **Empty state**: the product's empty state, centred where the rows would be.
- **Status dot**: 6, hidden from VoiceOver, because the word beside it is what is read.

## Reject
- Facts joined by commas or on separate lines → one meta line joined by ` · `.
- An icon only button without `.help` → the tag and an accessibility label.
- `Color(red:green:blue:)` or a hex in a view → a token or an asset.
- A custom font in chrome → the system font; other families only where the person picks a typeface for their own text.
- A fixed `.font(.system(size:))` → a type role.
- A stock `Form`, `List` style, `confirmationDialog` or `ContentUnavailableView` as a page's look → the product's components.
- `.animation(_:value:)` on a disclosure → an animated binding on the state change and a clipped reveal.

## Platforms
- **SwiftUI**: one Swift package per app; localized strings go through `LocalizedStringResource` in a package.
- **iOS**: the product draws its header, tab bar and controls as ios.md says, and the platform adds glass, gestures and Dynamic Type inside them; a fixed length beside text scales with `@ScaledMetric`.

## Before calling a surface done
- Every element on it comes from the product's components, and a stock control left in place is named with its reason.
- Every row reads as one VoiceOver element and every glyph control has a help tag.
- No literal color sits in a view.
- Light and dark, the smallest and largest Dynamic Type or the narrowest pane, and the empty, loading and error states have been looked at.
