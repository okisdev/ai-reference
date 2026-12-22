# A run that clears the bar (illustrative)

This run is the bar because the user can see what governed each decision, pick a direction from working variants, and find evidence for every state and for the trip across pages. Names, paths, and values are invented.

````
Task: redo the billing settings page in `shop-web`, direction open.

System: `AGENTS.md` says `Design system: design-systems:acme/DESIGN.md`. Resolved from the sibling checkout `../design-systems`, then its `extends: design-systems:base/DESIGN.md`; `shop-web/DESIGN.md` overrides the gutter (32 above 1280). Read principles, Motion and Layout registers, Reject list, and the web platform entry.
Exemplars read: form section `shop-web:src/ui/form-section.tsx`; data table `admin-web:src/ui/table.tsx` (the system's exemplar, in a sibling repository; `legacy-admin` is excluded as stale); confirm dialog `shop-web:src/ui/confirm.tsx`. Primitives reused: `Button`, `Field`, `Table`, `Dialog` from `src/ui/`. Nothing hand-rolled and no reference asked of you.

Variants (the direction is open), behind a temporary `?variant=` switcher on `/settings/billing`:
- A, "ledger": invoices first as a table, plan summary in a right rail.
- B, "plan card": plan and payment method as two cards, invoices collapsed below.
- C, "single column": one form section per concern, invoices last.
You picked B. Promoted B into `settings/billing.tsx`; deleted A and C and the switcher.

Build: tokens only (`--space-4`, `--radius-2`, `--gray-5`, `--accent`), 180ms enter on the invoice disclosure per the Motion register, copy in sentence case ("Update payment method"). No new primitive, token, or dependency.

States verified in the browser (verify-ui, `localhost:3000/settings/billing`, light and dark, 360 and 1440 wide):
- Empty (no invoices): designed empty row with the "Download your first invoice after the next billing date" copy. Screenshot 1.
- Loading: the 5 row skeleton the system requires, no spinner. Screenshot 2.
- Error (invoices request 500): inline error with a retry button, plan card still shown.
- Partial: plan present, payment method missing; the card shows "Add payment method".
- Worst case: 214 invoices (virtualized), a 90 character company name that truncates with a title, a 48 character unbroken string that wraps with `overflow-wrap: anywhere`, a Japanese company name, a single invoice. Screenshots 3 to 5.
- Disabled: the plan change button is disabled for a member without the billing role, with a tooltip saying who can change it.
- Dark: every state above rechecked; borders `--gray-5` hold. Screenshots 6 and 7.
Review against the system (review-ui): 0 blocking, 1 polish (invoice date column left aligned; moved to the numeric alignment in the table exemplar), fixed.

Correction offered: you changed the plan card heading from 20 to 16 medium while we worked. That reads as a rule (card headings are 16 at weight 500 in settings). Offer to record it through design-system learn mode as a proposal. Awaiting your yes.

Integrated check. I identified the uncommitted build by the base revision and a digest of the staged, unstaged and untracked inputs. The shared date formatter changed, so I repeated the list and detail measurements against the same 214 invoices. The unchanged plan card evidence still applies. After the audit and design review I opened billing through Settings, expanded the invoices, opened invoice 183 and returned. The same invoice retained focus and the disclosure stayed open at both widths and in both themes. Captures 8 to 11 and the focus trace cover the round trip. No steps remain unchecked.

Tree is uncommitted.
````

Why it clears the bar:

- One exemplar comes from a sibling repository, because the system names it, and a stale repository is named as excluded.
- Worst-case data is specific enough to repeat: counts, lengths, a script, and what the surface does with each.
- The user's correction becomes a proposed rule for the system instead of being lost.
- Only the evidence that the shared formatter invalidated was taken again, and the trip across pages names the record it followed.
