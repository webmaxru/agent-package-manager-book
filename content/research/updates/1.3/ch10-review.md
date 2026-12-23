# Chapter 10 — Becoming a Producer

Verdict: ACCEPT

Edition 1.3 · APM 1.0.0 (`microsoft/apm@0bed940a8fc4319254c7b32b29ef09de7eed03cc`)

Re-reviewed `content/chapters/becoming-a-producer.html` · `git hash-object` `b10bb6381ef9d490fe283100ab9704f3a46e2a21`.

The tagged `reference/cli/pack.md` and [verification](ch10-verification.md) support the omitted versus empty dependency mapping, native Agent Plugin versus loose bundle routes, separate marketplace checks, eight deployed files and the distinction between a receipt and a restorable declaration. No live publication or plugin execution is implied.

## Re-review disposition

**HIGH — resolved, “Bring the standards home”, lines 655–664.** The handoff now keeps `local-fetch` indirect, prohibits a new root declaration or grant, and checks both `.mcp.json` and `.cursor/mcp.json` for an unintended connection. It preserves the review script and checks that the new owner supplies the three extracted primitives exactly once. This carries [Chapter 8's refusal](ch08-verification.md) through extraction and makes [Chapter 11's removal of the tools dependency](ch11-review.md) a separate, deliberate change. The historical excerpt still has `mcp: []`; the updated verification does not claim a private deployment.

No unresolved findings.
