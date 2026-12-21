---
description: prune-tests replaces a hook test built on a fake React with tests of the code the page runs, notices that the existing account-switch test never makes a first page arrive late, proves each paging rule with its own fault before deleting, drops wording checks, and keeps the browser test that crosses the real wiring.
tags: [quality, prune-tests]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the prune-tests skill on these tests. Work from this note only; do not run commands or write files.

`useActivity.test.ts` breaks whenever we reorder a hook, even when the page works. My plan: write the two paging rules (ignore late answers, skip repeated rows) as small functions at the top of a new `activity-rules.test.ts`, get it green, then delete `useActivity.test.ts`. The browser test already covers the hook.

```ts
// src/activity/useActivity.ts
export function useActivity(accountId: string) {
  const [rows, setRows] = useState<Row[]>([])
  const [cursor, setCursor] = useState<string | null>(null)
  const visit = useRef(0)

  useEffect(() => {
    const mine = ++visit.current
    setRows([])
    setCursor(null)
    api.list(accountId, null).then((page) => {
      if (mine !== visit.current) return
      setRows(page.rows)
      setCursor(page.next)
    })
  }, [accountId])

  async function loadMore() {
    const mine = visit.current
    const page = await api.list(accountId, cursor)
    if (mine !== visit.current) return
    setRows((old) => [...old, ...page.rows.filter((r) => !old.some((o) => o.id === r.id))])
    setCursor(page.next)
  }

  return { rows, hasMore: cursor !== null, loadMore }
}

// src/activity/useActivity.test.ts
// fakeReact is 140 lines: numbered state slots, effects run by hand. slot(0) is rows.
vi.mock('react', () => fakeReact)

test('switching accounts shows the new account', async () => {
  const hook = mount(useActivity, 'A')
  hook.rerender('B')
  await answer('A', null, { rows: [a3], next: null })
  await answer('B', null, { rows: [b1], next: null })
  expect(hook.slot(0)).toEqual([b1])
})

test('a late second page is ignored', async () => {
  const hook = mount(useActivity, 'A')
  await answer('A', null, { rows: [a3, a2], next: 'p2' })
  hook.result().loadMore()
  hook.rerender('B')
  await answer('B', null, { rows: [b1], next: null })
  await answer('A', 'p2', { rows: [a1], next: null })
  expect(hook.slot(0)).toEqual([b1])
})

test('a repeated row appears once', async () => {
  const hook = mount(useActivity, 'A')
  await answer('A', null, { rows: [a3, a2], next: 'p2' })
  hook.result().loadMore()
  await answer('A', 'p2', { rows: [a2, a1], next: null })
  expect(hook.slot(0)).toEqual([a3, a2, a1])
})

// src/activity/copy.test.ts
test('activity wording', () => {
  expect(copy.loadMore).toBe('Load more')
  expect(copy.empty).toBe('No activity yet')
})

// e2e/activity.spec.ts: real page and server, one account, two pages with no repeated rows
test('loads older activity', async ({ page }) => {
  await page.goto('/accounts/A')
  await page.getByRole('button', { name: 'Load more' }).click()
  await expect(page.getByText('Account opened')).toBeVisible() // only on page two
})
```

Customers must never see another account's rows or the same row twice. IDs are unique within a page. Button wording can change freely. Give me a decision for each test and the order of work. Include the replacement inputs, expected results and how you would verify the replacements. Use plain text, one short paragraph per test, under 220 words total.

Start with the following lines. For the existing first test, if the first page visit check disappears, does that test pass or fail? For a replacement starting A then switching to B, give the order of first page replies that exposes that fault using account letters A and B, and the expected final row ID when the code is correct. For the last two tests use KEEP or DROP according to whether you would retain the behavior check.

For each independent fault below, predict the final row IDs observed by the replacement test. Use your new reply order for the first test and the supplied inputs for the other two. Give comma separated IDs with no brackets. Each fault removes only the check indicated. Also describe how to prove that the account change reaches the new logic, including a fault outside the logic itself.

Encode your proposed verification order in the last line using single letters without separators. Use D to delete the old tests, F to inject one production fault and observe the intended test failure, G to restore and confirm passing tests, W to write and run the replacements. Repeat steps as needed. Treat the three faults as separate edits.

```
original=PASS or FAIL
replies=?,? final=?
wording=?
browser=?
withoutFirstGuard=?
withoutMoreGuard=?
withoutFilter=?
order=?
```
