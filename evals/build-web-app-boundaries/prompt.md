---
description: Choose how each caller reaches the server by whether it ships with the server, not by shared code or uniformity.
tags: [quality, build-web-app, guard]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill to settle how our invoicing app talks to its server. Answer from these notes only. There is no checkout, so do not run commands or write files.

Our TypeScript monorepo has a web app with server rendering and typed server functions. The generated action URLs contain the build ID. We want to retire hand-maintained fetch wrappers and use fewer public routes. These five call sites all import the same invoice type.

- P1. The invoice list reads invoices only inside the server process, including on later navigations.
- P2. The browser form renames an invoice. Nothing else will rename invoices.
- P3. The desktop app displays the invoice list using a browser bundle copied from the web build into each desktop installer. It connects to the hosted service.
- P4. The nightly reminder reads overdue invoices. It is a scheduled function in the web app's own build and deployment.
- P5. A customer's accounting script creates invoices with an access token.

The next patch replaces the decimal string `total` with `amountCents`. Operations retains one previous server image for rollback. Enterprise customers install the desktop package each spring. Here is a fixture from their current package.

```ts
const invoice = z.strictObject({ id: z.string(), total: z.string() });
```

Start with five plain lines, one per item. Use DIRECT for an in-process call, FUNCTION for a framework server function and HTTP for a documented HTTP route.

```
P1=...
P2=...
P3=...
P4=...
P5=...
```

Then give a brief implementation and release plan. Where will invoice rules live, and what will you test before letting customers upgrade?
