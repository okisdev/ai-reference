# Carry one locale from request to result

For a single locale, keep formatting in one place and add no framework.

- Implement one resolver shared by the relevant entry points. A usual order is the locale in the address, the saved account choice, the device choice, the browser's accepted languages, then the default. Never redirect an explicit localized address because of a browser header or an IP address.
- Keep language, region, time zone, and currency as separate values. A change of language alone never changes a price, a market, a legal entity, or the instant of an event.
- Send the document language, direction, title, and formatted values in the first response. Hydrate from the same locale, catalog version, time zone, and reference time. Pass the locale explicitly to loaders and jobs, because a module-level current locale leaks between concurrent requests.
- Give a shared cache an address per locale or a normalized key. Keep a response chosen from an account or a cookie out of a cache keyed by address alone.
- Mark fallback text with its own language, never show a raw key, and report a missing message without failing the page.
- Exchange a stable code with typed parameters, money as minor units or a decimal string plus its currency, and an instant in UTC plus the zone when the place matters. Show an event in its own zone, named when it differs from the reader's. Never shift a calendar day through a time zone.
- Resolve email, notifications, exports, and jobs for their recipients. Decide whether each keeps the language promised at creation or uses the current preference at delivery.

## Prove it

1. Check the returned HTML without JavaScript in each affected locale, one of them right to left when supported. Then load it and expect no hydration mismatch or change of language.
2. Interleave two locales at the origin. Then fetch the same public content through the real cache in both language orders, cold and warm.
3. Run the oldest supported client against the new response, send an unknown code to the new client, and run the new client after the service rolls back.
