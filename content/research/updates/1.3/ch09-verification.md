# Chapter 9: which policy ran, and what did it stop?

Verdict: PASS

Book 1.3, 2026-12-23. APM 0.31.0 → 1.0.0. The verdict covers the current
local examples, including expected refusals, not a deployed policy.

## Execution boundary

Windows x86-64, [frozen release](impact.md), source `v1.0.0` at
`0bed940a8fc4319254c7b32b29ef09de7eed03cc`. `apm` means only the resolved
absolute `apm-runtime\bin\apm-windows-x86_64\apm.exe` outside the book,
SHA-256 `7196cf2442a87a01f0000f1c39dafdd63788c921dce2ff9cbb604059a2365c33`.
`apm --version` (0): `Agent Package Manager (APM) CLI version 1.0.0`.
Checked CLI help, the [policy reference](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/policy-schema.md)
and [source selection](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/enterprise/apm-policy.mdx).

Used the [Chapter 7 isolation settings](ch07-verification.md#execution-boundary):
fresh `git init -q` repositories with no remote, per-case home, app data,
APM state/cache, temp and Git configuration; noninteractive UTF-8, `CI=true`,
`NO_COLOR=1`, `APM_NO_SCRIPTS=1`. No machine policy was present. No credentials,
global changes, publication or remote mutation. Copied
`backend/examples/updates/1.2/operations/policy` without its old lock for each
case. The CLI generated new locks in disposable copies only. Compared the
decoded YAML figures to the actual inputs. Raw command and file snapshots
remain outside the book in `apm-ops-probes\logs` (`pilot-*`, `strict-*`,
`schema-*`, `source-*`, `first-*`). Timed-out calls were retried; only completed
commands supply the results here.

## The pilot

- **`ch9-pilot-manifest-031`, `ch9-pilot-baseline-031` — PASS.**
  `apm install` (0) projected the local notice to Claude, Copilot and Cursor;
  `apm install --frozen` (0) verified the deployments. `apm audit --ci --no-fail-fast -f json`
  (0): 17 passed, `policy.enforced: false`, no organization found.
  `apm policy status --check --json` (1) returned `no_git_remote`.
  `apm audit --check` (2) reported `No such option: --check`.
- **`ch9-pilot-warn-031`, `ch9-pilot-block-031`, `ch9-pilot-audits-031` — PASS.**
  The common missing dependency was `example-org/required-review-package#v1.0.0`.
  `apm policy status --policy-source ./apm-policy.warn.yml --json --check` (0,
  `found`, warn); `apm audit --ci --policy ./apm-policy.warn.yml --no-fail-fast -f json`
  (0, 41 passed, two warned). `apm policy status --policy-source ./apm-policy.block.yml --json --check`
  (0, `found`, block); `apm audit --ci --policy ./apm-policy.block.yml --no-fail-fast -f json`
  (1, 39 passed, two failed). `required-packages` and `required-packages-deployed`
  each named the same missing package and attributed it to `dependencies.require`.
  Warning mode reported `passed: true` and `warned: true` on both checks.
  `apm audit --ci --policy ./apm-policy.warn.yml -f sarif` (0) emitted one
  `required-packages` result at level `warning`. Nothing was uploaded.
  `apm install --policy ./apm-policy.warn.yml` (0, one warning) and
  `apm install --policy ./apm-policy.block.yml` (1, required package not declared)
  both selected frozen mode because CI and a lock were present.

## Schema, inheritance and team

- **`ch9-schema-031`, `ch9-schema-status-031`, `ch9-schema-controls-031` — PASS.**
  After `apm install` (0), `apm policy status --policy-source ./rules.yml --json --check`
  (0) reported `found`, `file:rules.yml`, warn, one dependency allow pattern,
  three allowed targets, `schema_pin` ending `policy-1.0.0-rc.2.schema.json`.
  `apm audit --ci --policy ./rules.yml --no-fail-fast -f json` (0): 41 passed.
  This graph has no external APM or registry MCP dependencies. Changing only the
  strict schema ID to `1.0.0` made the same status and audit return 1, 1;
  status reported `unsupported_schema`. With `1.0.0-rc.2` and the typo
  `mcp.require_pined_version`, status returned 1 under `schema_required: true`;
  false returned 0 with an ignored-key warning suggesting `require_pinned_version`.
  An unknown major (`2.0.0-rc.2`) still returned 1.
- **`ch9-local-parent-031`, `ch9-local-child-031`, `ch9-local-merge-031` — PASS.**
  `apm policy status --policy-source ./apm-policy.child.yml --json --check`
  (0): `found`, block, one deny and one requirement despite the child's empty lists,
  `extends_chain: []`. `apm audit --ci --policy ./apm-policy.child.yml --no-fail-fast -f json`
  (1): both missing-package checks failed, attribution basis `unknown`.
  The cap and TTL calculations in the table are from the
  [composition implementation](https://github.com/microsoft/apm/blob/v1.0.0/src/apm_cli/policy/inheritance.py),
  not fields observed in this status output.
- **`ch9-team-targets` — PASS.** Replaced `rules.yml` with `enforcement: block`
  and `compilation.target.allow: [copilot, claude]`. `apm audit --ci --policy ./rules.yml --no-fail-fast -f json`
  (1) and `apm install --policy ./rules.yml` (1) both named `compilation-target`
  and the disallowed `cursor` from the project's three declared targets.

## Authority and failure controls

- **`ch9-source-selection`, `ch9-bypass-controls-031` — PASS.** After a fresh
  `apm install` (0), set `APM_POLICY_SOURCE=./apm-policy.block.yml` in each
  relevant child process only. `apm policy status --check --json` (0): project,
  blocking file. `apm policy status -g --check --json` (1): user key, no source,
  `no_git_remote`. No user setting changed. `apm audit --ci --no-fail-fast -f json`
  (1) failed both required-package checks. `apm audit --ci --policy ./apm-policy.warn.yml --no-fail-fast -f json`
  (0) explicitly replaced the selected policy; two warnings.
  `apm audit --ci --policy-add ./apm-policy.warn.yml --no-fail-fast -f json`
  (1) retained both files in `policy.chain`, block won. `apm install --policy ./apm-policy.warn.yml`
  (1, implicitly frozen) named both sources and blocked the missing requirement.
  `apm update --dry-run --policy ./apm-policy.warn.yml` (0) printed both sources,
  `Would be blocked by policy` and no dependencies to update. It is not a gate.
  `apm policy status --policy-source ./apm-policy.warn.yml --check --json` (0)
  inspected the warning file for that command. `apm audit --ci --no-policy`
  (2) rejected the conflict with the selected environment source.
- **Conflicting flags — PASS, expected usage errors.** Without that variable,
  `apm audit --ci --policy ./apm-policy.block.yml --no-policy` (2) and
  `apm install --policy ./apm-policy.block.yml --no-policy` (2) both reported
  `--policy and --no-policy are mutually exclusive`. Neither evaluated compliance.
- **`ch9-consumer-failclosed-031`, `ch9-fetch-controls-031` — PASS.**
  In a fresh copy after `apm install` (0), appended the shown
  `policy.fetch_failure_default: block` mapping to the consumer. Unlike the pilot
  baseline, `apm audit --ci --no-fail-fast -f json` (1) failed with `Could not
  determine org from git remote`. In the ordinary pilot without that key,
  `apm audit --ci --policy ./missing.yml -f json` (1) failed on the missing
  explicit file. With `APM_POLICY_SOURCE=./missing.yml`, `apm audit --ci --no-fail-fast -f json`
  (1) also failed closed.

`ch9-direct-pin-negative-031` is the [2026-09-16 historical APM 0.31.0 registry
control](../1.2/ch09-verification.md), not a standalone 1.0.0 manifest. Its decoded
excerpt is unchanged. The four earlier `backend/examples/ch09/` policies keep
their 2026-07-02 APM 0.23.1 stamps. Neither set was relabelled.

**SKIPPED-needs-network:** live discovery in Meridian's private organization;
no private repository or read credentials were supplied. Machine file ownership,
host matching and private discovery precedence are documented contracts, not
live administrative tests. Local selection, the user-scope status control and
all current command figures ran.
