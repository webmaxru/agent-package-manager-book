# Chapter 6: lock ownership, replay and repair

Verdict: PASS

Book 1.3, 2026-12-23. APM 0.31.0 → 1.0.0. Windows x86-64; `apm --version`
(0) reported 1.0.0. `apm` denotes the resolved absolute path to the
[verified](impact.md#runtime) `apm-runtime\bin\apm-windows-x86_64\apm.exe`.
Used separate disposable `git init -q` projects outside the book with isolated
homes, app data, Git configuration, APM configuration and caches, UTF-8 I/O,
no inherited credentials, terminal prompts or color. Compared project file
SHA-256 values before and after each command. No global installation,
organization remote, live agent, server or private access. Policy enforcement
for an organization was skipped, as reported by audit.

* `ch6-repro-manifest`, `ch6-library-manifest`, `ch6-workspace-rule`,
  `ch6-library-rule`, `ch6-current-restore`, `ch6-current-lock` — PASS.
  `ch6-current-setup` introduces these inputs; `ch6-identity` and
  `ch6-frozen-boundary` are explanatory anchors for the ownership and
  replay checks below.
  Used the four `1.2/operations/repro` source files without the old lock.
  Decoded figures match those inputs after newline normalization.
  `apm install` (0), `apm install` (0), `apm install --frozen` (0),
  `apm audit --ci` (0, 17 checks). One local dependency, six managed
  rules; lock SHA-256 after each command
  `da1b1e91fc71d24e7a6269b02b829d5461c40058734b840fb5477d04468ac61a`.
  The two displayed Copilot deployment entries match the generated lock.
  A second run using LF files extracted from HTML confirmed the same
  entries. The Windows fixture inputs were CRLF: local package hash and
  whole-lock hash differ with LF inputs, even though the two rendered
  Copilot file hashes match. This isn't a universal golden lock digest.
* `ch6-current-find` — PASS. `apm find .github/instructions/library.instructions.md --source`
  (0) returned `_local/package` and `./package`;
  `apm find .github/instructions/workspace.instructions.md --source`
  (0) returned `. (workspace)`. `apm find .github/not-owned.md` (1,
  expected) reported no package tracked the path in the lock.
* `ch6-sbom-export` — PASS. `apm lock export --format cyclonedx --timestamp 2026-12-23T00:00:00+00:00 -o sbom.cdx.json`
  (0) wrote CycloneDX JSON. Parsed `metadata.timestamp` as the supplied
  string; unchanged lock.
* `ch6-lock-only` — PASS. On a separate fresh copy, `apm lock` (0)
  populated the local module and wrote the resolution without harness
  output. `apm install --frozen` (1, expected) listed six unrecorded
  deployments and rolled them back; no project file hash changed.
  `apm install --no-frozen` (0) produced the same complete lock as the
  ordinary install. `apm install --frozen` (0), `apm audit --ci` (0).
  Also saved and inspected the LF run's lock-only `deployments: []`.
* `ch6-repro-suite` — PASS on repeat. Appended a blank line and
  `Scratch change.` to `.github/instructions/library.instructions.md`.
  `apm install --frozen` (1, expected) showed the expected and observed
  hashes and preserved the edit and lock. Moved the edit outside the
  project. `apm install` (0) restored the missing copy. The first subsequent
  `apm install --frozen` exited **3221225477** with no diagnostic; no
  cause established. Back at the original manifest, `apm install --frozen`
  (0) and `apm audit --ci` (0) succeeded. Repeated independently in the
  LF project: `apm lock` (0), `apm install --no-frozen` (0), same edit,
  `apm install --frozen` (1, expected), move aside, `apm install` (0),
  `apm install --frozen` (0). The restored file and lock were byte-identical
  to that project's baseline. The silent exit did not reproduce.
* Source control case: in a separate project `apm install` (0), then
  appended `Preserve the payment attempt ID.` to the **source** library
  instruction. `apm install --frozen` (1) named the changed `./package`
  snapshot. `apm install --no-frozen` (0), `apm install --frozen` (0),
  `apm audit --ci` (0). Moved the lock outside the project; `apm install --frozen`
  (1) required it and did not generate a replacement.
* `ch6-missing-git-manifest`, `ch6-missing-git-frozen`, `ch6-reconcile` —
  PASS. With the displayed section and old local-only lock,
  `apm install --frozen` (1, reproduced twice) named the declared but
  missing `microsoft/apm-sample-package/.apm/skills/style-checker`;
  no lock rewrite. With public GitHub access `apm install --no-frozen` (0)
  added the skill at `fb2851683be0e0e7711421d518bd8dba23b0b1f6` under
  `.agents/skills/` and `.claude/skills/`. `apm install --frozen` (0),
  `apm audit --ci` (0, 17 checks); new lock SHA-256 stayed
  `e9c0a1eed35cd88212aec895c173fa1ae507bc3811fc7f333c49a414c506c730`.
  See [Chapter 5](ch05-verification.md) for the separate cold online run.
* Migration controls: copied `1.2/core/local-instruction` **with** its
  0.31.0 lock, without touching the original. `apm install --frozen` (1)
  read the lock but rejected the new Cursor render (`a468f358…` expected,
  `97e26d16…` observed) and rolled back. `apm install` (0) wrote format
  4, writer 1.0.0; `apm install --frozen` (0), `apm audit --ci` (0).
  In a separate disposable control, changed **only** the format-4 writer
  label to `1.1.0`: `apm install --frozen` (0) warned and continued;
  `apm audit --ci` (0). With the original writer but synthetic format
  `5`, `apm install` (1) listed supported versions 1–4, no rewrite.
  These are parser controls, not runs of an older or hypothetical binary.
* `ch6-find-historical` — original 2026-07-02 / 0.23.1 full-package
  transcript only. Not a 1.0 recipe; the floating transitive chain was
  not fetched. No runtime behavior or private policy was tested.
