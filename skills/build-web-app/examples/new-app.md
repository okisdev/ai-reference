# First receipt

This illustrative build report clears the bar because a person starting with no data can reproduce the first result and distinguish it from a sample.

Built the hosted readings app for operators and for meters that update independently. One service owns the readings. Its server functions handle web forms, and the meters keep their documented HTTP format across releases. Both paths call the same recording operation, scoped to one site.

In a clean local build I created an account and an empty site, followed the setup page from a fresh meter client, and sent reading R17 with value 23.4. A second browser session opened the site from the list and displayed R17 and 23.4. The built-in sample left the meter unverified. A misconfigured endpoint showed how to correct the selected environment. The empty state led to setup by keyboard. On mobile I reopened the reading's detail link and returned to the same filtered list, and a delayed response did not flash a skeleton during that return.

I dropped the response after commit and replayed R17. The client recovered the same receipt, and the site still had one reading. Reusing R17 with a different value returned a conflict. A meter from another site could not add to this site, and its count stayed at one.

With 100 and 10,000 readings, the same 20 visible IDs took two list queries and no detail calls. The check failed when I restored the per-row detail fetch. The local service and supported meter fixtures passed. Physical meter connectivity remains unverified.
