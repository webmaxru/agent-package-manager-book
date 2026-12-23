# Chapter 10: what the second service received

Verdict: PASS

Book 1.3, 2026-12-23. APM 0.31.0 → **1.0.0**, Windows x86-64. This
verdict covers the executed CLI examples and the expected refusals below, not
live publication, remote Meridian access, harness execution or editorial review.

## Environment and scope

- Checked the [frozen release and checksums](impact.md) against source tag
  `v1.0.0` (`0bed940a8fc4319254c7b32b29ef09de7eed03cc`). Archive SHA-256
  `8b25105ca4b6b910e86b3d2a55e111617efebba69c057d84c709ce9213fc3eab`;
  executable SHA-256 `7196cf2442a87a01f0000f1c39dafdd63788c921dce2ff9cbb604059a2365c33`.
  `apm` below means the resolved absolute `apm-runtime\bin\apm-windows-x86_64\apm.exe`
  outside the book, not a PATH lookup. `apm --version` (0) reported
  `Agent Package Manager (APM) CLI version 1.0.0`. Checked command help on this build.
- Each case used a disposable `git init -q` project outside the checkout.
  Homes and config were isolated (`HOME`, `USERPROFILE`, `APPDATA`,
  `LOCALAPPDATA`, `APM_HOME`, `APM_CACHE_DIR`, `GIT_CONFIG_GLOBAL`); no inherited
  credentials or system Git config, `GIT_TERMINAL_PROMPT=0`, `PYTHONIOENCODING=utf-8`,
  `PYTHONUTF8=1`, `NO_COLOR=1`. Local runs restricted Git to file transport and
  pointed HTTP proxies at an unavailable loopback port. Only the pinned public
  dependency needed anonymous HTTPS for this chapter. No agent, hook, server,
  package binary or generated workflow was run.
- Inputs below are copies of `backend/examples/updates/1.2/producer/` subdirectories
  **without** their 0.31.0 locks unless otherwise noted. The new projects generated
  their own locks. No historical sample was overwritten. Unconfigured Git remotes
  produced the expected organization-discovery warning; an integrity pass here is
  not an organization-policy pass. Per-command raw stdout, stderr, inputs and exits
  stayed outside the book. Parenthesized numbers are process exit codes.

## Source, output selection and native plugins

* `ch10-ex01-source-tree`, `ch10-ex02-manifest-history`,
  `ch10-ex03-plugin-json-history`, `ch10-ex04-manifest-only-pack`
  (`ch10-current-setup`, `ch10-pack-routing`): copied the original
  `backend/examples/ch10/meridian-standards` sources. Kept the 0.23.1 snapshots
  dated. Compared decoded YAML and JSON to the actual inputs and new output.
  `apm install` (0), `apm pack --dry-run --verbose` (0),
  `apm pack --archive -o dist --verbose` (0), `apm audit --ci` (0).
  `.github/plugin/plugin.json` and `.claude-plugin/plugin.json` were generated;
  no ZIP. The declaration omits `dependencies`.
* `ch10-source-authority`, `ch10-ex05-dev-only`: `dev-only`:
  `apm install` (0), `apm audit --ci` (0), `apm pack` (0). The produced
  `build/dev-boundary-1.0.0` contained `skills/ship/SKILL.md`, `plugin.json`
  and the embedded lock, not the local dev tool's skill.
* `ch10-formats`, `ch10-ex06-plugin-init`, `ch10-ex09-marketplace-init`:
  independent `apm plugin init --yes --target copilot --name review-kit` (0)
  and `apm plugin init --yes --target copilot --format agent-plugin --name review-kit`
  (0) wrote `apm.yml` and `plugin.json` at 0.1.0 with a commented license;
  only the second added `mcp.json`. `apm init --plugin` (2) and
  `apm init --marketplace` (2) named their 0.37 removals and replacements.
  `apm marketplace init --name meridian-marketplace --owner meridian-finance`
  (0) created `apm.yml` with a catalog declaration. Scaffolding only; did not
  resolve placeholder packages or publish the generated catalog.
* `ch10-ex07-agent-plugin-pack`: `portable-plugin`: `apm install` (0),
  `apm audit --ci` (0), `apm pack --format agent-plugin --verbose` (0).
  `build/portable-review-1.0.0` contained the Agent Plugins root manifest,
  `mcp.json`, lock and `skills/review/SKILL.md`. In the three-primitive Meridian
  project below, `apm pack --format agent-plugin -o rejected` (1) explicitly
  refused the loss of commands and instructions.
* `ch10-ex08-native-registration`: copied that generated portable directory
  into a new consumer's `pkg/` with the printed path manifest.
  `apm install --target copilot` (0), `apm audit --ci` (0),
  `apm install --frozen` (0). Confirmed `.agents/plugins/portable-review`,
  `extraKnownMarketplaces` and `enabledPlugins` in `.github/copilot/settings.json`,
  `native_plugin.root`, fingerprint and `native_declared: [copilot]` in the lock,
  and no loose deployments. The earlier replay failure did not recur here.
  This was a skill-only payload with empty server configuration, not executable
  approval or client loading.

## Catalog and registry checks

* `ch10-catalog-gates`, `ch10-ex10-marketplace-gates`: `marketplace`:
  `apm pack --offline --strict-metadata` (0), `apm pack --offline --check-clean`
  (0), `apm pack --offline --strict-lock --json` (0). The local package was
  `not_verified` for Git commit purposes. In a separate copy changed the catalog
  name from `book-marketplace` to `book-edited`; the same clean check returned
  4 and reported one difference. Before/after file inventories and hashes
  matched: the check did not repair the catalog.
