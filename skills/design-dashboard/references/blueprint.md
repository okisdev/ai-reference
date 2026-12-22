# The blueprint

The user reads the blueprint before any code changes, and the implementation packages are cut from it. Publish it through the harness's artifact surface when one exists, and revise it in place at the same link. Otherwise write it as markdown in the scratchpad. The repository gets a docs file only when the user asks.

## Sections, in order

1. **Verdict.** Three short paragraphs: what is wrong in one sentence, what the direction is, what most of the return costs. When an earlier redesign changed the right thing the wrong way, say so ("right about density, wrong about form").
2. **Diagnosis in measurements.** The density table against the contract, the five layers, and the existence review.
3. **What each reference contributes.** One row per reference project: what is taken, what is deliberately not taken, and why, with its recent direction dated from its git history.
4. **Interaction grammar.** The rules every screen obeys: a click on any dimension is a filtered navigation whose URL is shareable; one inspector container for detail when the list must stay in view; state color by semantics; the empty state ladder (skeleton with the real footprint, no data with one cause, unreachable stats annotated in the column, a global banner when the source is down); the command palette as second navigation.
5. **Data plane.** Where each screen's data comes from, what is fetched and discarded today, which seams do not exist yet, and the transport (push, poll, request scoped cache). Design a missing seam per [capture.md](capture.md).
6. **Component system, now to target.** One row per layer (frame, tokens, primitives, charts, large tables, stat tiles, states): what exists, what replaces it, from which reference.
7. **Screen by module map.** One row per sidebar entry, modules listed top to bottom with new, kept, and dropped marked, and the question each module answers.
8. **Chart vocabulary.** The few forms chosen, each with its job, and every candidate not built with its reason.
9. **Fork decisions.** Every fork the research exposed, decided on the spot with its basis: font, ground, kit port versus vendor, sidebar resizable or fixed, drawer versus page, rendering engine, time range scope. No row says either is fine.
10. **Implementation waves.** What each wave is parallel with and what it waits on.
11. **Quantified gain.** Rows per screen, content width, and hairlines per panel, before and after; tiles that carry a trend; charts that answer a question a table cannot.
12. **Open decisions.** The product decisions the user owns, in one numbered list with a recommendation each, so one reply approves or delegates all of them.

## Wireframes

Draw one per page, as a monospace or CSS mock block, from real series read read-only from production or staging, never lorem rows. Table bodies may be layout only. Caption each with the viewport and the count of ruled objects on the page. A tile shows its window and comparison, a chart its trailing sentence, and a strip a selected day. A column or panel whose data does not exist yet carries a visible not-yet-real marker in the wireframe itself, not in a footnote.
