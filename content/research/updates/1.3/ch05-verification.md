# Chapter 5: initializing, adopting and restoring a project

Verdict: PASS

Book 1.3, 2026-12-23. APM 0.31.0 → 1.0.0. Windows x86-64; `apm --version`
(0) reported 1.0.0. `apm` means the resolved absolute path to the
[verified](impact.md#runtime) `apm-runtime\bin\apm-windows-x86_64\apm.exe`.
Disposable `git init -q` projects outside the book, isolated homes, app data,
Git configuration, APM configuration and caches. No inherited credentials,
terminal prompts or color; UTF-8 I/O. Input files copied from previous fixtures
excluded their old locks. Compared decoded figure text with inputs and output
excerpts. Exit codes in parentheses; expected refusals are negative controls.

* `ch5-init-team` — PASS. `apm init --yes --target copilot,claude,cursor`
  (0) wrote all three. `apm install --target agents` (2) explained the
  removal. `apm install --target copilot` (0) and
  `apm install --target agent-skills` (0) accepted those names in the empty
  scaffold. This is a name check, not a test of a client.
* `ch5-targetless` — PASS. On an empty project `apm init --yes` (0)
  left targets commented; `apm install` (0) made no changes or lock.
  Separately, with only the untracked Chapter 3 skill present, `apm init --yes`
  (0) reported detection but no team selection. `apm targets add copilot claude cursor`
  (0) wrote the explicit list. The local-library controls without targets
  (`apm install`, 2, no harness) and with `targets: []` (`apm install`, 0,
  dependency locked but no team deployments) are in [Chapter 4](ch04-verification.md).
  Separate scratch-only overwrite check: `apm init --yes` (0) explicitly
  warned and replaced `existing-project` version `0.2.0` with the scaffold.
* `ch5-discover-apply`, `ch5-onboard-manifest`, `ch5-discover-install` —
  PASS. Started with only the Chapter 3 skill. `apm init --discover --format json`
  (0) reported one supported package, `applied: false`, no project changes.
  `apm init --discover --apply --yes --format json` (0) returned
  `applied: true`; saved the generated manifest and lock before selecting
  targets. The displayed manifest matches; the lock held `local_path`, a
  package hash and `deployments: []`. `apm targets add copilot` (0).
  At this point `apm install --frozen` (1) and `apm audit --ci` (1) both
  identified a discovery pin, not an installed dependency. `apm install` (0)
  then wrote `.agents/skills/checkout-review/SKILL.md` and reported personal
  Claude from the untracked source folder. `apm install --frozen` (0),
  `apm audit --ci` (0, 16 checks). In a second project with the skill and
  an existing manifest, `apm init --discover --target copilot` (2) refused
  target selection. `apm init --discover --apply --yes --format json` (0)
  added the skill and retained the existing name and version.
* `ch5-compile-check` — PASS. After Chapter 4's `apm install` (0),
  `apm compile` (0) warned that the pattern matched no files, wrote root
  `AGENTS.md` and generated `CLAUDE.md` containing `@AGENTS.md`.
  `apm compile --check` (0) said APM-owned content was current.
  `apm install --frozen` (0), `apm audit` (0), `apm audit --ci` (0).
  Outputs were uncommitted; the stale **committed** managed-section rule
  is from the [compile contract](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/cli/compile.md),
  not a simulated failure in this checkout.
* `ch5-personal-target` — PASS. Fresh Chapter 4 inputs; `apm install`
  (0), `apm targets add kiro --local` (0), `apm install` (0) wrote one
  personal `.kiro/steering/meridian-checkout.md`; `apm targets remove kiro --local`
  (0) removed that unchanged file. `apm install --frozen --target kiro`
  (0) also deployed the personal file and identified its scope. `apm install`
  (0), `apm audit --ci` (0). Inspected `.git/info/exclude`; the shared
  manifest and lock hashes stayed unchanged after the baseline install.
* `ch5-preview-manifest`, `ch5-preview`, `ch5-missing-runtime` — PASS.
  With the displayed manifest and `Check for duplicate charges on retries.`
  in `.apm/prompts/review.prompt.md`, `apm run --list` (0) listed `review`
  and `broken`; `apm install` (0), `apm audit --ci` (0). On identical
  inputs `apm preview review` (0) redacted arguments and wrote
  `.apm/compiled/review.txt`. `apm run broken` (1, expected) failed because
  the deliberately absent `apm-book-nonexistent-runtime` could not be
  found. `apm list` (0) is inventory, not the script menu. No Copilot
  session or paid service was invoked.
* `ch5-add-local` — PASS. On the Chapter 6 inputs with `dependencies.apm`
  empty, `apm install ./package` (0) added `- ./package`, wrote the lock
  and deployed rules. `apm audit --ci` (0), `apm list` (0).
* `ch5-pinned-manifest`, `ch5-current-restore`, `ch5-current-lock` — PASS.
  Anonymous public GitHub access, `microsoft/apm-sample-package` subdirectory
  `.apm/skills/style-checker` at `fb2851683be0e0e7711421d518bd8dba23b0b1f6`.
  `apm install` (0), `apm install` (0), `apm install --frozen` (0),
  `apm audit` (0), `apm audit --ci` (0, 17 checks), `apm list` (0, two
  locked copies, none modified or missing). Inspected `SKILL.md` and
  `LICENSE` in `.agents/skills/style-checker/` and `.claude/skills/style-checker/`.
  The displayed lock prefix matches; after the first resolution the SHA-256
  stayed `0d98b6b5ed2731807fbf47948efc9c0926546ff2b4100400664b6ea1ce9b0ee2`.
  In a second project with only the manifest and generated lock, new profile
  and cache, `apm install --frozen` (0) restored both copies and
  `apm audit --ci` (0) passed with the same lock bytes. Cold **online**
  restore only. No organization remote: the audit warned that organization
  policy enforcement was skipped.
* `ch5-meridian-clone` — SKIPPED-needs-network: the story's private
  Meridian repository is fictional; no private Git access attempted.
  After editorial review, extracted the clone operand and checked it with
  `git ls-remote --get-url` (0, URL expansion only). The owner is
  `meridian-finance`, matching the policy repository in Chapters 9 and 11.
  `ch5-current-setup`, `ch5-native-target-outcomes` and `ch5-frozen-boundary`
  are explanatory anchors for the exercises above, not separate transcripts.
* `ch5-add-historical`, `ch5-added-manifest-historical`, `ch5-lock-historical`,
  `ch5-restore-historical`, `ch5-meridian-manifest-historical`,
  `ch5-list-historical`, `ch5-run-historical` — unchanged code from the
  dated 2026-07-02 / 0.23.1 archive. Not current examples. Did not repeat
  a floating transitive fetch or live agent run. No claim to have induced
  an interrupted production install or tested an organization's recovery.
