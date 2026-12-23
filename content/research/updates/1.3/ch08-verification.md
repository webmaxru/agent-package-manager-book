# Chapter 8: scans, parked executables and the native files

Verdict: PASS

Book 1.3, 2026-12-23. APM 0.31.0 → 1.0.0. The verdict covers the executed local
controls, including intentional refusals. It does not certify a running tool,
a permission grant, a registry fetch or access to Meridian.

## Execution boundary

Windows x86-64, [frozen release](impact.md), source `v1.0.0` at
`0bed940a8fc4319254c7b32b29ef09de7eed03cc`. `apm` means the resolved absolute
`apm-runtime\bin\apm-windows-x86_64\apm.exe` outside the book, SHA-256
`7196cf2442a87a01f0000f1c39dafdd63788c921dce2ff9cbb604059a2365c33`.
`apm --version` (0): `Agent Package Manager (APM) CLI version 1.0.0`.
Checked CLI help and the pinned approval, audit, install and lifecycle references.

Used the [Chapter 7 isolation settings](ch07-verification.md#execution-boundary):
disposable Git repositories under `apm-ops-probes`, per-case home, app data,
APM state/cache, temp and Git global config, noninteractive UTF-8, `CI=true`,
`NO_COLOR=1`, `APM_NO_SCRIPTS=1`, no remote or credentials. Copied fixtures from
`backend/examples/updates/1.2/operations/` without their historical locks.
No approval or one-run trust was granted; no hook, harness or server ran.
CLI output and file snapshots are in `apm-ops-probes\logs` outside the book.

## Content and integrity

- **`ch08-scan-file-controls` — PASS (`scan2-*`).** Wrote benign UTF-8 text with
  one U+202E at 2:1 in `critical.md` and one U+200B at 1:8 in `warning.md`.
  `apm audit --file critical.md` (1, critical right-to-left override);
  `apm audit --file warning.md` (2, warning zero-width space);
  `apm audit --file critical.md --strip --dry-run` (0, one proposed removal,
  SHA-256 prefix unchanged at `5acc84d`); `apm audit --file critical.md --strip`
  (0, prefix `87fe13d`); `apm audit --file critical.md` (0, no issues).
- **`ch08-installed-warning` — PASS (`scan2-*`).** Added the warning line to
  `repro`'s `package/.apm/instructions/library.instructions.md` before install.
  `apm install` (0), `apm audit -f json` (2: three warnings across six scanned
  files), `apm audit --ci --no-fail-fast -f json` (0: 17 passed). The warning
  predated the recorded deployment; it was not post-install drift.
- **`ch08-deployed-drift`, `ch08-package-audit-scope` — PASS (`life-*`).**
  On the [refreshed Chapter 7 copy](ch07-verification.md), changed only the
  deployed Copilot library instruction. `apm audit -f json` (0): one difference,
  no hidden characters; `apm audit --ci --no-fail-fast -f json` (1):
  `content-integrity`, `drift`; `apm audit ./package -f json` (0): three scanned,
  no replay. `apm install --frozen` (1) reported the mismatched hashes and left
  the edit. Restoring saved bytes returned CI audit to 0.

## Admission and deployment

- **`ch08-trust-consumer`, `ch08-trust-package`, `ch08-trust-initial` — PASS
  (`trust-*`).** Both decoded YAML examples match the `trust` inputs.
  `apm install` (0) skipped hooks and parked `operations-trust-fixture`.
  `apm approve --pending` (0): `./package`, one hook and one MCP server,
  both `not approved`. `apm approve --list` (0): two blocked types.
  `apm policy explain ./package` (0): `blocked`, `default-deny` for both.
  `apm audit --ci --no-fail-fast -f json` (0): 17 passed. `apm install --frozen`
  (0) and `apm list -f json` (0): two locked instruction copies. Snapshots show
  `.github/instructions/notice.instructions.md` and `.claude/rules/notice.md`,
  no hook registration or `.mcp.json`. This is different from the
  [0.31.0 control on 2026-09-16](../1.2/ch08-verification.md).
  `ch08-trust-approved` and `ch08-canonical-grant` now explain this no-grant
  result and the [pinned grant format](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/cli/approve.md#pinned-approvals);
  the former approval sequence and boolean grant were not repeated or relabelled.
- **`ch08-trust-reproduction` — PASS (`pins-*`).** Fresh `hooks` copy with
  root `executables: {}`. `apm install` (0), `apm approve --pending` (0,
  `42300653`, not approved), `apm policy explain ./package` (0, default-deny).
  Appended only a blank line and `// Reviewed text-only change.` to
  `package/.apm/hooks/helper.mjs`. `apm update --dry-run --verbose` (0):
  `hooks: ~notice`; `apm install --frozen` (1): local snapshot mismatch.
  `apm update --yes` (0) reported new locked content but also ended `No dependency
  changes were applied.` The lock SHA-256 prefix changed `53e3e2d` → `5027291`,
  cached helper `5d93efc` → `8062ebf`; descriptor and entry script were unchanged.
  `apm approve --pending` (0): `cb0092a3`, still not approved.
  `apm audit --ci --no-fail-fast -f json` (0): 17 passed. This tests changing
  fingerprint inputs, not revocation of an existing grant.
- **`ch08-mcp-depth-controls`, `ch08-local-gate-limit` — PASS (`depth2-*`).**
  Reused the inert `trust` dependency as `tools`, removed its hook, changed the
  server name to `local-fetch`, and made `./package` a local instruction pack
  depending on `../tools`. No root `executables` block. `apm install` (0):
  both packages' instructions deployed, server parked. The lock shows `depth: 2`
  and omission reason `untrusted-transitive`; no native connection was written.
  `apm approve --pending` (0) nevertheless printed `deployed: no executables policy`.
  `apm approve --list` initially terminated with Windows status `3221226505`
  during concurrent probes; the sequential retry (0) showed `mcp[x:default-deny]`.
  `apm audit --ci --no-fail-fast -f json` (0). Do not infer deployment from a label.
- **Policy comparison — PASS (`active-*`, `permitted-*`).** Two fresh copies of
  that graph. `rules.yml` contained `name: Meridian baseline`, `enforcement: block`,
  and `compilation.target.allow: [copilot, claude]`. `apm install --policy ./rules.yml`
  (1) explicitly rejected `local-fetch` because `mcp.trust_transitive` was false.
  `apm audit --ci --policy ./rules.yml --no-fail-fast -f json` (1) reported the
  missing lock, **not** a second MCP verdict. In the other copy, adding
  `mcp.allow: [local-fetch]` gave the same commands exits 0, 0 (41 checks).
  The server was still parked for missing consent. In a separate already-locked
  case, changing policy gave a frozen omission-evidence diagnostic instead;
  the fresh copies isolate the actual install decision.
- **`ch08-mcp-paths`, `ch08-mcp-audit-limit` — PASS (`migrate-*`, `mcp-*`,
  `upgrade-*`).** `mcp` copy, `targets: [copilot, claude, cursor]`.
  `apm install --dry-run` (0) proposed one server, no native files or lock;
  `apm install` (0) wrote `.mcp.json` for Copilot and Claude and `.cursor/mcp.json`
  for Cursor. `apm audit --ci --no-fail-fast -f json` (0): 17 passed.
  In a second copy `apm install` (0), the same audit (0), `apm list -f json`
  (0), `apm install --frozen` (0). Changed only the shared file's dummy command
  to `edited-not-a-real-server`. The same audit (1) failed `native-mcp-drift`
  despite `No drift detected` in replay. `apm list -f json` (0): one locked,
  one modified. `apm install` (1, CI implicitly frozen) named both conflicts and
  preserved the edit. A separate root `env.FIXTURE_LABEL` of `<DEMO_NAME>` made
  `apm install` exit 1 with only the manifest left. With `${DEMO_NAME}` and
  dummy `DEMO_NAME=operations-example`, `apm install` (0) and the same CI audit
  (0) preserved `${DEMO_NAME}` in the shared file and `${env:DEMO_NAME}` in
  Cursor. Legacy ownership migration is from the
  [pinned reference](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/consumer/install-mcp-servers.md),
  not a claim that the fresh fixture contained an old client installation.

**SKIPPED-needs-network:** Meridian's private checkout and tools repositories
were unavailable; no private host or credentials were supplied. The two-edge
local graph, inert native configuration and all current command figures ran.
