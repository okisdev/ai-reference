# A review that clears the bar (illustrative)

This review is the bar because the author can apply every fix as written and can see exactly what nobody has checked yet. Files, lines, and values are invented.

````
Reviewed the uncommitted diff (4 files) against `design-systems:acme/DESIGN.md` (extends `base`). Verdict: not approved, 4 blocking.

Color
- BLOCKING `src/ui/badge.tsx:22`, system rule "no raw color where a token exists": `background: '#16a34a'`. Fix: `var(--green-9)`.
- BLOCKING `src/routes/orders.css:48`, system Reject "a gradient fill → a flat token fill": `linear-gradient(90deg, #fff, #eef)`. Fix: `background: var(--gray-2)`.

Motion
- BLOCKING `src/ui/drawer.tsx:57`, system Motion "enter 180ms cubic-bezier(0.2, 0, 0, 1)": `transition: transform 300ms ease-in`. Fix: `transition: transform 180ms cubic-bezier(0.2, 0, 0, 1)`. Craft: ease-in delays the first frame the user sees.

States
- BLOCKING `src/routes/orders.tsx:81`, system principle "every list has three states": the order list renders rows only, no empty or error state, and the loading state is the first render with no skeleton. Fix: add the empty row ("No orders yet. They appear here after checkout."), the error row with a retry, and the 5 row skeleton from `src/ui/table.tsx`.

Layout
- POLISH `src/routes/orders.tsx:94`, craft type "right align numeric columns on the decimal": the total column is left aligned. Fix: `text-align: right; font-variant-numeric: tabular-nums`.

Copy (6 strings that are not labels or values; 2 kept)
- SHOULD-FIX `src/routes/orders.tsx:102`, craft copy "delete explanatory text before shortening it": every unpaid row carries "Payment syncs from Stripe every hour". Nobody acts on it per row. Fix: delete it; the one row whose payment failed shows the verb "Retry payment".
- SHOULD-FIX `src/routes/orders.tsx:96`, craft copy "show the exception, not the norm": each meta line reads "Created 3 May · v2 checkout · EUR". Fix: date only; "v1 checkout" appears on the rows still on it.

Accessibility: no findings. The drawer close button has `aria-label="Close order details"` and 44 by 44 hit area (`drawer.tsx:63`).

Checked in the browser (verify-ui, `localhost:3000/orders`, light, 1440 wide): layout, color, motion (recorded the drawer enter, measured 300ms), the populated state.
Checked in code only: dark theme, the 360 wide layout, the error state, keyboard focus order. Not reviewed: type, because the diff touches no text styles beyond the lines above and I did not render at a second size.

Repeated finding: raw hex colors appear at 4 sites (`badge.tsx:22`, `orders.css:31`, `orders.css:48`, `drawer.tsx:12`). Reported once. Proposed check `no-raw-color` for the system (stylelint, `#[0-9a-fA-F]{3,8}` outside `tokens.css`); awaiting your yes before it goes to design-system.

No files were changed.
````

Why it clears the bar:

- Every broken system rule is blocking, the slow drawer included.
- The states judged only in code are named, and the type register is reported as not reviewed.
- The repeated caption is deleted, and the one row that can act gets a verb in its place.
- The raw color at four sites becomes one proposed check.
