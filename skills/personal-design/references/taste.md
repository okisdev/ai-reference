# Personal design taste

Sections: Principles, Patterns, Defaults (layout, color, shape, type, motion, copy), Components, Reject, Before calling a surface done.

The maintainer's taste on every platform comes in three layers:

- **Principles** hold on every product. Break one only when the product's `DESIGN.md` or the maintainer says so for that product.
- **Patterns** are moves, each with the case it fits and what it costs. Pick one for the product in front of you, combine several, or invent your own with the same two answers.
- **Defaults** and components are the starting values. When the surface in front of you reads better another way, change one, report it with its reason, and propose it for the product file.

The platform file beside this one adds or replaces entries for its platform, and a product's `DESIGN.md` overrides both. A product on a kit takes its values from the kit. These files are the floor the design stands on. A surface that obeys every line here and still looks like a template (every section the same block, every list the same rows, nothing sized to its data) has failed.

## Principles
1. **Our style first, the platform's gifts on top.** Each product draws its own frame, controls and content in its own components, because a product assembled from platform defaults looks like every other app. The platform contributes what only it can give (window material, glass on floating controls, the system close button, gestures, haptics, widgets), wherever that lifts our design.
2. **The data is the product.** A redesign reorganizes, groups, ranks and visualizes data; it never drops a fact people rely on to make the surface look calmer. A fact that repeats on every item may be said once by its group, but it stays on screen, because a clean surface that hides the answer is worse than a busy one that shows it.
3. **Use the room.** Size and arrange content to the space it has. A wide pane gets larger charts, a grid of cards or a second column, and a card with room for four items shows four. A small item never sits alone in a large area while the neighbour beside it is crowded. Density means much information per screen, never small type and tight gaps with empty space left over.
4. **One name, one place.** The location is said once, by the header or breadcrumb, and no page title repeats it.
5. **One command, one place.** A command on the whole surface lives in its header, a command on part of it lives in that part's row or section header, and a command that needs input lives in a sheet.
6. **Frame by ground and corner, content by space and line.** Chrome (sidebar, header, tab strips, panels) is told apart by ground, radius and inset, with no full width hairlines stacking into bands. Content is grouped by space first, and items in a list or table are parted by inset hairlines when space alone does not part them. No line is decorative: no accent stripe on a card's edge, no guide line down a tree, no rule under a title. These read as AI design.
7. **A bar meets scrolling content with a fade, never a cut.** Where content scrolls under a header, tab bar or toolbar, the bar dissolves into it through a gentle, progressive blur and fade that leaves the content faintly visible behind it. The fade carries no tint, line or shadow, and it never shades the content at rest.
8. **Hue is meaning.** Chrome is black, white and the ink at low opacity. Color marks a state, the person's accent, or a series in a chart, never decoration or a button's rank.
9. **Weight follows finality.** Only the command that completes what the person is composing is filled. Everything else is a soft fill, a word or a glyph.
10. **Flat content, depth only for what floats.** Resting content carries no gradient, glow or glass. A shadow, material or glass belongs to what floats over it: menus, popovers, floating controls.
11. **Charts are varied and colored.** Data is shown in the chart form that fits the question (bars, areas, distributions, heatmaps, rings, ranked bars), in the categorical palette, sized to its panel, never as text or uniform thin lines.
12. **Every control is ours.** Menus, selects, date and time pickers, sliders, tooltips, confirmations, toasts and scrollbars come from the product's own components, with the platform's behaviour inside them and never its default look. What the platform floats itself stays the platform's: iOS context menus and swipe actions, the share sheet, native scroll indicators, a menu bar item's menu.
13. **Nothing moves unless asked.** Late data replaces its placeholder in place, hover never changes an element's size or position, a status that appears sometimes takes reserved space or overlays, and content opening in place carries its neighbours in the same animation.
14. **Switching is instant.** Within an unchanged access scope, keep the last authorized result on screen and refresh it in place, and restore valid data and scroll on return. On an account or tenant change or loss of access, remove prior private data and actions immediately and keep only the neutral frame.
15. **Said once, shaped alike.** Items of one kind share one geometry: height, columns, and the trailing control in one place. A value a whole group shares is said by the group, so the item that differs stands out. A state in the header is not said again in the body.
16. **A state never wears a control's shape.** A state is a word, a dot, or a badge (a tinted fill and its word, no border). Anything that looks clickable is clickable, and a reference the product can show (a link, an id, a host) opens it.
17. **Safe and destructive never share a group.** What loses data sits apart, in the danger tone, behind a confirmation that names what is lost.
18. **Structure before polish, without losing reach.** Before restyling, list each page, section and command with the question it answers. Merge two that answer the same question and move a command to the surface that owns it. Keep every view people use: a merge that removes a view people open is a regression, even when another control reaches the same items.
19. **Explanation is the last fix.** Before a footer, hint or note explains something, change the label, default or layout so it needs none. A sentence stays only where the person would act differently without it.
20. **References are input, never a template.** An outside product the maintainer points at is studied (with `mirror-reference` when installed) for what to adopt, what to skip and what it lacks, then re-expressed in the product's own components and structure. Its layout, controls and look, down to its corners, are never copied.

