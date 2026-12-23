# Chapter 3: from a local skill to a team deployment

Verdict: PASS

Book 1.3, 2026-12-23. APM 0.31.0 → 1.0.0. Windows x86-64; `apm --version`
(0) reported `Agent Package Manager (APM) CLI version 1.0.0`. Here and below
`apm` denotes the resolved absolute `apm-runtime\bin\apm-windows-x86_64\apm.exe`
with the [verified SHA-256](impact.md#runtime). The verifier used a disposable
`git init -q` repository outside the book with an isolated home, app data,
APM configuration, cache and Git configuration, UTF-8 I/O, no inherited
credentials, no terminal prompts and no color. No global install.

* `ch3-existing-skill-source`, `ch3-existing-skill-manifest`,
  `ch3-existing-skill-install` — PASS. Copied the two inputs from
  `backend/examples/updates/1.2/core/onboard-skill` without its previous lock;
  compared both decoded figures to those inputs. `apm install` (0) installed
  one local dependency. `.agents/skills/checkout-review/SKILL.md` contained
  the retry check. The lock recorded `local_path: ./.claude/skills/checkout-review`,
  `manifest_targets: [copilot]` (block form), and Copilot ownership under
  `.agents/skills/`. APM reported the untracked Claude folder as personal,
  not as a second team target. Inspected `.git/info/exclude`: APM added
  `/.claude/skills/checkout-review/SKILL.md` there. `apm audit --ci` (0):
  all 16 checks passed,
  no replay drift. Organization policy enforcement was skipped: no Git remote.
* `ch3-target-catalog`, `ch3-layout-authority`, `ch3-plugin-formats` and
  `ch3-primitive-vocabulary` are reference material, not execution transcripts.
  Cross-checked the [tagged matrix](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/targets-matrix.md),
  [classification](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/package-types.md)
  and [plugin guide](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/consumer/install-plugins.md).
  In a separate three-target project `apm install --target agents` (2,
  expected) explicitly named the removal. `apm install --target copilot`
  and `apm install --target agent-skills` both parsed and exited 0 on the
  empty scaffold. `ch3-choose-primitive`, `ch3-hooks-lifecycle`,
  `ch3-deploy-scan` and `ch3-mcp-boundary` explain review decisions.
  The scoped rules and MCP files were checked in
  [Chapter 4](ch04-verification.md); the shared Git skill directories and
  compiled import in [Chapter 5](ch05-verification.md).
* `ch3-meridian-map`, `ch3-historical-manifest-shape`,
  `ch3-historical-projection` — retained 2026-07-02 / 0.23.1 illustrations,
  not rerun or relabeled as 1.0. No client, plugin, command, hook or server
  was launched. Windsurf retirement and the other vendors' adapters are
  documented capabilities, not live migrations in this exercise.
