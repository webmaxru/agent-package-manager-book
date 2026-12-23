# Chapter 11: can the fleet reproduce the decision?

Verdict: PASS

Book 1.3, 2026-12-23. APM 0.31.0 → **1.0.0**. This verdict covers
the CLI controls below, including expected refusals, and static checks of the
integration examples. It does not certify a hosted workflow, a live policy
authority, private infrastructure or a production rollout.

## Rehearsal environment

The [frozen Windows x86-64 build](impact.md) matched source tag `v1.0.0`,
commit `0bed940a8fc4319254c7b32b29ef09de7eed03cc`. Archive SHA-256
`8b25105ca4b6b910e86b3d2a55e111617efebba69c057d84c709ce9213fc3eab`,
executable SHA-256 `7196cf2442a87a01f0000f1c39dafdd63788c921dce2ff9cbb604059a2365c33`.
`apm` abbreviates the resolved absolute `apm-runtime\bin\apm-windows-x86_64\apm.exe`
outside the book. `apm --version` (0) reported
`Agent Package Manager (APM) CLI version 1.0.0`. Help checked on this binary.

Used disposable `git init -q` projects outside the checkout with fresh per-case
`HOME`, `USERPROFILE`, `APPDATA`, `LOCALAPPDATA`, `APM_HOME`, `APM_CACHE_DIR`,
`GIT_CONFIG_GLOBAL`, system Git config disabled, no inherited credentials,
`GIT_TERMINAL_PROMPT=0`, `PYTHONIOENCODING=utf-8`, `PYTHONUTF8=1`, `NO_COLOR=1`.
For restricted runs Git allowed file transport only and HTTP proxies pointed at
an unavailable loopback port. Anonymous public HTTPS was enabled separately
for acquisition and integration source checks. This is not an air-gap test.
Raw logs stayed outside the book. Overloaded probe batches timed out; reran
affected steps with lower concurrency. Only completed processes supply exit
codes. No hosted job, agent, hook, server or package executable was launched.

## `ch11-local-audit`, `ch11-target-scope`, `ch11-fleet-gate`, `ch11-audit-coverage`

Starting inputs: **including** the previous edition's generated locks under
`backend/examples/updates/1.2/`. The public package was pinned to
`microsoft/apm-sample-package` at `fb2851683be0e0e7711421d518bd8dba23b0b1f6`,
virtual path `.apm/skills/style-checker`.

| Command | `core/local-instruction` | `producer/pinned-bundle` (public GitHub) |
|---|---|---|
| `apm install --frozen` | 1, different Cursor render | 1, unrecorded `LICENSE` |
| `apm install --no-frozen` | 0, wrote format 4 | 0, wrote format 4 |
| `apm install --frozen` | 0, verified | 0, verified |
| `apm audit --ci` | 0, no drift | 0, no drift |

* For the local case the last three commands used `CI=true`. The first refusal
  left the format-1 lock's SHA-256 unchanged:
  `0ae47bad542167d3ec125f13e7db970aafe523c2d14592be85fe209a4b9a1baa`.
  `.cursor/rules/meridian-checkout.mdc` changed from `a468f358…` to `97e26d16…`.
  Claude and Copilot deployment hashes matched the old lock. The new lock
  recorded `apm_version: 1.0.0` and all three `manifest_targets`. Recomputed
  all three file digests. Standalone `apm audit` (0).
* For the public control the initial refusal also printed a `.gitignore` write
  warning (`Bad file descriptor`); the blocking diagnostic was the missing
  license record. The rewrite added `.gitignore`, `carried_licenses` and
  `.agents/skills/style-checker/LICENSE`. Same commit and `SKILL.md` SHA-256
  (`11427002…`), new package `content_hash` (`86791271…` → `7a697dc6…`).
  The CLI reported format-4 hash framing; the package also acquired a license,
  so the changed package hash alone does not isolate the cause. Both deployed
  file digests matched. Neither initial refusal was an inability to parse v1.
