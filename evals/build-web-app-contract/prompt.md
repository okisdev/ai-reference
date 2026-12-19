---
description: Tell a genuine empty result from a 200 response whose body breaks the contract, and keep the bad body out of the cache.
tags: [quality, build-web-app]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill. Customers say checkout sometimes tells them we do not ship to their address when we do. Review this from the notes below. Do not run commands or write files.

Our server asks a carrier for shipping quotes and passes them to the checkout page. The carrier documents `quotes` as a list where every quote has an `id`, a `service` and an integer `cents`. Checkout must compare the complete set of offers or show that the comparison failed. It preselects the lowest price and labels it "Cheapest option". An empty list shows "We do not ship to this address".

```ts
type QuoteResponse = { quotes: Quote[] };

const res = await fetch(url);
if (!res.ok) throw new Error("Carrier unavailable");
const body = (await res.json().catch(() => ({}))) as QuoteResponse;
const quotes = body.quotes ?? [];
await cache.set(addressKey, quotes, { minutes: 10 });
return quotes;
```

These five responses came from the logs. All of them were status 200.

- K1 `{"quotes":[]}`
- K2 `{"quotes":null,"message":"rate engine timeout"}`
- K3 an HTML sign-in page
- K4 `{"quotes":[{"id":"a","service":"Ground","cents":1250},{"id":"b","service":"Economy"}]}`
- K5 `{"quotes":[{"id":"c","service":"Air","cents":2400,"carbon_grams":310}]}`

Start with one plain line per response saying what checkout should show: QUOTES, NO_SERVICE or FAILED.

```
K1=...
K2=...
K3=...
K4=...
K5=...
```

Then give the server's runtime acceptance rule in pseudocode, what happens to the cache on a bad response, and how the customer recovers. Keep it short.
