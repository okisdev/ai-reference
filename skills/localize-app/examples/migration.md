This read-only review sets the bar because it separates a reproduced boundary error from coverage that the available evidence cannot prove.

A booking site's confirmation and invitation use the same mail function. For the fixture `zh-Hant-TW`, browser resolution gives Traditional Chinese while the service selects English. The normal browser shortens the tag before sending, so this proves a defect for direct requests. It does not establish that every booking confirmation is wrong.

1. Share supported tag resolution between the browser and the mailer after parsing each input. Compare the results for raw and shortened tags, conflicting script and region, weighted preferences, and unsupported languages.
2. Separate who receives the result. A traveler booking for themselves receives the confirmation in their booking language. A staff member booking for someone else uses the traveler's delivery preference. An invitation to a French-speaking member uses that member's preference, and one to a new address uses the documented invitation default. Capture the actual subject, body, and token destination locally.
3. Keep the existing framework, picker, and load recovery. Move the booking count into a complete parameterized message. Register a further language with its grammar in resources. No booking branch should change.
4. Verify one booking, a failed booking, and an invitation before migrating the remaining mail templates.

No mail sink or browser was available in this review, so delivery and first paint remain unverified.
