# Personal design taste

The maintainer's taste on every platform. It has three layers, and each one binds differently:

- **Principles** hold on every product. An agent breaks one only when the product's `DESIGN.md` or the maintainer says so for that product.
- **Patterns** are moves with the case they fit and what they cost. The agent picks one for the product in front of it, combines several, or invents its own with the same two answers. A pattern applied without naming why it fits is the failure, not the fix.
- **Defaults** are the starting values. A product's `DESIGN.md` changes any of them, with its reason, and the agent makes a change when the surface in front of it reads better another way, reports it with its reason, and proposes it for the product file.

The platform file beside this one adds or replaces entries for its platform. A product's `DESIGN.md` overrides both. These files are the floor the design stands on, not the design. The agent still designs: it looks at the product's data and the room it has, and makes the surface feel considered and specific to that product. A surface that obeys every line here and still looks generic, stiff or templated has failed (seen: the maintainer called surfaces built line by line from this file "too rigid", "too templated" and asked to "step out of the current frame and rethink").

## Principles
1. **Our style first, the platform's gifts on top.** Each product draws its own frame, controls and content in its own components; the platform contributes what only it can give (window material, glass on floating controls, the system close button, gestures, haptics, widgets), adopted wherever it lifts our design and never as the design itself, because a product assembled from platform defaults looks like every other app (seen: "our style is above the system style; the system is a bonus on top of our design", and "Liquid Glass should benefit our component library, not us building on Liquid Glass").
2. **The data is the product.** A redesign reorganizes, groups, ranks and visualizes data; it never drops a fact people rely on to make the surface look calmer. A fact that repeats on every item may be said once by its group, but it stays on screen, because a clean surface that hides the answer is worse than a busy one that shows it (seen: rows lost their reachability and region to look tidy, and the maintainer said "this data is our foundation; we cannot remove it for the sake of design").
3. **Use the room.** Size and arrange content to the space it has: a wide pane gets larger charts, a grid of cards or a second column, and a small item never sits alone in a large area while the neighbour beside it is crowded. Density means much information per screen, never small type and tight gaps with empty space left over (seen: "too crowded, yet there is so much space below you never use", "this large area holds only one thing", "the card could show four but shows three").
4. **One name, one place.** The location is said once, by the header or breadcrumb, and no page title repeats it, because a repeated name is noise read on every visit.
5. **One command, one place.** A command on the whole surface lives in its header, on part of it in that part's row or section, and one that needs input in a sheet, because a command shown twice makes people wonder whether the two differ (seen: an edit button below a name and a pen icon above it for the same rename).
6. **Frame by ground and corner, content by space and line.** Chrome (sidebar, header, tab strips, panels) is told apart by ground, radius and inset, with no full width hairlines stacking into bands. Content is grouped by space first, and items in a list or table are parted by inset hairlines when space alone does not part them, because the frame and the content need opposite treatment (seen: "too many lines, too many straight lines; make it rounded", and on another product "content still needs lines; our design is the frame's design"). No decorative line: no accent stripe on a card's edge, no guide line down a tree, no rule under a title (seen: "don't draw a line on the left, it looks like AI design").
7. **A bar meets scrolling content with a fade, never a cut.** Where content scrolls under a header, tab bar or toolbar, the bar dissolves into it through a progressive blur and fade that stays transparent (the content is still faintly visible behind it), carries no tint and no line, and never shades the content at rest, because a hard edge reads as the content being cut off (seen in three products: "not a line cutting it dead", "this fade is too harsh", "it should not throw a shadow on the content").
8. **Hue is meaning.** Chrome is black, white and the ink at low opacity; color marks a state, the person's accent, or a series in a chart, never decoration or a button's rank, because color that decorates cannot also mean something.
9. **Weight follows finality.** Only the command that completes what the person is composing is filled; everything else is a soft fill, a word or a glyph, because several filled buttons leave no way to tell which one finishes the task.
10. **Flat content, depth only for what floats.** No gradients, glows or glass on resting content; a shadow, material or glass belongs to what floats over it (menus, popovers, floating controls), and a bar over scrolling content takes only principle 7's fade, never a shadow, because depth on resting surfaces reads as heavy.
11. **Charts are varied and colored.** Data is shown as the chart form that fits the question (bars, areas, distributions, heatmaps, rings, ranked bars), in the categorical palette, sized to its panel, never as text or uniform thin lines, because those hide the shape of the data.
12. **Every control is ours.** Menus, selects, date and time pickers, sliders, tooltips, confirmations, toasts and scrollbars come from the product's own components with the platform's behaviour inside them, never the platform's default look, because a default breaks the look the moment it opens; what the platform floats itself (iOS context menus and swipe actions, the share sheet, native scroll indicators, a menu bar item's menu) stays the platform's (seen: a native date picker, slider and title tooltip shipped, and the maintainer asked for "components we write ourselves").
13. **Nothing moves unless asked.** Late data replaces its placeholder in place, hover never changes an element's size or position, a status that appears sometimes takes reserved space or overlays, and content opening in place carries its neighbours in the same animation, because a layout that jumps reads as broken (seen: "when I hover it pushes the content above open").
14. **Switching is instant.** Within an unchanged access scope keep the last authorized result on screen and refresh in place. Restore valid data and scroll on return. On an account or tenant change or loss of access, remove prior private data and actions immediately and keep only the neutral frame.
15. **Said once, shaped alike.** Items of one kind share one geometry (height, columns, the trailing control in one place), and a value a whole group shares is said by the group, so the item that differs stands out.
16. **A state never wears a control's shape.** A state is a word, a dot, or a badge (a tinted fill and its word, no border); anything that looks clickable is clickable, and a reference the product can show (a link, an id, a host) opens it, because a state shaped like a button invites a click that does nothing.
17. **Safe and destructive never share a group.** What loses data sits apart, in the danger tone, behind a confirmation that names what is lost.
18. **Structure before polish, without losing reach.** Before restyling, list each page, section and command with the question it answers; merge two that answer the same question and move a command to the surface that owns it, but keep every view people use, because polish on a redundant structure makes it permanent and a merge that removes a view people open is a regression (seen: an account list page was deleted once a dropdown existed, and the maintainer asked for it back).
19. **Explanation is the last fix.** Before a footer, hint or note explains something, the label, default or layout changes so it needs none; a sentence stays only where the person would act differently without it.
20. **References are input, never a template.** An outside product the maintainer points at is studied for what to adopt, what to skip and what it lacks, then re-expressed in the product's own components and structure; its layout, controls and look are never copied (seen: "we don't want to copy this style completely", and a reference's square corners copied into a product that is rounded).

