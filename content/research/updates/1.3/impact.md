# Edition 1.3: a single migration, not 22 incremental upgrades

Baseline: [book 1.2](https://github.com/webmaxru/agent-package-manager-book/releases/tag/v1.2),
APM [0.31.0](https://github.com/microsoft/apm/tree/v0.31.0) (`8fd10ac5eafee7ca77d41cc34ba139d812fdacd5`).
Target: [1.0.0](https://github.com/microsoft/apm/releases/tag/v1.0.0), published 2026-12-18,
peeled commit `0bed940a8fc4319254c7b32b29ef09de7eed03cc`. Checked 2026-12-23 via
`python scripts/check_upstream.py --target 1.0.0`, public release history and PyPI.
The repository's full issue list returned no refresh records. The scanner's 22 non-draft
stable releases match the
[tagged changelog](https://github.com/microsoft/apm/blob/v1.0.0/CHANGELOG.md);
[source comparison](https://github.com/microsoft/apm/compare/v0.31.0...v1.0.0).
Use the changelog alongside release bodies: some are generated PR lists, notably 0.39.2.
Where guidance evolved twice, teach the final behavior and preserve the upgrade hazard.

| Release | Change to account for | Chapters |
| --- | --- | --- |
| 0.32.0 | Safe dependency aliases; prune must distinguish orphaned and retained skills. | 4, 7 |
| 0.33.0 | Host authentication diagnostics; surface the original resolution failure. | 5, 11 |
| 0.34.0 | Frozen no longer repairs an incomplete lock. Regenerate deliberately; corporate CA support is a separate transport concern. | 5, 6, 11 |
| 0.35.0 | Root source replacement affects review of a pin; MCP schema and hook serialization evolved. | 4, 6, 8 |
| 0.35.1 | Licensing and maintenance clarifications; fixes, not a new manifest contract. | 12 |
| 0.36.0 | Python 3.11+ for Python distribution; deployed hash checks, export-patch, hook routing and dotted policy hosts. | 2, 3, 5–9 |
| 0.36.1 | Rebuild stale diamond selections before frozen CI; remote MCP transports vary by target. | 3, 5, 6 |
| 0.37.0 | Format 4, shared Copilot/Claude `.mcp.json`, manifest approval of transitive servers, host-specific requirements and new scaffolding commands. | 3–6, 8–11 |
| 0.38.0 | Hook helper pins, Claude compilation/imports, whole native plugins and bundle policy checks. | 3, 5, 8–10 |
| 0.38.1 | Package content types enforced at install; hook ownership and native plugin byte preservation. | 6, 8–10 |
| 0.39.0 | Reachable refs, first online replay, executable and policy gates, protected edits and interrupted installs. | 2, 4–9, 11 |
| 0.39.1 | Marketplace tag vs same-commit identity; distinguish a real ref switch. | 7, 10 |
| 0.39.2 | Older v4 clients could still reject newer writers. Upgrade readers before rewriting shared locks. | 6, 11 |
| 0.39.3 | Commit resolution fallback; shared hook ownership and unmanaged config accounting. | 6–9, 11 |
| 0.39.4 | Re-render sibling skill links; harness-specific environment references; pack after prune. | 3–5, 7, 10 |
| 0.40.0 | Offline inventory replaces the script listing; Pi and noninteractive MCP configuration. | 3, 5, 7 |
| 0.40.1 | Target-specific hook translation and instruction glob fixes: avoid promising uniform projection. | 3, 8 |
| 0.40.2 | Skill discovery and folder URLs; explicit paths still make the example reproducible. | 2, 4, 5 |
| 0.40.3 | Preserve edited MCP/hook entries, retire dropped hooks; review helper files and proxy configuration. | 7, 8, 11 |
| 0.41.0 | Public surface compatibility rules, warn vs clean, marketplace pin retention. | 2, 9–12 |
| 0.42.0 | Policy source selection, attribution and SARIF warnings; Gemini agents and pilot profiles. | 3, 9, 11, 12 |
| 1.0.0 | Explicit team vs personal scope, four removals/refusals, recovery, policy layers and the published specification. | 1–12 |

## Disposition by reader task

1. Start with the new [three promises](https://github.com/microsoft/apm/blob/v1.0.0/README.md#the-three-promises). Separate checking a recorded copy from trusting it.
2. Distinguish a Git pin, a version range, a resolved copy and a compatibility contract.
3. Reconcile the [matrix](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/targets-matrix.md), native plugins, shared MCP path and Windsurf hook retirement.
4. Author explicit team targets; distinguish omission from `[]`. Replace the `agents` alias and angle-bracket variables, explain dependency holdback and versioned schemas.
5. Start without implicit team selection, inspect the result, then separate personal additions, discovery, compilation and recovery from team writes.
6. Migrate the [lock format](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/compatibility.md), verify ownership and deliberately exercise a failed frozen restore.
7. Distinguish inventory from scripts and preview changes before repairing drift or removing a source.
8. Separate content checks, executable grants and policy. Treat changes in approvals as a review decision, not an instruction to approve blindly.
9. Layer [policy](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/enterprise/apm-policy.mdx) without weakening it. Reject contradictory flags; distinguish warnings from exit status.
10. Rehearse the producer-to-consumer handoff without publishing. Prefer supported plugin and bundle commands.
11. Upgrade CI and bots first; distinguish a cold runner, an offline cache, a policy failure and an unavailable private host.
12. Separate [published OpenAPM](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/specs/openapm-v1.0.0.md), [CLI compatibility](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/compatibility-guarantees.md) and the [older conformance statement](https://github.com/microsoft/apm/blob/v1.0.0/CONFORMANCE.md).

The learning sequence and prerequisites are unchanged. Internal performance claims, the
upstream project's own automation, speculative roadmap dates, every vendor's runtime and
experimental profile administration are not adoption prerequisites. No production install,
remote publication, user-global modification or live enterprise rollout is authorized by this review.
Earlier edition reports and snapshots are historical, not proof of 1.0 behavior.

## Runtime

Official Windows x86-64 archive SHA-256 `8b25105ca4b6b910e86b3d2a55e111617efebba69c057d84c709ce9213fc3eab`
matched its release sidecar. Extracted `apm.exe` SHA-256
`7196cf2442a87a01f0000f1c39dafdd63788c921dce2ff9cbb604059a2365c33`.
`apm --version` printed `Agent Package Manager (APM) CLI version 1.0.0`.
Use disposable Git checkouts and isolated homes. See each chapter report for the exact scope.
