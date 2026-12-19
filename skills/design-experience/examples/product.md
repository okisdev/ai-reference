# A repair booking on phone and web

This illustrative design is the bar because every decision says what the person sees next and what they keep, including when the app closes in the middle of a booking.

**First result: a boat is booked in for repair and the owner has the date.** The current route asks for company details, a logo and staff invitations first. None of them is needed to book, so they move to the moments that use them. The new route is boat, problem, date, **Book repair**.

Established from the code: bookings require a boat and a date, the server rejects double-booked bays, and drafts exist only in memory. Assumed: yard staff share phones between shifts.

## What each person gets

| Person | What happens |
|---|---|
| First use | The schedule opens with "No repairs booked yet" and **Book the first repair**. The yard's address is asked for when the first confirmation is sent. |
| Returning | Opening the app shows today's schedule. Tapping a "Bay 2 is free" notification opens that day, even with a draft waiting. The draft stays as "Unfinished booking: Heron" above the schedule. |
| Frequent | **Book another** keeps the owner and the bay and clears the boat, problem and date. On the web, `N` starts a booking. The confirmation to the owner is never sent from a remembered choice. |
| Interrupted | The draft opens at the first missing answer, with "Saved on this phone, 14:10". It reads "Saved to your account" only once the server has it, and only then appears on the web. |
| Restricted | Apprentices may prepare a booking but not confirm it. The screen says so at the start, and the button reads **Send to a manager**. The booking holds no bay while it waits. Approval opens the same booking, ready to confirm. |

## Adding a boat while booking

Typing "Hero" in the boat field shows matching boats, then **Add "Hero"**. It asks for the name and the owner; length and engine can wait for the repair. Saving returns to the booking with the boat selected and the problem text as it was. Canceling returns without it. If saving fails, the form stays open with its contents. The boat remains in the yard's list if the booking is abandoned, and the form says "Adds Hero to your boats".

## What survives

| State | Back | App closed | Sign-out | Another device |
|---|---|---|---|---|
| Booking draft | Yes | Yes | Locked to the account that wrote it | After it syncs |
| Chosen day and bay filter | Yes | Yes, for the same day | No | No; on the web it is in the address |
| Sent booking | Yes | Yes | Yes | Yes |

## Waiting and failure

- **Bay taken while the draft was open:** "Bay 2 was booked for Tuesday. Everything else is saved." The next free dates are offered in place.
- **Connection lost after Book repair:** "Checking whether this was booked." The app looks the booking up by the identity it sent, and offers **Book repair** again only when the server has no such booking.
- **Schedule refresh fails:** the schedule stays with "Updated 13:55" and **Refresh**. If the person was removed from the yard, the schedule closes instead.

On the phone, adding a boat is a sheet over the booking; on the web it is a panel in the page. In both, focus enters the name field and returns to the boat field.

## Your decision

Should a booking waiting for a manager hold its bay? I recommend no, because a forgotten request would block a bay. Choose yes if approvals usually take minutes.

## Checks, not run yet

1. Start a booking on the phone offline, type the problem, terminate the app and reopen. The draft opens at the date with the text intact, and the web does not list it.
2. Drop the response after **Book repair**, then reopen. One booking exists.
3. Sign in as a second person on the same phone. The first person's draft is neither shown nor counted.
