# Craft rules

Rules for judging UI where the design system is silent. The system outranks them wherever it states its own values. Cite a rule here only for what the system leaves open, and never as a demand for a particular look.

This file holds chosen values and traps. Well-known practice applies without being listed: judge accessibility against WCAG AA and the platform's guidelines, and cite the criterion.

## Layout

- Use the product's spacing scale, or 4 point steps when it has none. Optical adjustments inside a control are allowed.
- Where whitespace carries the grouping, separate independent groups by about twice the distance inside them. Compare the actual edges again when columns stack.
- Set a nested radius to the outer radius minus the padding between them (outer 16 with 6 padding gives inner 10).
- Give every interactive target at least 40 by 40 points (44 on touch only surfaces), with 8 points between neighbors. A smaller visual may extend its hit area.
- Give a view one primary action, at the bottom end of a form or dialog.
- Hold prose to 45 to 75 characters per line. Tables and code may run wider.
- Check 320, 375, and 768 points wide, and 200 percent zoom, for horizontal scroll and clipped controls.
- Reserve the space of anything that loads later.
- Allow 30 to 40 percent extra width for translated labels, with minimum widths on controls and never fixed ones.

## Color

- Reserve color for meaning: one accent for the primary action and the current selection, plus fixed status colors.
- A raw hex, rgb, or named color in component code is a finding.
- Measure contrast on rendered pairs, not on tokens, in both themes and in every state, including placeholders. A disabled control whose label matters reaches 3 to 1 against its surface, which WCAG does not require.
- Build the dark theme as its own palette: raised surfaces are lighter, accents are desaturated, and light shadows are not reused. Check images, charts, and logos with baked in backgrounds.
- Tint neutrals lightly toward the brand hue instead of using pure black on pure white.
- Remove a control that can never apply here. One that is disabled only for now says why nearby.

## Type

- Draw sizes from one scale of at most 6 to 8 steps, with a ratio between 1.125 and 1.25, and use 2 or 3 weights per surface.
- Set body text at 16 px or larger on the web (17 points on iOS), and nothing meant to be read below 12.
- Set line height at 1.4 to 1.6 for body text and 1.1 to 1.3 for headings.
- Right align numeric columns on the decimal, header included, and use tabular figures for anything compared or updated in place.
- Wrap by default. Truncate only where the full text is reachable.

## Motion

- Animate only to explain a change (entry, exit, reorder, cause and effect), never on high frequency or keyboard driven actions.
- Take 100 to 200 ms for small elements, 200 to 300 ms for panels and menus, and 300 to 500 ms only for full screen or large distance moves.
- Enter with ease out, and exit in about 60 to 70 percent of the enter duration. Use ease in out between two resting points, and linear only for progress and continuous loops.
- Start an entry at scale 0.95 or above with opacity, never from 0. A popover grows from its anchor and a modal from the center.
- Make motion interruptible: a new input retargets from the current value, so state that can reverse uses transitions rather than keyframes.
- When the person opens content in place, move its siblings in the same animation that reveals it inside its own clipped bounds. Otherwise it fades in over neighbours that have not moved yet.
- Turn on reduced motion and check that movement becomes instant or a short fade while essential progress stays visible.
- Show press feedback within 100 ms (scale 0.97 to 0.98, or a tonal change), and hover effects only where hover exists.

## Copy

- Label a control with what happens (Save changes, Delete project), never OK, Submit, or Yes, in 1 to 3 words. A destructive confirmation names the object and the consequence, and its button repeats the verb.
- Use sentence case, active voice, and present tense, with no exclamation marks.
- Delete explanatory text before shortening it: a hint, footer, or row note survives only when the user would decide or act differently without it.
- Show the exception, not the norm. A fact that is the same or normal on most rows (a current version, an active state, a unit after each number, a label prefix) is said once by the group, and appears as a word only on the row where it differs. A value or state people rely on moves to the group and stays on screen. A sentence that explains or instructs does not move: it falls under the rule above.
- Drop a repeated label prefix or unit whole. Do not shorten the prefix to one word or fix the unit's plural.

## Internationalization

- Keep one interface language per view, including accessible names, validation, the page title, and the component kit's defaults.
- Isolate inserted values from the sentence's direction, and mark text in a known different language with `lang`.
- Write for the region in the locale tag: Taiwan and Hong Kong wording differs from Mainland wording beyond the characters, as do Brazilian and European Portuguese. Test key terms against the product's glossary or the platform's own regional interface.
- Keep one form of address per locale (German du or Sie, Japanese polite form).
- Take the date order and separators from the locale, and the time zone from the data or account. Change how an amount is written, never its currency or value, and name the currency when its symbol is shared (US$ beside NT$).
- Use the punctuation and line breaking of the script, with no forced capitals or added letter spacing where the script has neither.
- Measure overflow past both edges in right to left layouts, because the detail audit reports only the right edge.

## States

- Show a skeleton or inline spinner shaped like the final layout only after 200 to 300 ms, and hold it for at least 400 ms once shown.
- Test names of 100 or more characters, one unbroken string, counts in the millions, zero, one, and thousands of items, and Chinese, Arabic, and Thai text, which needs taller lines.
- Give offline, permission denied, and an expired session their own message and exit.
