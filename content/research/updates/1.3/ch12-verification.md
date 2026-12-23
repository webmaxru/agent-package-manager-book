# Chapter 12: interoperability and rollout evidence

Verdict: PASS

Book 1.3 / APM 0.31.0 → 1.0.0, 2026-12-23. Document and interface checks only;
no claims of executing a competitor, certifying an implementation, or running a hosted agent.

## ch12-compatibility — PASS (source comparison)

Compared the [published version and §9.1](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/specs/openapm-v1.0.0.md#91-spec-versioning)
with the [tagged conformance report](https://github.com/microsoft/apm/blob/v1.0.0/CONFORMANCE.md)
and [compatibility rules](https://github.com/microsoft/apm/blob/v1.0.0/docs/src/content/docs/reference/compatibility-guarantees.md).
The immutable spec supersedes v0.1; `CONFORMANCE.md` is headed `v0.1.1` and still names
the v0.1 profile. The registry wire contract is expressly outside 1.0. The tagged CLI
reference distinguishes experimental flags from supported interfaces. See Ch2's executed
`apm experimental list --json` (0) for registry default and real format-4 lock.
Compared package forms against `consumer/install-plugins.md`, `reference/targets-matrix.md`,
`reference/cli/pack.md` and roadmap horizons against `GOVERNANCE.md` in the frozen source.
Cross-checked the 1.0.0 tag's `docs/public/specs/schemas/` directory against the
Chapter 4 and 9 exercises: the manifest and policy filenames have `-rc.1` and
`-rc.2` suffixes respectively. The published spec's version is not a schema URL.

## ch12-comparison — PASS (source comparison)

Read public repository metadata, default-branch commit records and the linked files at
these exact revisions. Changed the comparison from unsupported absence claims to the
scope of each documented record.

* `cli/cli@18686526c8ca92e83c2bbc20cfe17987b2b98fb5`: `pkg/cmd/skills/install/install.go`,
  `internal/skills/installer/installer.go` and `internal/skills/lockfile/lockfile.go`.
  A GitHub install can record source, skill folder hash and optional pin under the user home.
* `orthogonalhq/apm@7b69715994bdd68cad94e89ed699ed0bb7e932b2`: README documents its own
  public registry, `.skills/` and `apm-lock.json`.
* `TheLarkInn/aipm@a6ea2549ef9adbdc45608432a3fb6fa193d4e459`: README documents
  `aipm.toml`, `aipm.lock`, `--locked`, a source allowlist and several plugin kinds.
* `vercel-labs/skills@248fea646fa7fdc2ebee05b7c083550047bc884b`: README describes the v2
  `skills-lock.json` format, computed hash, Git commit and frozen restore.

## ch12-gh-aw — PASS (static import); ch12-gh-aw-hosted — SKIPPED-needs-network

Read [the actual shared import](https://github.com/microsoft/apm/blob/v1.0.0/.github/workflows/shared/apm.md)
(canonical LF SHA-256 `3f12b4504810659591a7901085e512ab9dd77eb30d6d34c61fb8e6d9d2e567f0`).
Two `microsoft/apm-action@v1.12.0` uses, two forwards of the `apm-version` input,
default `0.28.0`, explicit isolation on pack, concrete target validation and a same-repo
token option. Installing a new local CLI does not change the vendored file. Prior 0.31.0
packing evidence is contrasted with the distinct local CLI round trips in
[Chapter 11](ch11-verification.md#ch11-ci-current-ch11-ghaw-import-ch11-ghaw-compatibility).
No authorized live Actions artifact jobs, credentialed package access or agent runtime;
the chapter marks this boundary explicitly.