* `ch10-ex11-metadata-gates`: `metadata-offline`, no project lock, remote
  listing, no fetch. All commands used `apm pack --offline` with these suffixes:

  | Suffix | Exit | Actual result |
  |---|---:|---|
  | `--dry-run --json` | 0 | `certifiable: false`, `status: offline` |
  | `--strict-metadata --json` | 5 | `metadata_incomplete` |
  | `--check-clean --json` | 4 | `marketplace_metadata_uncertifiable` |
  | `--strict-metadata --check-clean --json` | 5 | `metadata_incomplete` |
  | `--strict-lock --json` | 6 | `lock_commit_unverified`, `no_lock_row` |

* `ch10-ex12-registry-preview`: `registry-preview`:
  `apm publish --package book-fixtures/review --dry-run` (1) with the feature
  off; `apm experimental enable registries` (0), `apm install` (0),
  `apm audit --ci` (0), `apm publish --package book-fixtures/review --dry-run`
  (0), `apm experimental disable registries` (0), only in that isolated home.
  Inspected `registry-boundary-1.0.0.zip` (628 bytes in this run): `apm.yml`
  and `.apm/skills/review/SKILL.md`, no versioned wrapper. CLI reported
  `dry-run -- nothing uploaded`. **SKIPPED-needs-network**: the placeholder
  registry was not a live authorized publication target.

## Handoff and negative controls

* `ch10-ex13-local-bundle`: `local-bundle`: `apm install` (0),
  `apm audit --ci` (0), `apm pack --dry-run --verbose` (0), `apm pack --verbose`
  (0), `apm pack --archive -o dist --verbose` (0). Compared the build directory
  and `dist/meridian-standards-1.0.0.zip`. The producer lock was format 4;
  the embedded lock was format 1, `pack.format: claude-plugin`. Recomputed
  SHA-256 from ZIP entries: 4/4 matched `pack.bundle_files` (command,
  instruction, skill, plugin manifest).
* `ch10-distribution-contract`, `ch10-ex14-zip-consumer`: in two new
  repositories, `apm init --yes --target copilot,claude,cursor` (0 each).
  With `$Bundle` the absolute ZIP path, `apm install $Bundle --target copilot,claude,cursor`
  (0) in one and `apm install $Bundle` (0) in the other. `apm audit --ci`
  (0 in each, the second completed on retry). Both manifest digests stayed
  unchanged. Each format-4 lock had no dependencies, eight distinct deployed
  paths with `local-bundle` among their owners and 8/8 matching hashes:
  two GitHub files, one shared skill, three Claude files, two Cursor files.
  An earlier overloaded batch timed out; no result was inferred from the timeout.
* In another repository, appended an ASCII line to `commands/checkout-review.md`
  in a copy of the packed **directory**. `apm install ./bad --target copilot,claude,cursor`
  (1) reported a bundle hash mismatch (`6adcf431e4eb…` vs `4a50ddab1963…`).
  `apm unpack $Bundle -o .` (1) rejected the untouched default-format ZIP and
  directed the caller to `install`. The [legacy controls](ch11-verification.md)
  used a different format.
* Local declaration control: copied `local-bundle` sources to `pkg/`;
  `apm init --yes --target copilot,claude,cursor` (0), `apm install ./pkg`
  (0), `apm install --frozen` (0), `apm audit --ci` (0), `apm pack` (1).
  `dependencies.apm` now contained `./pkg`; pack refused the runtime local path.
* `ch10-ex15-declared-git`: `pinned-bundle`, anonymous public GitHub:
  `apm install` (0), `apm install --frozen` (0), `apm audit --ci` (0),
  `apm pack --archive --json` (0). The Git row recorded
  `fb2851683be0e0e7711421d518bd8dba23b0b1f6`, `.apm/skills/style-checker`,
  `version: unknown`, `content_hash` and a carried license. JSON `bundle.path`
  identified `build/pinned-bundle-1.0.0.zip`; checked both `SKILL.md` and
  `LICENSE` in that ZIP. Appended a harmless line to the deployed skill in
  a separate copy: `apm pack -o reject` (1) and `apm install --frozen` (1)
  both rejected the hash mismatch.
* Additional standalone `apm audit` returned 0 for the original source, dev-only,
  portable producer, native consumer, registry preview, three-primitive producer,
  explicit ZIP consumer, local path consumer and pinned Git producer. The portable
  producer and native consumer reported no recognized deployed primitives; those
  two bare audits are **not** evidence of scanning the native plugin.
* `ch10-ex16-meridian-return-history`: decoded the historical YAML only.
  Rechecked after editorial revision: `dependencies.mcp` is empty, the
  package is `meridian-finance/meridian-standards#v1.0.0`. The accompanying
  advice leaves the indirect server out of the root and client settings.
  See [the local graph rehearsal](ch11-verification.md#revised-fleet-controls)
  for the check without access to Meridian.
  **SKIPPED-needs-network**: fictional private Meridian Git repository, release
  tagging, hosted marketplace and registry publication require infrastructure
  and permissions not supplied. No network write or release took place.

Checked the chapter fragment for balanced HTML, the original 22 unique IDs and six
ordered slots, parsed every YAML and JSON block, compared the six project manifests
with the probe inputs, and resolved chapter links and APM citations against the
checked-out chapters and frozen source. Runtime and marketplace trust guidance
outside these CLI cases is source-based, not a new live certification.
