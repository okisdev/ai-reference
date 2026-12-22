# Takeover review mechanics

## Find the author's baseline

The baseline is the last commit in the PR author's leading run of commits:

```bash
gh api repos/<o>/<r>/pulls/<n>/commits --paginate --slurp | jq -r 'add | (.[0].author.login // .[0].commit.author.name) as $a | reduce .[] as $c ({run: true, sha: null}; if .run and (($c.author.login // $c.commit.author.name) == $a) then {run: true, sha: $c.sha} else {run: false, sha: .sha} end) | .sha'
```

When a rebase or reset left every commit under the author's name, this returns the head. Use the head recorded before your first push instead.

## Replace the body of your existing review

This changes the body only, never the review state:

```bash
gh api --paginate --slurp repos/<o>/<r>/pulls/<n>/reviews | jq '[.[][] | select(.user.login=="<me>")] | last | .id'
gh api --method PUT repos/<o>/<r>/pulls/<n>/reviews/<id> -F body=@- <<'EOF'
<body>
EOF
```
