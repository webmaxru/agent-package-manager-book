# Chapter 9 — Governance & Policy

Verdict: ACCEPT

Edition 1.3 · APM 1.0.0 (`microsoft/apm@0bed940a8fc4319254c7b32b29ef09de7eed03cc`)

Reviewed `content/chapters/governance-and-policy.html` · `git hash-object` `e7e62addc3eed1dada0e736a260ae4edd43e2376`.

The missing-package pilot isolates the consequence of changing enforcement. Counting one affected dependency rather than two warned checks gives leaders a useful rollout measure. The chapter explains why a successful source lookup alone cannot decide compliance.

I compared [verification](ch09-verification.md) with the tagged policy schema, `enterprise/apm-policy.mdx` and `reference/cli/audit.md`. The strict RC selector, host qualification, parent restrictions, required machine floor, scope-specific selection, audit replacement versus additive policy and conflicting flags (usage exit 2) are distinguished correctly. The local controls support the pass/warn/block differences without claiming private discovery. The fleet example needs to follow the rule taught here; see [Chapter 11](ch11-review.md).

No blocking findings in this chapter.