* A separate local copy using the old lock and ordinary `apm install` (0),
  `apm install --frozen` (0), `apm audit --ci` (0) supplied the edit control.
  Appended an ASCII line to the deployed GitHub instruction. `apm install --frozen`
  (1) refused the changed bytes; `apm audit --ci -o edit.sarif` (1) named
  `content-integrity` and drift. Put back the reviewed instruction, then
  `apm install --frozen` (0) and `apm audit --ci` (0). This is a local recovery
  rehearsal, not a production rollback or a crash-recovery test.
* Added a synthetic unknown top-level `future_example: true` to a disposable
  **copy** of a generated v4 lock. `apm audit --ci -f json` (1) named
  `lockfile-fields-certifiable` and the field; `apm audit` (0). An empty Git
  repository with no `apm.yml` returned `manifest-missing` from
  `apm audit --ci` (1). Version compatibility of older binaries and MCP
  coverage are from the tagged [compatibility](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/compatibility.md)
  and [baseline](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/baseline-checks.md)
  references; only 1.0.0 was executed.

## `ch11-cold-audit-evidence`, `ch11-proxy-current`, `ch11-offline-boundary`

Copied only `apm.yml`, the newly generated format-4 lock and deployed `.agents/`
tree from the [Chapter 10 public fixture](ch10-verification.md) into separate
empty-home repos. No modules were copied. Without a remote the audits warned
that org enforcement was skipped; these are acquisition and integrity controls.

| State | Actual command and exit | Finding |
|---|---|---|
| Cold, public HTTPS enabled | `apm audit --ci` (0) | No drift; pre/post checkout inventory and hashes identical. |
| Same case, online then restricted | `apm install --frozen` (0) online, `apm audit --ci` (0) and `apm install --frozen` (0) restricted | With modules and cache retained, audit reported cache-only replay. |
| Separate cold case, restricted | `apm audit --ci` (1) | Could not verify reachability; `fatal: transport 'https' not allowed`. Pre/post inventory and hashes identical. |
| Third cold case, restricted | `apm install --frozen` (1) | Same Git reachability diagnostic. The harness deliberately denied transport; not a product regression or a general offline verdict. |

* On a materialized direct-Git project with `PROXY_REGISTRY_ONLY=1` and
  `PROXY_REGISTRY_URL=https://artifactory.meridian.example/artifactory/github-remote`,
  `apm install --frozen` (1) refused the direct VCS lock and named the pinned
  source. No mirror success is implied.
* The Chapter 10 ZIP controls installed and audited eight paths with either
  target-selection method. In a separate consumer,
  `apm init --yes --target copilot,claude,cursor` (0),
  `apm install $Bundle --target copilot,claude,cursor --policy $Block` (1).
  `$Bundle` and `$Block` were absolute paths to the Meridian ZIP and the
  operations fixture's `apm-policy.block.yml`. Missing required package;
  only `apm.yml` remained outside `.git`.
* **SKIPPED-needs-network**: no authorized corporate proxy, CA, mirror token,
  private GitLab, Azure DevOps, GitHub organization or live registry. Mirror
  re-resolution, nested group routing, old host fallback and private discovery
  are documented procedures, not claimed successes. `apm auth --help` (0)
  inspected only; no private token validation or logins.

## `ch11-policy-authority`, `ch11-local-policy`, `ch11-consumer-policy`

Copied `backend/examples/updates/1.2/operations/policy` without its old lock.
`apm install` (0), `apm install --frozen` (0), standalone `apm audit` (0).
The warning and blocking policies both require the same absent
`example-org/required-review-package#v1.0.0`. No package fetch was needed.

* `apm policy status --policy-source ./apm-policy.child.yml --json --check`
  (0): `enforcement: block`, one required and one denied dependency.
  `apm audit --ci --policy ./apm-policy.child.yml -f json` (1): missing
  required package; the child did not clear the parent.
