# Personal design taste: iOS

What an iPhone or iPad app adds to or replaces in [taste.md](taste.md) and [swift.md](swift.md), whether it is built in SwiftUI or React Native. Where this file and taste.md disagree, this file wins on iOS; a product's `DESIGN.md` overrides all three. The principles hold on every product; the moves and defaults are choices each product makes its own and records in its `DESIGN.md`.

## Principles
1. **Our design draws the screen; iOS adds its gifts.** The header, tab bar, settings rows, filters and controls are the product's own components, as Flighty has its own design and still feels at home on iOS; the platform adds Liquid Glass behind what floats, the sheet's close button, gestures, haptics, Dynamic Type and the surfaces outside the app, because stock bars, large titles and grouped forms make apps look alike (seen in three products: "our style is above the system style", "every settings item should use our own style", and a tab bar the maintainer drew after the agent dropped it).
2. **One signature element, at every density.** The thing the product is about gets one anatomy that reads the same as a row, a card, a preview and a widget, because a product recognised by one element at every size needs no decoration elsewhere.
3. **The system's surfaces are part of the design.** Live Activities and the Dynamic Island for ongoing work, widgets, Controls, App Intents and Spotlight carry the signature element beyond the app.
4. **Structure comes from the product, never from a template.** Before choosing a frame, list the product's places with the question each answers, how often the person visits it in this app (a task done in an extension, a widget or on another device does not count), and how they relate; two products with different lists get different frames (seen: a rule that fixed one product's navigation for every app was rejected as "a fixed dead method").
5. **The person's content is the brightest thing on screen.** The ground and the surfaces on it are chosen so the content reads first and chrome recedes.
6. **Controls read as touchable without borders.** A control is a shape on a soft fill, never an outlined box, and the one finishing command is the only filled one.
7. **The home shows what the person comes to this app for.** For a content app that is the content; for an app whose product lives elsewhere (a keyboard, an extension, a device) it is the product's state and the controls that tune it (seen: a keyboard app's home rebuilt around clipboard history, which people use inside the keyboard).
8. **A phone screen is designed for the phone.** A surface brought from the desktop is redesigned for one hand and a narrow column (larger touch targets, figures stacked rather than side by side, charts that fit the width), never shrunk (seen: "you moved the desktop over directly, so the big circle looks strange").

## Moves
Each move names when it fits and what it costs; a product picks from them or adds its own with the same two answers.
- **Switching places**:
  - one place: no switch.
  - one main place and secondary views: tiles at the top of the home that open each view; costs one tap to reach them.
  - two to five places visited regularly: the product's own tab bar, floating on a glass capsule, its marks designed with the product; the capsule replaces taste principle 7's fade for this bar; costs a permanent strip, which pays for itself whenever people move between the places in one session.
  - a hierarchy: drill in with a back control in the product's header.
  - never a dropdown title for peers, because it hides the places the person moves between.
- **Header**: the product draws it: the place's name in the product's largest title role (default 28 bold) in a header at least 56 high, one meta line when the place has one (a date, a count), commands as glyphs on glass where the header floats over scrolling content; content scrolls under it through the transparent fade of taste principle 7 (seen: a header the maintainer found "too narrow; the title too small, not grand").
- **Settings**: a place of the product's own rows and controls, opened from a glyph in the header or the tab bar; a sheet only for a short task inside it; a destructive or reset row sits apart in the danger tone and confirms.
- **Home summary**: a figure, one comparison and the chart that splits it, when the place has a number people check; absent otherwise.
- **Lists**: rows on the ground for long lists of one kind; cards when each item is a preview or a peer compared at a glance; a list of thousands gets search, an index or sections so it never needs a long scroll.
- **Range and segment pickers**: the product's own segmented control, which answers a drag across its segments as well as a tap.

## Defaults
Values a product's `DESIGN.md` may change, each change stated there with its reason.
- Type is the platform's Dynamic Type text styles (body 17, callout 16, subheadline 15, footnote 13, caption 12, titles 20 to 28), reached through the product's type roles, never fixed sizes; a fixed length beside text scales with it.
- Touch targets at least 44; a primary call to action 52 tall.
- Spacing scale 2 to 28; a screen gutter of 16 on small phones and 20 from 414 wide and on iPad; 24 between sections; a section title one step quieter than the rows (secondary ink) and aligned with the rows' text.
- Ground the plain background (white, black in dark); a card the text color at 3.5 percent (6.5 in dark), radius 16 or larger, padding 14, with nested radii concentric.
- A glyph command inside content is a 44 circle on the text color at 6 percent; filters and segmented choices capsules (filters 36 high); the finishing command a 52 capsule in the accent.
- Rows: where items carry a mark, a 36 tile in the leading column whose hue names the item's kind or state (14 percent), else neutral; the name over one meta line, inset hairlines that start at the text and never cut through the tile (seen: "the line shouldn't cut through our icons"), secondary moves in a context menu or swipe actions.
- A pressed row or control keeps an opaque fill behind it, so text beneath never shows through.
- Sheets: platform detents, the system close button with at most two of the product's commands beside it, the finishing capsule pinned at the bottom; a sheet with typed content asks before it is swiped away.
- Glass only on what floats (the tab bar, floating controls, the close button), never on content.
- Haptics confirm a completed action or a threshold crossed, never every tap.
- Confirmations in the product's confirm component, one sentence on what is lost, the destructive role on its button.

## Reject
- A stock navigation bar, large title or grouped form as the screen's look → the product's own header and rows, with glass and system behaviour where they lift them.
- A frame or control chosen because the platform offers it or another product used it → the move the product's own list of places calls for.
- A move applied without naming why it fits this product → the list of places first, then the move.
- A dropdown title switching peer places → a switch that keeps every place in view.
- A hand drawn close circle in a sheet → the system close button on glass.
- A desktop surface shrunk onto the phone → a phone layout of the same data.
- A home built around a task the person does elsewhere → the home ranks only visits to this app.

## Before calling a surface done
- The product's places, their visits and the move chosen for each are written in its `DESIGN.md`.
- The smallest and largest Dynamic Type sizes, light and dark, a small phone and an iPad, VoiceOver order, scrolling under the header, and the empty, loading and error states were looked at in the simulator, and both the phone and the iPad builds were run.
