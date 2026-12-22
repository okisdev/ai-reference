# When the data does not exist

A question with no source needs a capture design before it can be a chart.

- **Follow the standard per field.** Where an upstream-implemented shape exists (a semantic convention, a wire format, an id format), take its names and semantics. Otherwise keep the product's own. Base the choice on read-only production fill rates (which optional fields are ever non-empty, what the free-form bag holds), because a spec comparison alone decides nothing.
- **Keep unknown keys.** They land in an attributes bag with a length cap, never rejected and never silently dropped, and the bag renders as a key/value ledger, never a raw JSON block. A field the system validates and then discards is a defect.
- **Keep old clients working.** Every shape today's clients send stays valid, and new fields are optional. An old field name stays accepted on write and returned on read as an alias of the new one, and stored rows migrate once so the dashboard renders one shape. Prove it with golden payloads built from the current client's real types, and record fixtures for a new wire format from a real client.
- **Merge two sources of one event** (a client report and a server span) on the standard id with a stated precedence per field, so that it is counted once.
- **Label demo data as example** and never backfill it into history. A view whose demo cannot reach back far enough says so.

Deliver the design as adopt, keep, and do not adopt with a reason each, a field mapping table, and waves. The first wave fixes the current channel's holes, so it is worth shipping even when the rest is deferred.