## Patterns
- **Rows or cards.** Rows fit a long list of one kind that people scan and act on. A grid of cards fits items that are peers compared at a glance (devices, groups, chargers, accounts), items that each carry a small chart or preview, or a wide pane where a list would leave half of it empty. Cards cost height per item, so a list of hundreds stays rows.
- **Sections.** In one column, a section is a header and its content with the section gap. Side by side in a grid, each section is a panel: a soft fill or a hairline border, one radius, panels in a row at one height.
- **Detail.** Opening an item drills in, replacing the list with the item and the header with the path back, when the item has more than a few facts. A side panel fits when people compare items while reading one, and a popover only a handful of facts.
- **Settings and secondary places.** A place in the main content (reached from the sidebar's foot or a header glyph) fits when people configure there for more than a moment, and a sheet fits a short, single purpose task. A whole settings area is never a dialog floating over the content.
- **Long lists.** A ranked list shows its first rows and opens the rest in a panel or a page, never by growing in place and pushing the page down.
- **Summaries.** A figure with its comparison and the chart that splits it fits when people come to check a number, and is absent when they do not.
- **Hover.** A row's commands fade in over a reserved slot at its end, on hover or keyboard focus. A soft fill marks hover only on navigation (a sidebar, a menu, picker options). Content rows, in a card or on the page, take no fill and show the pointer.

## Defaults
### Layout
- Spacing scale 2, 4, 6, 8, 12, 16, 20, 24, 28, 32; 28 between sections, 12 from a section header to its content, 16 pane gutter.
- Columns: forms 720, dashboards and tables 1440; sheets 460 for confirmations, 560 for details or a picker, 640 for lists and sectioned settings.
- Bars: pane bar 40, tab bar 36, list toolbar 44; controls 28, text buttons 22.
- Density: table row 36, 44 for two lines; form row 52; card padding 16.
- Alignment:
  - Every band starts and ends on its pane's margin line.
  - A corner control sits as far from the top edge as from the side, and a block's insets are equal on opposite sides.
  - Nested radii are concentric: the inner radius is the outer minus the inset.
  - A section title aligns with the text of its content, not with the leading icons.
- Rows: leading marks sit in one reserved column and trailing values in a reserved right aligned column. Facts beyond the title and one meta line join the meta line with a middle dot or get a column, a second line or a card. A fact people scan the list for never leaves the row.
- Text that does not fit gets room first: a wider column, or a second line for the one growing column. Only where neither works is it truncated, with an ellipsis and a tooltip.

### Color
- Every color is a token. Grounds and inks are achromatic. Lines and fills are the text color at low opacity, because alpha stays right when surfaces stack:
  - Light: border 7.5 to 10 percent, fill 4.5 percent, hover 3.5 to 5 percent.
  - Dark: border 9 to 10 percent, fill 6.5 percent.
- Hover is lighter than selected (3.5 and 6 percent in light).
- State tones are ok, warning, danger, done (violet) and live blue, each as a dot, a text and a fill. A state is also said in words or shape, never hue alone.
- Accent is black by default and marks what can be acted on or was chosen.
- Charts use eight categorical hues and a seven step sequential blue, shared by every product. Each series keeps its slot everywhere, and a hardcoded hex in a chart is a bug.
  - Categorical, light: `#2a78d6 #eb6834 #1baf7a #eda100 #e87ba4 #008300 #4a3aa7 #e34948`
  - Categorical, dark: `#3987e5 #d95926 #199e70 #c98500 #d55181 #008300 #9085e9 #e66767`
  - Sequential: light `#86b6ef` to `#1c5cab` and dark `#6da7ec` to `#184f95`, through `#2a78d6`
- Shadows under floating surfaces are `0 12px 32px` at 14 percent in light and 45 percent in dark; a composer takes `0 1px 3px` at 4 percent.

### Shape
- Radius 8 on controls and rows, 12 on panels, cards and floating surfaces, 5 on badges. Capsules are for dots, avatars, tracks and, where the platform file says so, controls.

### Type
- Sizes 12, 13, 14, 20 and 24: body 13, meta 12, navigation and section titles 14, figures 20, page title 24. The platform file adds or replaces sizes.
- Titles and figures are medium. Numbers are tabular wherever they change. Monospace is only for code, hashes, addresses and copyable identifiers.
- Text is set through a role or a type scale utility, never a raw size.
- Section titles sit a step quieter than content, in the secondary ink.

### Motion
- Durations: fast 150 ms for hover and press fills, switches and chevrons; fold 200 ms for content opening in place; sheet 250 ms, entering from 95 percent scale; nothing over 300 ms except a digit roll, 500 ms.
- A pressed control scales to 0.97.
- Ease out; transform, scale and opacity only, with scoped property lists.
- Under Reduce Motion every duration is zero, or as near zero as the platform allows.
- Content opening in place is driven by the state change on a spring with no bounce and clipped to its own bounds. Closing fades without sliding back.
- A pending choice is marked immediately. A switch within the same scope holds the view height and dims the last result to half opacity until the next arrives. The old result keeps its old identity until then, and actions that would be ambiguous between the two are prevented.
- Live work is a dot matrix (5 by 5, blink periods 0.9 to 1.4 s).
- A figure that changes as it is watched rolls its digits.
- A first load without usable data draws its frame immediately and, after 400 ms, placeholders shaped like the final content, with no stock spinner, bouncing dots or centered "Loading…".

### Copy
- Commands and menu items are title case, at most four words besides values. Labels, descriptions and messages are sentence case. An ellipsis appears only when a command asks for more.
- A subtitle, footer or empty state is one short plain sentence on what the person gets, never how the product does it.
- No em dash, en dash or spaced hyphen as sentence punctuation in any product string; ranges read `5 to 100`.

## Components
- **Sidebar**: navigation, rows at the platform file's height, the selected row on the selected fill, one trailing mark at most; groups parted by space.
- **Header**: the location, and the page's commands as glyphs or soft buttons.
- **Button**: weights `ink` (finishing only), `soft`, `text`, `icon` (with a tooltip); heights 28, text 22.
- **Menu and select**: sized to its content. A select shows its chosen option's label, never its raw value. The trigger stays pressed while open.
- **Destructive command**: the last group of its menu after a separator, through one shared component whose confirmation starts focus on Cancel.
- **Row**: each kind of item has one row built from shared parts: a mark, a title, one meta line, a trailing value or state, and its commands at the row's end. A different kind gets the anatomy its data needs. The row itself is the click target for its primary move, with no separate button for it.
- **Card**: one card component for every grid: a soft fill, its title and trailing state on one line, then its figure or chart.
- **Toast**: for a result that does not show where the person is. One at a time, a capsule at the bottom centre with a glyph and at most four words, gone after 1.8 s. A failure is an alert, not a toast.
- **Empty state**: centred where the content would be: a title, one sentence, at most one next step.
- **Stat and figure**: label in meta, number in the figure role, one detail line.
- **Key and value**: a label on the left and its value on the right, rows parted by inset hairlines, no frame.
- **Entity header**: a detail opens with the subject's mark, its name, one meta line, and at most two commands.
- **Chart**: one shared chart frame with shared theme, tooltip and legend, entrance animation off, one height across loading, empty, error and loaded. A part of a whole shows at most eight slices and the rest as "other".
- **Chart tooltip**: floats above every surface beside the pointer, never clipped by a pane. It names the shared qualifier once and lists non-zero series in descending order, at most eight rows.
- **Badge**: its tone's fill with the word in its tone's text, never where a command would sit.
- **Disclosure row**: a leading chevron that turns as it opens; children indented so their marks line up with the parent's title.
- **Status**: a dot in a state tone at the end of a row that already exists, with details in the tooltip and its commands on the page that owns the subject.
- **File browser**: the path as a breadcrumb that is always shown, beside a button to the enclosing folder. Entries are rows, folders first, each an icon and the name over size, kind and date. Search and sort sit in the bar above. Never a column table.
- **Capacity**: storage or quota is one bar parted by category in the categorical palette over its limit, then one row per category with its size.
- **Log view**: monospace lines with the time muted. A line is red or orange only when it states error or warning itself. The view follows the newest line until the person scrolls up, then a capsule offers the way back with the count of new lines.

## Reject
### Measured
Each line names the finding of the web detail audit (`verify-ui`, `review-ui`) that catches it. A native surface is judged against the same lines from its captures.
- `layout-shift`: content that moves when data arrives or on hover → late values replace their placeholders in place; hover changes no geometry.
- `wrapped-label`: a short label broken onto two lines in a narrow column → it never wraps; only the one growing column wraps.
- `icon-off-centre`: an icon riding above or below its text's centre → centred within 1 px.
- `clipped-text`, `overflow`: text cut with no ellipsis, a row wider than its panel → give the column the room, else an ellipsis and a tooltip.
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

## Before calling a surface done
- Every fact from before the change is still on the surface, and the ones people check most are visible without opening anything.
- Every transition was checked in frames captured mid change, and the alignment that matters (headers in one row, controls in one bar, insets on every side) was measured, not judged by eye.
- On the web, the detail audit ran after load and after each switch and reports nothing, or each remaining finding is accepted by name with its reason.
- A redesigned pattern lives in one shared component, and every place a search finds the old pattern uses it.
