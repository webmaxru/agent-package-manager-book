# Chapter 2: from one Git pin to two deployed copies

Verdict: PASS

Book 1.3 / APM 0.31.0 → 1.0.0, 2026-12-23, Windows x86-64. `apm` below was the
absolute verified standalone executable in [impact.md](impact.md). `apm --version`
exited 0 and printed `Agent Package Manager (APM) CLI version 1.0.0` before each batch.
Isolated home, config and cache; public Git access, no credentials or project remote.
Copied **only** `backend/examples/updates/1.2/core/pinned-skill/apm.yml` from the book
into a new `git init -q` directory. Verified that `v1.2` contains the linked input.
Canonical LF SHA-256: `1fd06563f3f192ab5ad6fb4a250b12486e537a5090bd626fd6dd277027eb4cde`.

## ch2-view-versions — PASS

`apm experimental list --json` (0) reported `registries` disabled with source `default`.
`apm view microsoft/apm-sample-package versions` (0) included tag `v1.0.0` at `fb285168`.
The tag and the executable version are independent. The old `ch2-pin-history` figure
remains a historical syntax illustration only, not a fresh full-package test.

## ch2-current-replay — PASS

1. With `CI=true` and **no** lock, `apm install` (0) installed one APM dependency,
   recording the `.apm/skills/style-checker` subpath at
   `fb2851683be0e0e7711421d518bd8dba23b0b1f6`, version `unknown`, lock format 4,
   writer 1.0.0. `SKILL.md` existed under both `.agents/skills/style-checker/`
   and `.claude/skills/style-checker/`.
2. `apm install` (0) reported `CI is set and apm.lock.yaml exists: installing as --frozen.`
   `apm install --frozen` (0) reported `Deployed files verified against apm.lock.yaml.`
   Repeated both commands outside CI with that lock, both 0. All lock bytes preserved:
   SHA-256 `0d98b6b5ed2731807fbf47948efc9c0926546ff2b4100400664b6ea1ce9b0ee2`.
3. `apm audit` (0): two files scanned, one package replayed, `No drift detected`.
   `apm audit --ci` (0): `All 17 check(s) passed` **and** `Could not determine org from git remote; enforcement skipped`.
   This is deliberately not evidence of an organizational policy pass.
4. `apm view --file .agents/skills/style-checker/SKILL.md` (0) reported the direct
   dependency, commit and `matches the recorded deployed hash`. Appended a newline,
   `Local note.` and a newline to the disposable deployed copy. Repeated lookup (0):
   `modified since deployment (differs from the recorded hash)`, same owner.
   `apm install --frozen` (1) named that file, printed expected and observed SHA-256
   values and `--frozen: deployed files do not match the hashes recorded in apm.lock.yaml.`
   Confirmed unchanged lock. Restored the original file bytes; repeated lookup (0) matched again.

## ch2-inventory — PASS

`apm lock export --format cyclonedx` (0) returned parseable CycloneDX 1.5 with one component.
`apm lock export --format spdx` (0) returned SPDX-2.3 with one package. Both recorded
`pkg:github/microsoft/apm-sample-package@fb2851683be0e0e7711421d518bd8dba23b0b1f6#.apm/skills/style-checker`
and tree hash `7a697dc6c2fe5717f94954d6927da4e55af31be3b8fcfac9f90c515509021e27`.
An inventory is not an independent content or publisher check.

The registry comparison explicitly identifies the earlier 0.31.0 exercise; its interpretation
matches the pinned [outdated reference](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/cli/outdated.md).
An extra exploratory frozen run on a **different input**, the unmodified historical public
fixture including its old lock, timed out after 120 seconds. No exit or compatibility claim
is inferred from that attempt. The current exercise deliberately starts with the manifest only.

## ch2-shipped-restore — PASS

Verified the shipped `backend/examples/updates/1.3/core/pinned-skill/apm.yml` is
byte-identical to the published source above. Copied that project with the new lock
to an empty Git repository, isolated home, no installed modules, public Git access.
`apm --version` (0, 1.0.0), `apm install --frozen` (0, one APM dependency) and
`apm audit --ci` (0, no drift) left the format-4 lock unchanged. Recomputed and
matched the four non-null deployment hashes: two skills and two carried licenses.
