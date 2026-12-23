# Chapter 7: inventory, refresh, drift and removal

Verdict: PASS

Book 1.3, 2026-12-23. APM 0.31.0 → 1.0.0. This verdict covers the
current local examples and their intentional negative controls, not the
historical registry and public-source transcripts.

## Execution boundary

`apm` denotes only the resolved absolute `apm-runtime\bin\apm-windows-x86_64\apm.exe`
outside the book. SHA-256 `7196cf2442a87a01f0000f1c39dafdd63788c921dce2ff9cbb604059a2365c33`
matched [impact.md](impact.md). `apm --version` (0): `Agent Package Manager (APM) CLI version 1.0.0`.
Checked help on that binary and references at `v1.0.0`, commit
`0bed940a8fc4319254c7b32b29ef09de7eed03cc`.

Windows x86-64, disposable `git init -q` repositories in `apm-ops-probes` outside
the book. Each case isolated `HOME`, `USERPROFILE`, `APPDATA`, `LOCALAPPDATA`,
`APM_HOME`, `APM_CACHE_DIR`, `GIT_CONFIG_GLOBAL`, `TEMP` and `TMP`. Child processes used
`GIT_TERMINAL_PROMPT=0`, `GIT_CONFIG_NOSYSTEM=1`, `PYTHONIOENCODING=utf-8`,
`PYTHONUTF8=1`, `NO_COLOR=1`, `APM_NO_SCRIPTS=1`, `APM_NO_DIRECT_FALLBACK=1`
and `CI=true`, no remote, credentials or harness. No global changes or remote writes.
Copied inputs from `backend/examples/updates/1.2/operations/` without historical locks.
The CLI generated all new locks in disposable copies only. Raw command results and
file snapshots remain outside the book in `apm-ops-probes\logs` (`life-*`,
`clean-*`, `pack-*`, `upgrade-*`). Initial timeouts are not counted as successes;
the update sequence also completed from a separate clean copy.

## Current examples

- **`ch7-inventory` — PASS.** `repro` plus the two-line `scripts:` mapping
  `review: echo review`. `apm install` (0), `apm list` (0): six project copies
  across Claude, Copilot and Cursor; CI did not inspect user or system scope.
  `apm list ./.github/instructions` (0): two locked copies, library from
  `./package@1.0.0`, workspace from `this project`. `apm run --list` (0):
  `review` → `echo review`; not executed. `apm audit --ci --no-fail-fast -f json`
  (0): 17 passed, `policy.enforced: false`. `apm outdated` (0):
  `No remote dependencies to check`. This does not test upstream reachability.
- **Retired target control — PASS, expected rejection.** In the separate local
  `mcp` fixture with targets `[copilot, claude, cursor]`, `apm install --target agents`
  (2) named both replacements, `copilot` for `.github/` and `agent-skills` for
  `.agents/skills/`. Only the input manifest remained outside `.git`.
- **`ch7-local-refresh`, `ch7-state-comparisons` — PASS.** Appended a blank line
  and `Check that retries reuse the original payment key.` to
  `package/.apm/instructions/library.instructions.md` without changing the version.
  `apm update --dry-run --verbose` (0): `1 updated`, `local copy differs from
  apm.lock.yaml; listing by name` and three destinations. Lock unchanged.
  `apm update --yes` (0): `New locked content for 1 dependency`. Lock SHA-256
  prefix `da1b1e91f` → `2f4bf88ee`; the three library copies changed, the three
  workspace copies and root manifest did not. `apm audit --ci --no-fail-fast -f json`
  (0) passed all 17 checks **before** `apm install --frozen` (0) verified the files.
- **`ch7-audit-modes`, `ch7-audit-exits` — PASS, including expected failures.**
  Appended `Personal note.` only to `.github/instructions/library.instructions.md`.
  `apm list -f json` (0): five locked, one modified. `apm audit -f json` (0):
  six scanned, no character findings, `1 file(s) differ`. `apm audit --ci --no-fail-fast -f json`
  (1): `content-integrity` and `drift` failed. `apm audit ./package -f json` (0):
  three files, no whole-project replay. `apm export-patch` (0): local sources,
  nothing to export. `apm install --frozen` (1): expected `4eaa0d2…`, observed
  `231109d…`, nothing deployed. Restored the original bytes; `apm audit --ci --no-fail-fast -f json`
  (0): 17 passed. `apm audit --check` (2): `No such option: --check`.
  The warning-only comparison is [the Chapter 8 control](ch08-verification.md);
  invalid-owner behavior is explicitly from the [audit contract](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/cli/audit.md#deployment-owner-integrity),
  not a hand-modified lock experiment.
- **`ch7-prune` — PASS.** Replaced the direct `dependencies.apm` list with `[]`.
  `apm prune --dry-run` (0): one orphan, three ownership repairs, original lock
  preserved. `apm prune` (0) removed `_local/package` and three stale deployments;
  authored `package/` survived. `apm list` (0): three workspace copies. `apm install`
  (0, implicitly frozen in CI) and `apm audit --ci --no-fail-fast -f json` (0):
  all 17 checks passed.
- **`ch7-pack-check` — PASS.** Separate `pack-check` copy. `apm install` (0),
  `apm audit --ci --no-fail-fast -f json` (0, 17 passed), `apm pack --offline --json`
  (0), `apm pack --check-clean --offline --json` (0, `ok: true`). Changed only
  `local-review` to `local-changed` in `.claude-plugin/marketplace.json`. Repeated
  `apm pack --check-clean --offline --json` (4, expected `marketplace_drift`).
  The edited catalog remained. The existing plugin metadata and missing license
  notices were not cleanliness failures.

## Retained history

`ch7-registry-manifest`, `ch7-registry-triad`, `ch7-registry-plan` and
`ch7-registry-repair` retain the [0.31.0 loopback experiment](../1.2/ch07-verification.md)
from 2026-09-16. `ch7-history-lock-diff` retains the 0.23.1 public-source excerpt
from 2026-07-02 with its simulated starting state disclosed. The decoded code blocks
match their prior contents. Neither experiment is represented as a 1.0.0 run.
