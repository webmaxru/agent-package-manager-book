# Chapter 1: what an empty manifest proves

Verdict: PASS

APM 0.31.0 → 1.0.0, book 1.3, 2026-12-23. Windows x86-64, standalone executable
identified in [impact.md](impact.md). `apm --version` exited 0 and reported 1.0.0.

* `ch1-conceptual-manifest`: extracted the figure's decoded YAML into `apm.yml` in a
  fresh `git init -q` repository. `apm targets` (0) showed claude, copilot and cursor
  active from `apm.yml`. `apm install` (0) printed `No changes -- install state already
  up to date`; `apm audit` (0) reported `No recognized deployed primitives found`.
  `apm install --frozen` (0) and `apm audit --ci` (0) left only `apm.yml` outside `.git`.
  This proves the empty case only. The unmanaged inventory remains an illustration.
* `ch1-three-projections`: copied `backend/examples/updates/1.2/core/local-instruction`
  without its historical lock to an isolated Git repo. An initial install returned 1
  after writing files; the truncated diagnostic did not establish why. Retested from
  fresh copies with UTF-8 stdio, both unstaged and with the source committed.
  `apm install` (0) reported `3 rule(s) integrated -> .claude/rules/,
  .github/instructions/, .cursor/rules/` in both. `apm install --frozen` (0):
  `Deployed files verified against apm.lock.yaml.` `apm audit --ci` (0):
  `All 17 check(s) passed`. No harness was launched.

## upgrading-from-0-x — PASS

Used clean Git projects, an isolated home and no credentials. Both `apm install --target agents`
and `apm config set target agents` returned 2 and explicitly named the removed alias,
`copilot` and `agent-skills`. On the same empty project with `targets: [copilot]`,
`apm install --target copilot` and `apm install --target agent-skills` each returned 0.
This tests valid names, not the placement of absent files. `apm audit --policy ./apm-policy.yml
--no-policy` returned 2: `--policy and --no-policy are mutually exclusive`.

## upgrade-rehearsal — PASS

* **Local rule.** Copied all three Git/LF files from the linked `v1.2` project above,
  this time including the format-1 lock. `apm install --frozen` (1) identified
  `.cursor/rules/meridian-checkout.mdc`, expected `a468f358…`, observed `97e26d16…`,
  reported rollback and preserved lock SHA-256
  `0ae47bad542167d3ec125f13e7db970aafe523c2d14592be85fe209a4b9a1baa`.
  Non-CI `apm install` (0) wrote format 4, writer 1.0.0. Compared deployment rows:
  only Cursor changed hash; its new file on disk matched. `apm install --frozen` (0)
  preserved lock SHA-256 `5b57523faa688b9646f815ee1f90f5c7f3e7ea0e21fd56abb2e04dae30b00fec`.
  First `apm audit --ci` timed out at 240 s; isolated retry (0) reported no drift.
  Repeated `apm install --frozen` and `apm audit --ci` (both 0) with just the manifest,
  updated lock and `.apm` in a new Git project. Independently matched all three deployed
  SHA-256 values to the lock and compared lock bytes.
* **MCP.** Used `backend/examples/updates/1.2/operations/mcp/apm.yml` with targets
  `copilot, claude` only and `env: {EXAMPLE: "<EXAMPLE>"}` on the inert server.
  Initial fresh 1.0.0 install ended abnormally (Windows 3221225477, no diagnostic);
  two clean reruns returned 1, reporting `Write '${EXAMPLE}' instead.` No generated
  file appeared before correction. The corrected install (0) wrote one shared `.mcp.json`.
  An audit without a lock failed the missing-lock check, not the placeholder check.
  Separately ran `apm install` (0) with 0.40.3 on the legacy manifest. It rendered
  `${EXAMPLE}` already. Switched to 1.0.0 without changing files: `apm audit --ci` (0)
  reported all 17 checks passed, `apm install` (1) named the exact variable and fix.
  Compared both lock and config bytes: unchanged. Replacing the manifest spelling
  with `${EXAMPLE}` made install and CI audit both exit 0. No server was started.
  The projects have no remote: CI audits warn that organization enforcement is skipped.
* **Windsurf.** Set `targets: [windsurf]`, `includes: auto`, a single local
  `.apm/hooks/check.json` with `PostToolUse` command `echo managed`. `apm install` on
  0.40.3 (0) wrote one entry to `.windsurf/hooks.json` plus `apm-hooks.json`.
  Appended a separate `echo mine` entry to the same event in the output. `apm install`
  on 1.0.0 (0) warned that Windsurf never reads this file. Parsed the result: only
  the personal entry remained, the sidecar was absent, and the lock digest did not
  change. Checked configuration only, not runtime execution.

For the two older producer runs, the official [0.40.3 Windows x86-64 archive](https://github.com/microsoft/apm/releases/tag/v0.40.3)
matched both its sidecar and the release digest
`9609449b00fbc929a7ed0f4b618fe1c412aeda8f2f1b8ed9acdffce030a47a80`.
Checked `apm --version` (0) before each transition: 0.40.3 then 1.0.0.

## ch1-shipped-restore — PASS

Compared the shipped `backend/examples/updates/1.3/core/local-instruction` sources
to their exact `v1.2` Git blobs (LF). Copied the complete directory including the
new generated lock into an empty Git project. Ran the 1.3 README sequence there:
`apm --version` (0, 1.0.0), `apm install --frozen` (0, files verified),
`apm audit --ci` (0, no drift). Recomputed the SHA-256 of each of the three files
against the corresponding deployment row. The lock retained the digest above.
