# Chapter 8 — Security by Default

Verdict: ACCEPT

Edition 1.3 · APM 1.0.0 (`microsoft/apm@0bed940a8fc4319254c7b32b29ef09de7eed03cc`)

Reviewed `content/chapters/security-by-default.html` · `git hash-object` `94dd45f2fe389c3c4858b7da8190288ed8459cc2`.

Meridian accepts the review text and declines the connection. The paired scan and drift controls show why character severity, recorded integrity and permissions are distinct. [Verification](ch08-verification.md) records a depth-two omission, a separate policy refusal, no active native entry despite a misleading label, and a helper-only fingerprint change without granting trust.

The tagged `reference/cli/approve.md` and `src/apm_cli/security/trust.py` support deny and pin precedence, including a stale pin taking priority over one-run consent. This is stronger evidence than the conflicting install option summary. Shared MCP settings, removed placeholders and Windsurf cleanup are scoped to configuration, not runtime safety. Keep this decision intact downstream; the incompatible instruction is in [Chapter 10](ch10-review.md).

No blocking findings in this chapter.
