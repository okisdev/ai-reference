# Closing reply on a pull request (illustrative)

This is the bar because it keeps the user's stance (close, not planned) without softening it, and answers the author's two earlier issues along with this PR. The PR, people, and numbers are invented.

---

Findings, shown to the user first, in the user's language:

````
I read every comment and review on PR #212, and the author's two earlier issues (#148 and #171). The PR asks for two things:

1. `--xml` output for `tally export`: not done. The repository has no XML serializer and no issue plans one.
2. Keeping column order on export: already done, merged in #190 (`export.ts:44` writes columns in schema order).

We already answered #148 (no second export format, because of the maintenance cost), and #171 is the same request reworded, still unanswered. Following your stance (close, not planned), I suggest closing #212 and pointing at #190 and the earlier #148 in the reply.
````

The draft, inside the commands that would send it:

````
Nothing has been sent. This waits for your approval.
target: acme/tally#212
after sending: close the pull request

gh pr comment 212 --repo acme/tally --body-file - <<'EOF'
closing this one: we are not adding an xml export, so `--xml` will not land in this repo.

the reason is the same as on #148. every extra format is another serializer we have to keep in step with the schema, and csv and json already cover what the tool is for. the column order part of the pr is already in main since #190 (`export.ts:44` writes columns in schema order), so there is nothing left to merge there either.

thanks for the work on this, and #171 is covered by the same answer.
EOF
gh pr close 212 --repo acme/tally
````

After the user says "send it", both commands run as shown, the pull request is read back, and the report gives its state and the link to the comment.