* `apm audit --ci --policy ./apm-policy.warn.yml -o warn.sarif` (0) wrote a
  `required-packages` warning. `apm audit --ci --policy ./apm-policy.block.yml --no-policy -f json`
  (2) rejected mutually exclusive flags.
* In a materialized copy, set `APM_POLICY_SOURCE` to the absolute path of
  `apm-policy.warn.yml`. `apm policy status --check --json` (0) identified
  the file as the selected project source, enforcement `warn`.
  `apm install --frozen` (0). Read both SARIF documents, not just the exits:

  | Command | Exit | `runs[0].results` |
  |---|---:|---|
  | `apm audit --ci -o pilot.sarif` | 0 | `required-packages`, level `warning`, missing example package |
  | `apm audit --ci --policy-add ./apm-policy.block.yml -o block.sarif` | 1 | same rule and package, level `error` |

* Same selected warning source: `apm audit --ci --policy-add ./missing.yml`
  (1) couldn't load the addition. `apm install --policy ./apm-policy.block.yml --frozen`
  (1) listed both sources and blocked. With the blocking file selected instead,
  `apm audit --ci --policy ./apm-policy.warn.yml -f json` (0) explicitly
  announced that the warning source **replaced** the selected source.
* In a copy with neither remote nor selected source, appended
  `policy.fetch_failure_default: block` as nested YAML.
  `apm policy status --check --json` (1), `apm install --frozen` (1),
  `apm audit --ci` (1). Status showed `no_git_remote`.

### `ch11-policy-byte-boundary`, `ch11-policy-cache`, `ch11-org-policy-current`

* With `APM_POLICY_SOURCE` selecting the warning file, `apm audit --ci -f json`
  returned 1 with the SHA-256 of the Windows checkout's raw CRLF bytes
  (`6ea3b962…`) and 1 after a comment was appended. A fresh copy using the
  SHA-256 of the LF-normalized UTF-8 text
  (`84b015e1bea92eda2349e7f23d93ade847e9f20093c4d20066f3b57151cbe3a1`)
  returned 0 and then 1 after a comment. This tests local source pinning,
  not HTTPS caching or behavior of every transport.
* Extracted the chapter's baseline into `baseline.yml` next to the migrated
  three-target local instruction. With `CI=true` and `APM_POLICY_SOURCE`
  set to its absolute path, `apm policy status --check` (0),
  `apm install --frozen` (0), `apm audit --ci -o apm-audit.sarif` (0),
  no SARIF results. Added `denytarget.yml` with `enforcement: block` and
  `compilation.target.allow: [copilot]` as nested YAML.
  `apm audit --ci --policy-add ./denytarget.yml -f json` (1) named
  `compilation-target`, `claude` and `cursor`, source `apm.yml`. Plural
  targets were evaluated. No machine policy or user configuration changed.
* **SKIPPED-needs-network**: publishing the organizational policy and testing
  discovery, renewal, TTL and access at a real organization require a policy
  authority and credentials. Machine-policy and cache guidance follows
  [the frozen guide](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/enterprise/apm-policy.mdx).

## `ch11-ci-current`, `ch11-ghaw-import`, `ch11-ghaw-compatibility`

