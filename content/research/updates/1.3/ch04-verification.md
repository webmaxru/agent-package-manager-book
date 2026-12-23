# Chapter 4: declarations, scope and projections

Verdict: PASS

Book 1.3, 2026-12-23. APM 0.31.0 → 1.0.0. Windows x86-64; `apm --version`
(0) reported 1.0.0. `apm` here denotes the [checksum-verified executable](impact.md#runtime)
at the resolved absolute `apm-runtime\bin\apm-windows-x86_64\apm.exe` path.
Separate disposable `git init -q` projects outside the book; isolated homes,
app data, Git configuration, APM configuration and caches, UTF-8 I/O, no
credentials, prompts or color. Earlier fixtures supplied **source only**,
not old locks. Checked the HTML-decoded snippets against actual files.

* `ch4-current-manifest`, `ch4-local-instruction`, `ch4-current-install`,
  `ch4-native-projection`,
  `ch4-claude-projection`, `ch4-cursor-projection` — PASS. With the
  `1.2/core/local-instruction` inputs, `apm targets` (0) showed Claude,
  Copilot and Cursor active from `apm.yml`. `apm install` (0) integrated
  three rules. The generated lock had no external dependencies but three
  workspace deployments. Verified the Copilot `applyTo` and the two displayed
  header excerpts (`paths`, `globs`) against the emitted files. After the
  [Chapter 5 compile](ch05-verification.md), `apm install --frozen` (0),
  `apm audit` (0) and `apm audit --ci` (0) passed. `apm install --target agents`
  (2, expected) named the removed spelling.
* `ch4-git-source` — PASS. Literal dependency section of the
  `ch5-pinned-manifest` project. Public, anonymous `apm install` (0) resolved
  `microsoft/apm-sample-package`, `.apm/skills/style-checker` at
  `fb2851683be0e0e7711421d518bd8dba23b0b1f6`. `apm install --frozen` (0),
  `apm audit` (0), `apm audit --ci` (0). No client executed the skill.
* `ch4-local-source-selection` — PASS. Applied the figure to Chapter 6's
  local inputs. `apm install` (0) resolved `checkout-rules`. Lock:
  `local_path: ./package`, `alias: checkout-rules`, `target_subset` containing
  only Claude. One library rule, three workspace rules. `apm audit --ci` (0).
* `ch4-dev-dependencies` — PASS. Moved the local library to `tool/` in a
  fresh copy. `apm install` (0) installed `./tool` and deployed both library
  and workspace instructions for Copilot. `apm audit --ci` (0). This tests
  author-side installation only; no package was published.
* `ch4-mcp-shape` — PASS. With `CHECKOUT_REGION` unset and
  `"<CHECKOUT_REGION>"` in the **root** declaration, `apm install` (1,
  expected) named the server, `env.CHECKOUT_REGION` and the replacement.
  Pre/post project file hashes matched. With the figure's `${CHECKOUT_REGION}`,
  `apm install` (0) warned about the unset variable and configured three targets
  in two files. Inspected `.mcp.json` (`${CHECKOUT_REGION}`) and
  `.cursor/mcp.json` (`${env:CHECKOUT_REGION}`). `apm audit` (0),
  `apm audit --ci` (0), `apm install --frozen` (0). With the old spelling
  in `package/apm.yml` in the local-library project, `apm install` (0)
  named the held-back server and deployed the rules but no server files;
  `apm audit --ci` (0). No service, credential or client was used.
* `ch4-target-boundary` — with the Chapter 4 sources and generated lock,
  no deployed files or harness markers, removed the `targets` block and ran
  `apm install` (0). It named `apm.lock.yaml recorded targets` and wrote
  rules for all three. Separate minimal manifests: `target: agents` gave a
  deprecation warning suggesting `targets: [copilot]` (`apm install`, 0);
  `targets: [agents]` produced `Unknown target 'agents'` (`apm install`, 2).
  With the Chapter 6 library, removing `targets` and starting
  with no lock or harness signals made `apm install` exit 2 (`No harness
  detected`); `apm install --target copilot` (0) deployed the instructions.
  In a separate `targets: []` project, `apm install` (0) wrote a dependency
  and empty target and deployment lists. `apm audit --ci` (0), `apm compile`
  (0); the latter wrote `AGENTS.md`. The committed-lock and Git-tracked
  inference rule is from the tagged CLI contract, not a claim that an
  untracked directory alone establishes the team.
* `ch4-declaration-authority`, `ch4-manifest-fields`, `ch4-local-path-boundary`
  and `ch4-includes-boundary` are explanatory text or reference tables;
  see the commands above for the exercised local and Git declarations.
  The distinction between pack and install is from the tagged manifest
  reference, not a publication test.
* Schema controls: prepended `$schema: https://microsoft.github.io/apm/specs/schemas/manifest-2.0.0.schema.json`
  to the local instruction manifest. `apm install` (1, expected) refused
  the unsupported contract. Replaced the version with `1.1.0` and then
  `1.0.0`: `apm install` (0 each) reported `1.0.0-rc.1` rules both times.
  `apm audit --ci` (0) on the last state. This is parser behavior, not
  conformance certification or a test of unpublished features.
* `ch4-registry-source` — 2026-09-16 / 0.31.0 loopback excerpt only;
  `ch4-init-historical`, `ch4-meridian-manifest-historical`,
  `ch4-install-historical` — 2026-07-02 / 0.23.1 archive. Not current
  recipes; retained without rerunning their old releases. The scratch
  projects had no organization remote; no organization policy was enforced.
