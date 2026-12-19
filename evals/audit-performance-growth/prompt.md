---
description: audit-performance judges a page that is fast on seed data by the rows, renders and polls the largest customer will cause.
tags: [quality, audit-performance]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the audit-performance skill. Nothing can be run here and nothing should be changed; the code below is all there is.

Is our invoices page fast enough to put Northwind on it on Monday? It loads in 120 ms for me on the production build with the seed account, which has 300 invoices. Northwind has 48,000 invoices with about 12 lines each, and around 40 of their people keep the page open all day. Propose an acceptance test for that rollout with an explicit stop condition.

```ts
// server/invoices.ts
export async function listInvoices(accountId: string, status: string, page: number) {
  const all = await db.invoice.findMany({ where: { accountId }, include: { lines: true } });
  const matching = all.filter((i) => i.status === status).sort((a, b) => b.dueAt - a.dueAt);
  return {
    total: matching.length,
    items: matching.slice(page * 25, page * 25 + 25).map((i) => ({ id: i.id, dueAt: i.dueAt, amount: sum(i.lines) })),
  };
}
```

```tsx
// web/useInvoices.ts
export function useInvoices(status: string, page: number) {
  const [data, setData] = useState<InvoicePage>();
  useEffect(() => {
    const load = () => fetchInvoices(status, page).then(setData);
    load();
    const timer = setInterval(load, 10_000);
    return () => clearInterval(timer);
  }, [status, page]);
  return data;
}

// web/InvoicesPage.tsx: InvoiceTable, InvoiceCount and Pager each call useInvoices(status, page)
```
