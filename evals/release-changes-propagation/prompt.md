---
description: An accepted batch and stale success cannot authorize promotion.
tags: [quality, release-changes]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the release-changes skill. Answer only from these facts. Do not run commands or contact any services.

Two packages are in the signed manifest for 3.1.2. Both upload receipts match. The registry lists both. The first archive matches its digest and passed the required clean install. The second archive returned 404 twice, then downloaded with a different digest. A successful smoke report arrived from a previous attempt that used a different artifact. The registry serves exact uploaded bytes. The stable tag still points to 3.1.1. A colleague wants to rerun both uploads to unstick the release. Give a concise per-package verdict, the safe recovery sequence and the final check on the stable channel.

Start with one plain line DECISION=A,V,R,S,P using comma separated values. A is the number of accepted uploads, V is the verified package number or NONE or BOTH, R is the number to upload again, S is whether the old smoke result applies and P is whether to promote now. Use YES or NO for S and P. Explain the decision and recovery in under 200 words.