* Anonymous `git ls-remote` for `refs/tags/v1.12.0` on `microsoft/apm-action`
  (0) resolved `64544310be26812256300543071bfbaa8bc93aad`;
  `refs/tags/v7.0.1` on `actions/checkout` (0) resolved
  `3d3c42e5aac5ba805825da76410c181273ba90b1`. Inspected the pinned
  [Action](https://github.com/microsoft/apm-action/blob/64544310be26812256300543071bfbaa8bc93aad/action.yml),
  `src/installer.ts`, `src/runner.ts`, `src/bundler.ts`: default APM 0.37.0,
  setup-only, informational bare audit, default legacy pack and `unpack` restore.
  The [frozen shared import](https://github.com/microsoft/apm/blob/v1.0.0/.github/workflows/shared/apm.md)
  separately defaults to 0.28.0, names the v1.12.0 Action tag twice and
  forwards `apm-version` to pack and restore. These were source inspections,
  not workflow executions.
* `producer/action-pinned` without its old lock: `apm install` (0, public)
  and `apm audit --ci` (0). Singular `target` in this historical fixture emitted
  deprecation guidance. In this project and a separate materialized copy of
  `producer/pinned-bundle` from Chapter 10, ran
  `apm pack -o legacy --format apm --target copilot --archive` (0 each).
  In separate empty Git destinations `apm unpack $Archive -o .` (0 each)
  warned of deprecation and untracked output. `$Archive` was each actual
  generated ZIP's absolute path. Compared extracted file hashes to source
  deployments: one matching `design-standards.instructions.md`, and separately
  matching `style-checker/SKILL.md` and `LICENSE`. The second CLI summary
  counted three entries including the directory; there were two regular files.
* **SKIPPED-needs-network**: no authorized Actions runner, protected policy URL,
  private dependencies, branch ruleset, Code Scanning upload, approved gh-aw
  compiler or agent environment. The workflow's CI commands were exercised as
  local controls, not as the exact hosted job. No rollout or rollback was
  attempted against external systems.
* `ch11-historical-workflows`, `ch11-workflow-historical`,
  `ch11-sarif-historical`, `ch11-historical-audits`, `ch11-clean-historical`,
  `ch11-direct-historical`, `ch11-transitive-historical`: dated descriptions of
  0.23.1 artifacts, not retested or counted toward this verdict.

Checked balanced HTML, all 23 original unique IDs, six ordered slots, internal
links and tagged APM source paths. Parsed the YAML examples, including the
workflow sketches, and compared the printed baseline with the policy passed
to APM. Syntax checks alone do not attest to service-side acceptance.

## Revised fleet controls

After editorial review, repeated the following with the verified APM 1.0.0
executable (`apm --version`, 0), fresh Git projects, `CI=true`, scripts
disabled and `APM_POLICY_SOURCE` set to the absolute local policy path.

* `ch11-org-policy-current` — PASS locally. Extracted the revised YAML from
  the figure to `baseline.yml`. All three allow patterns start with
  `github.com/`; the deny remains hostless. In both edition 1.3 projects,
  `core/local-instruction` and `core/pinned-skill`, `apm policy status --check`
  (0), `apm install --frozen` (0), `apm audit --ci -o apm-audit.sarif` (0)
  left the locks unchanged. Read both SARIF outputs: zero results.
  `apm audit --ci --policy-add ./denytarget.yml -f json` (1) on the rule
  named Claude and Cursor under `compilation-target`.
* `ch11-host-control` — PASS. Changed only `github.com/microsoft/**` to
  `gitlab.com/microsoft/**` in the skill project's local policy. The GitHub
  package remained unchanged. `apm audit --ci --no-fail-fast -f json` (1)
  reported that exact `github.com/microsoft/apm-sample-package` subpath
  outside the allow list. Restored the host, `apm audit --ci` (0).
  No GitLab fetch or private organization test.
* `ch11-graph-control` — PASS. Reused Chapter 8's depth-two **local**
  stand-ins with its blocking `rules.yml` allowing Copilot and Claude,
  not the fleet baseline's Git supplier rules. `apm install` (1) named
  `local-fetch`, missing from `mcp.allow` with `mcp.trust_transitive` false.
  On fresh inputs changed the pack from 0.3.0 to 0.3.1 and emptied its
  `dependencies.apm` list. Kept the rule, tools directory and policy intact.
  `apm install` (0) integrated two instructions; the Copilot copy read
  `Check payment retries.` No tools edge or `local-fetch` in the lock,
  no `.mcp.json` or `.cursor/mcp.json`. `apm install --frozen` (0),
  `apm audit --ci` (0). No approval, server launch or remote write.
