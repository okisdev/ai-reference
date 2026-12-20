# Carry one locale from request to result

Use this when the product serves, or the request adds, more than one language or region. For a single locale keep formatting in one place and add no framework.

## Resolve it once

- Write the order down and implement one resolver shared by the relevant entry points. A usual order is the locale in the address, the saved account choice, the device choice, the browser's accepted languages, then the default. Match against the supported list and return one supported tag.
- Give indexed public pages an address per locale, with a self canonical link and alternate links between the translations that exist. Never redirect an explicit localized address because of a browser header or an IP address.
- Keep language, region, time zone and currency as separate values. A change of language alone never changes a price, a market, a legal entity or the instant of an event.

## Render it on the server

- Render the document language, direction, title, metadata, messages and formatted values in the resolved locale in the first response. Hydrate from the same locale, catalog version, time zone and reference time. Reading the browser's language or clock during the first client render makes the two outputs differ.
- Scope the locale to the request. A module-level current locale leaks between concurrent requests.
- Send only the messages the client components on this route need. Keep server-only text on the server.
- Include the resolved locale in the key of every cache holding localized output. Give a shared cache an address per locale or a normalized key. Keep a response chosen from an account or a cookie out of a cache keyed by address alone.
- Set a fallback per locale and mark fallback text with its own language. Never show a raw key. Report a missing message without failing the page.

## Keep words out of contracts

| Value | Exchange | Display |
| --- | --- | --- |
| Status, error, category | Stable code with typed parameters | Message chosen by code, with a safe default for an unknown one |
| Money | Minor units or decimal string plus currency code | Number format for the reader's locale in the original currency |
| Instant | UTC timestamp, plus the zone when the place matters | The zone the event belongs to, named when it differs from the reader's |
| Calendar day | Date without a time | Never shifted through a time zone |
| Authored content | Text with its language | The requested translation, or the original marked as such |

- Keep business decisions, storage, pagination and identity independent of translated labels. Use locale collation for presentation where appropriate. Parse localized number and date input at the edge and validate the canonical value on the server.
- Keep the old representation intact. Add fields only if every supported decoder tolerates them. For strict readers use a negotiated representation or versioned endpoint and support service rollback in the new client.
- Resolve email, notifications, exports and jobs for their recipients. Preserve the promised language at creation or resolve the current preference at delivery according to the product's policy.
- Write whole messages with named parameters and plural rules. Sentences joined from fragments cannot be reordered or inflected.

## Prove it

1. Request the page without JavaScript in each affected locale, one of them right to left when supported. Check language, direction, title, text and formats in the returned HTML, then load it and expect no hydration mismatch or change of language.
2. Interleave two locales at the origin. Then fetch the same public content through the real cache in both language orders, using each language's URL or negotiated variant. Verify text and language on cold and warm responses.
3. Run the oldest supported client against the new response, then send an unknown code to the new client.
4. Remove one message and check the fallback. Compare the saved amount, instant and day before and after a change of language.