## Patterns
Each pattern names when it fits and what it costs.
- **Rows or cards.** Rows for a long list of one kind that people scan and act on; a grid of cards when items are peers compared at a glance (devices, groups, chargers, accounts), when each carries a small chart or preview, or when the pane is wide and a list would leave half of it empty. Cards cost height per item, so a list of hundreds stays rows (seen: chargers and policy groups turned into rows, and the maintainer asked for cards in a grid).
- **Sections.** In one column a section is a header and its content with the section gap; side by side in a grid each section is a panel (a soft fill or a hairline border, one radius, panels in a row at one height), because whitespace alone cannot tell which far status belongs to which title.
- **Detail.** Opening an item drills in, replacing the list with the item and the header with the path back, when the item has more than a few facts; a side panel when people compare items while reading one; a popover only for a handful of facts.
- **Settings and secondary places.** A place in the main content (the sidebar's foot, a header glyph) when people configure there for more than a moment; a sheet for a short, single purpose task; never a dialog floating over the content for a whole settings area (seen: "pressing Settings should turn the main content into the settings page, not show a dialog").
- **Long lists.** A ranked list shows its first rows and opens the rest in a panel or a page, never by growing in place and pushing the page down; a list too long to see whole states its count once.
- **Summaries.** A figure with its comparison and the chart that splits it, when people come to check a number; absent when they do not.
- **Hover.** A row's commands fade in over a reserved slot at its end on hover or keyboard focus, so nothing moves; a soft fill marks hover only on navigation (a sidebar, a menu, picker options), while content rows, in a card or on the page, take none and show the pointer, and no fill ever bleeds past the item's edges (seen in two products: "I don't like the whole row lighting up on hover", "when hovering the left and right stick out and no longer align").

## Defaults
### Layout
- Spacing scale 2, 4, 6, 8, 12, 16, 20, 24, 28, 32; 28 between sections, 12 from a section header to its content, 16 pane gutter.
- Columns: forms 720, dashboards and tables 1440; sheets 460 for confirmations, 560 for details or a picker, 640 for lists and sectioned settings.
- Bars: pane bar 40, tab bar 36, list toolbar 44; controls 28, text buttons 22.
- Density: table row 36, 44 for two lines; form row 52; card padding 16.
- Alignment: every band starts and ends on its pane's margin line; a corner control sits as far from the top edge as from the side; a block's insets are equal on opposite sides; nested radii are concentric (the inner radius is the outer minus the inset); a section title aligns with the text of its content, not with the leading icons (seen: "the group title should align with the content, not the icon").
- Rows: leading marks in one reserved column and trailing values in a reserved right aligned column, so every title and number in a list starts on one line; a row is its title and one meta line, facts beyond that join the meta line with a middle dot or get a column, a second line or a card, and a fact people scan the list for never leaves it.
- Text that does not fit gets room first (a wider column, a second line for the one growing column), and is truncated with an ellipsis and a hover tag only where neither works; a value cut to a few letters is a layout bug (seen: "I only see three letters, acc").

### Color
- Grounds and inks are achromatic; lines and fills are the text color at low opacity: border 7.5 to 10 percent, fill 4.5 percent, hover 3.5 to 5 percent in light, and border 9 to 10 percent, fill 6.5 percent in dark, because alpha stays right when surfaces stack.
- Hover is lighter than selected (3.5 and 6 percent in light), and both fills sit inside the item's bounds.
- State tones: ok, warning, danger, done (violet) and live blue, each as a dot, a text and a fill; a state is also said in words or shape, never hue alone.
- Accent is black by default and marks what can be acted on or was chosen.
- Charts: eight categorical hues and a seven step sequential blue shared by every product: light `#2a78d6 #eb6834 #1baf7a #eda100 #e87ba4 #008300 #4a3aa7 #e34948`, dark `#3987e5 #d95926 #199e70 #c98500 #d55181 #008300 #9085e9 #e66767`, sequential light `#86b6ef` to `#1c5cab` and dark `#6da7ec` to `#184f95` through `#2a78d6`; each series keeps its slot everywhere; a hardcoded hex in a chart is a bug.
- Shadows: floating surfaces only, `0 12px 32px` at 14 percent in light and 45 percent in dark; a composer takes `0 1px 3px` at 4 percent.

### Shape
- Radius 8 on controls and rows, 12 on panels, cards and floating surfaces, 5 on badges; capsules for dots, avatars, tracks and, where the platform file says so, controls.

### Type
- Sizes 12, 13, 14, 20 and 24: body 13, meta 12, navigation and section titles 14, figures 20, page title 24; the platform file adds or replaces sizes.
- Medium for titles and figures; numbers are tabular wherever they change; monospace only for code, hashes, addresses and copyable identifiers.
- Text is set through a role or a type scale utility, never a raw size.
- Section titles sit a step quieter than content (the secondary ink), never brighter.

### Motion
- Fast 150 ms for hover and press fills, switches and chevrons; a pressed control scales to 0.97; fold 200 ms for content opening in place; sheet 250 ms entering from 95 percent scale; nothing over 300 ms except a digit roll, 500 ms.
- Ease out; transform, scale and opacity only, with scoped property lists.
- Under Reduce Motion every duration is zero, or as near zero as the platform allows.
- Content opening in place is driven by the state change on a spring with no bounce, clipped to its own bounds, with its ancestors and siblings moving in the same animation; closing fades without sliding back.
- Mark a pending choice immediately. A switch within the same scope holds the view height and dims the last result to half opacity until the next arrives. Keep the old identity with the old result and prevent ambiguous actions. Respect reduced motion when restoring opacity.
- Live work is a dot matrix (5 by 5, blink periods 0.9 to 1.4 s); a figure that changes as it is watched rolls its digits; a first load without usable data draws its frame immediately and placeholders shaped like the final content after 400 ms, with no stock spinner and no centered "Loading…".

### Copy
- Commands and menu items are title case, at most four words besides values; labels, descriptions and messages are sentence case; an ellipsis only when a command asks for more.
- A subtitle, footer or empty state is one sentence on what the person gets, never how the product does it.
- No em dash, en dash or spaced hyphen as sentence punctuation in any product string; ranges read `5 to 100`.

## Components
Each component is a default anatomy to start from; a product's `DESIGN.md` or a surface's data may change it.
- **Sidebar**: navigation, rows at the platform file's height, the selected row on the selected fill, one trailing mark at most; groups parted by space.
- **Header**: the location, the page's commands as glyphs or soft buttons, never a filled button.
- **Button**: weights `ink` (finishing only), `soft`, `text`, `icon` (with a help tag); heights 28, text 22.
- **Menu and select**: the product's own, sized to its content; a select shows its chosen option's label, never its raw value; the trigger stays pressed while open.
- **Destructive command**: the last group of its menu after a separator, in the danger tone, through one shared component, opening a confirmation that names what is lost; focus starts on Cancel.
- **Row**: each kind of item has one row built from shared parts (a mark in the leading column, a title, one meta line, a trailing value or state, its commands at the row's end), and a different kind gets the anatomy its data needs; the row is the click target for its primary move (seen: a port that needed a separate button to slow it, and "why can't I click the port directly?").
- **Card**: one card component for every grid: a soft fill at the card radius, its padding, its title and trailing state on one line, its figure or chart, every card of a kind at one height.
- **Toast**: for a result that does not show where the person is; one at a time, a capsule at the bottom centre, a glyph and at most four words, gone after 1.8 s; a failure is an alert, not a toast.
- **Empty state**: centred where the content would be: a title, one sentence, at most one next step (seen: "the empty hint should be centred").
- **Stat and figure**: label in meta, number in the figure role, one detail line.
- **Key and value**: a label on the left and its value on the right, rows parted by inset hairlines, no frame.
- **Entity header**: a detail opens with the subject's mark, its name, one meta line, and at most two commands.
- **Chart**: one shared chart frame with shared theme, tooltip and legend, entrance animation off, one height across loading, empty, error and loaded; a part of a whole shows at most eight slices and the rest as "other".
- **Chart tooltip**: floats above every surface beside the pointer, never clipped by a pane; names the shared qualifier once, lists non-zero series in descending order, at most eight rows.
- **Badge**: 5 radius, its tone's fill with the word in its tone's text, no border, never where a command would sit.
- **Disclosure row**: a leading chevron that turns as it opens; children indented so their marks line up with the parent's title; no guide line.
- **Status**: a dot in a state tone at the end of a row that already exists, details in the hover tag; its commands on the page that owns the subject.
- **File browser**: the path as a breadcrumb that is always shown beside a button to the enclosing folder; entries as rows, folders first, icon, name over size, kind and date; search and sort in the bar above, never a column table.
- **Capacity**: storage or quota is one bar parted by category in the categorical palette over its limit, then one row per category with its size.
- **Log view**: monospace lines with the time muted; a line is red or orange only when it states error or warning itself; it follows the newest line until the person scrolls up, then a capsule offers the way back with the count of new lines.

## Reject
### Measured
A reject line that restates a default yields to the product file. Each line here names the finding of the web detail audit (`verify-ui`, `review-ui`) that catches it; a native surface is judged against the same lines from its captures.
- `layout-shift`: content that moves when data arrives or on hover → late values replace their placeholders in place; hover changes no geometry.
- `wrapped-label`: a short label broken onto two lines in a narrow column → it never wraps; only the one growing column wraps.
- `icon-off-centre`: an icon riding above or below its text's centre → centred within 1 px.
- `clipped-text`, `overflow`: text cut with no ellipsis, a row wider than its panel → give the column the room, else an ellipsis and a hover tag.
- `internal-id`: a UUID or hash in a row's visible text → the name people chose.
- `says-nothing`: "Not configured" or a dash where the source has no data → the line goes; a real value people rely on is never this finding.
- `repeated-in-row`: a title repeated in its meta line → said once.
- `uneven-siblings`, `control-drift`: items of one kind at different heights, their control in different places → one geometry.
- `menu-per-item`: an overflow menu on each of dozens of items → the item is the primary action, the rest move to the group's header.
- `shared-prefix`: every item opening with the same prefix → the group says it once.
- `disclosure-wall`: most rows opened one at a time to be judged → the collapsed row carries the state people open it for.
- `uncounted-list`: a long list with no count → its count once beside it.
- `overlap`: text or controls drawn over each other → the group wraps or scrolls from its start edge.
- `flush-fill`: a fill touching the content or bleeding past its siblings' edges → the fill sits inside the item's bounds with an inset.
- `centered-row`: a wide row whose content floats in its middle → content starts at the leading edge.
- `majority-caption`: the same caveat, unit or "active" word on most rows → said once by the group, while every value that differs between rows stays on its row.

### Judged
- A surface that looks like a template: every section the same block, every list the same rows, nothing sized to its data → design for this product's data and room.
- Data removed to make a surface calmer → restore it; group it, rank it or visualize it instead.
- Content crowded beside empty space, or one small item in a large area → use the room.
- Full width hairlines between bands of chrome, a stack of straight lines, an accent stripe or guide line → ground, radius and space.
- A hard line or a tinted, opaque band where a bar meets scrolling content → the transparent progressive fade.
- A platform default control (menu, picker, slider, tooltip, confirmation) or default list style left in place → the product's own component.
- A whole row lighting up on hover inside a card, or a hover fill that bleeds past its neighbours → commands revealed on hover, no fill.
- A settings area or detail opened as a dialog over the content → it takes the content.
- A same-scope switch that flashes a skeleton or blanks the view → hold the height and dim the last authorized result.
- A control split from what it acts on → on the header row of the section it acts on.
- A state stated in the header and again in the body → said once.
- A filled button in a bar, row or header that does not finish a task → a soft button or a glyph.
- A gradient, glow or accent fill for decoration → none.
- A shadow under a resting card → none.
- A hardcoded hex in a chart → the categorical slots.
- A stock spinner or bouncing dots → the dot matrix.
- A wordy, formal or "AI" sounding sentence → one short plain sentence on what the person gets.
- A redesign that only restyles every existing page → the structure pass first.
- A reference product's layout or controls reproduced → what it does well, re-expressed in our components.

## Before calling a surface done
- The surface was designed for this product: the agent can say what makes it specific to its data and room, and which patterns it chose and why.
- Every fact people relied on before the change is still on the surface, per item or said once by its group, and the ones they check most are visible without opening anything.
- The room is used: no crowded block beside empty space, no lone item in a large area.
- Every color is a token and every hue carries a state, the accent or a chart series.
- Light and dark, a narrow and a wide pane, and the empty, loading and error states were looked at.
- Every transition was checked in frames captured mid change, and the alignment that matters (headers in one row, controls in one bar, insets on every side) was measured, not judged by eye.
- On the web, the detail audit ran after load and after each switch and reports nothing, or each remaining finding is accepted by name with its reason.
- A redesigned pattern lives in one shared component and every place a search finds the old pattern uses it.
