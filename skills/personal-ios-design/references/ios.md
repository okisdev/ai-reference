# Personal design taste: iOS

What an iPhone or iPad app adds to or replaces in [taste.md](taste.md) and [swift.md](swift.md), whether it is built in SwiftUI or React Native. Where this file and taste.md disagree, this file wins on iOS; a product's `DESIGN.md` overrides all three. The principles hold on every product; the moves and values below are choices and defaults that each product makes its own and records in its `DESIGN.md`.

## Principles
1. **The product's design lives in its content; the system draws the frame.** Bars, titles, search, sheets, close buttons and swipe actions are the platform's own, and the product is recognised by what it puts inside them, never by chrome drawn to imitate the system (seen: a hand drawn sheet title and close circle read as cut off and pasted on). The frame still follows principle 4: a system frame that does not fit the product's places is not adopted because the platform offers it (seen: a system tab bar for unequal places was rejected). This replaces taste principle 4 (chrome is bands) on iOS.
2. **One signature element, at every density.** The thing the product is about gets one anatomy of its own that reads the same as a row, a card, a preview and a widget, because a product recognised by one element at every size needs no decoration elsewhere.
3. **The system's surfaces are part of the design.** Live Activities and the Dynamic Island for ongoing work, widgets, Controls, App Intents and Spotlight carry the signature element beyond the app, because what the person sees outside the app is designed as carefully as what they see in it.
4. **Structure comes from the product, never from a template.** Before choosing a frame, list the product's places with the question each answers, how often the person visits it on this surface (a task done in an extension, a widget or on another device does not count here), and how they relate; the navigation and the home are the lightest form that serves that list, so two products with different lists get different frames, because one frame applied to every app makes them one app (seen: a skill rule that fixed one product's navigation for every app was rejected as a method that cannot bend).
5. **The person's content is the brightest thing on screen.** The ground and the surfaces on it are chosen so the content reads first and chrome recedes; a surface exists only to group or to float.
6. **Controls read as touchable without borders.** A control is a shape on a faint fill, never an outlined box, and the one finishing command is the only filled one.
7. **The home shows what the person comes to this app for.** For a content app that is the content, with settings one control away; for an app whose product lives elsewhere (a keyboard, an extension, a device) it is the product's state and the controls that tune it, because ranking a task by how often it happens rather than where it happens puts the wrong thing first (seen: a keyboard app's home rebuilt around clipboard history, which people use inside the keyboard).

## Moves
Each move lists when it fits and what it costs; a product picks from them, combines them, or adds its own move with the same two answers.
- **Switching places**:
  - one place: no switch at all.
  - one main place and secondary views: tiles at the top of the home that zoom open into each view; costs one tap to reach them.
  - two or three peers visited daily: a segmented picker in the system bar's principal slot; costs equal weight, so places of unequal frequency rule it out.
  - three to five equal peers used all day: the system tab bar; costs a permanent band, so it is never the default.
  - a hierarchy: drill in under the system bar's back button.
  - never a dropdown title for peers, because it hides the places the person moves between.
- **Settings**: a sheet from a glyph in the header when visited now and then; a place of its own when configuring is what the person comes for.
- **Home summary**: a card with a figure, one comparison line and the chart that splits it, only when the place has a number the person checks; absent otherwise.
- **Lists**: rows on the ground for long lists of one kind; cards when each item is a preview (an image, a link) and the list is short.
- **Header**: the system title with its subtitle for the place's one meta line (a date, a count), commands as system toolbar buttons, search as the system search field; a product draws a header only where no system bar exists.

## Defaults
Values a product's `DESIGN.md` may change, each change stated there with its reason.
- Type is the platform's Dynamic Type text styles (body 17, callout 16, subheadline 15, footnote 13, caption 12, titles 20 to 28, large title 34), never fixed sizes; place title bold large title, meta lines footnote, header meta subheadline in secondary ink; a fixed length beside text scales with it.
- Touch targets at least 44; a primary call to action 52 tall.
- Spacing scale 2 to 28; a screen gutter of 16 on small phones and 20 from 414 wide and on iPad; 24 between sections; a section header is subheadline semibold in secondary ink with its count after it.
- Ground the plain background (white, black in dark); a card the text color at 3.5 percent (6.5 in dark), radius 16, padding 14.
- Commands in bars are system toolbar buttons; a glyph command inside content is a 44 circle on the text color at 6 percent; text commands, filters and segmented choices capsules (filters 36 high); the finishing command a 52 capsule in the accent.
- Rows: a 36 tile in the item's tint at 14 percent in the leading column, the name over one meta line, inset hairlines from the text's leading edge, secondary moves in a context menu or swipe actions.
- Sheets: platform detents, the system bar with a close-role toolbar button and at most two more toolbar commands, the finishing capsule pinned at the bottom; a sheet that holds typed content asks before it is swiped away.
- Glass and materials only on floating controls, never on content.
- Loading draws the frame at once and placeholders shaped like the final rows.
- Haptics confirm a completed action or a threshold crossed, never every tap.
- Confirmations are the platform confirmation dialog, one sentence on what is lost, the destructive role on its button.

## Reject
- A frame, bar or control chosen because the platform offers it or because another product used it → the move the product's own list of places calls for.
- A move from this file applied without naming why it fits this product → the list of places first, then the move.
- A dropdown title switching peer places → a switch that keeps every place in view.
- A title, close button or circle control drawn by hand inside a system sheet or bar → the system's title and toolbar buttons.
- A home built around a task the person does elsewhere (in an extension, a widget, another device) → the home ranks only visits to this app.

## Before calling a surface done
- The product's places, their visits and the move chosen for each are written in its `DESIGN.md`.
- The smallest and largest Dynamic Type sizes, light and dark, a small phone and an iPad, VoiceOver order, and the empty, loading and error states were looked at in the simulator.
