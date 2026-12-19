# A rejected experience design

This illustrative draft reads as complete and leaves the person stranded at every point where something goes wrong.

> **Onboarding.** A five-screen welcome tour introduces the product, then asks for notifications, contacts and a profile photo. The journey is complete when the tour is finished.
>
> **Returning users** always resume on their last screen. **Power users** get an advanced mode.
>
> **Adding a client.** The invoice links to the Clients page, where the user can create one and then go back.
>
> **Permissions.** Buttons a user cannot use are disabled.
>
> **Loading.** Show a spinner, then "No invoices" if the list is empty. On any error, show "Something went wrong. Try again."
>
> **Sync.** Progress is saved automatically, so users can continue on any device. The most recent edit wins.
>
> **CLI.** Run `init` to get started. If it fails, delete the folder and run it again. Version 4 has breaking changes; see the changelog.
>
> This will raise activation by 30%.

- The tour comes before the job, and its end is counted as success. The first result is an invoice sent.
- Three permissions are requested before any action uses them, so the person cannot judge the request.
- Always restoring the last screen overrides the link or notification the person just opened.
- "Advanced mode" makes frequent people find a setting. Nothing says which repeated step gets shorter.
- Leaving the invoice to add a client loses the place, the typed name and perhaps the invoice, and the new client is not selected on return.
- A disabled button gives no reason, no person to ask and no route back once access is granted. Nothing says the server checks too.
- The spinner replaces content already on screen, and a failed request could read as "No invoices".
- "Try again" after a send whose outcome is unknown may send twice.
- "Saved automatically" never says where. Work that exists only on the phone is promised on the web, and the last edit silently deletes the other.
- Deleting the folder does not remove what `init` created remotely, so the second run makes another. Neither the cause nor the next command is given.
- The upgrade does not say who must act, what a teammate on version 3 will see or whether going back works.
- The 30% has no source.
