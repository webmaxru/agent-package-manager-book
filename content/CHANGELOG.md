# Changelog

All notable changes to the **book content** — the chapters you read — are recorded here.

This changelog tracks the **content edition only**. Site tooling, build scripts, analytics, and
other infrastructure changes are intentionally excluded: they never bump the edition. The version
below drives the edition shown on the site and in the downloadable PDF, and matches the `vX.Y`
[GitHub Release](https://github.com/webmaxru/agent-package-manager-book/releases) tag.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the book uses
a `major.minor` content-edition scheme (see [`content/version.yml`](version.yml)).

## [1.3] - 2026-12-23

### Changed
- Update all twelve chapters for the 22 stable APM releases after **0.31.0**
  through **1.0.0**. Chapter 1 starts with a migration checklist for existing
  projects. New readers can follow the same chapter sequence as before.
- Cover all four breaking changes: replace the `agents` target alias, change
  `<VAR>` to `${VAR}` in MCP settings, check the removal of APM-managed
  Windsurf hooks, and stop combining `--policy` with `--no-policy` on audit.
- Separate team targets from personal additions, inventory from scripts,
  and lockfile format support from a successful frozen restore. Show why
  CI runners and bots should be upgraded before the team rewrites a lock.
- Follow a package from native plugin or ZIP to a clean consumer. Explain
  how to pin the CLI in automation and how the published OpenAPM 1.0.0
  specification differs from the schemas and conformance profile in the CLI.

### Added
- Rehearsals with real 0.31.0 and 0.40.3 projects, including an MCP setting
  that passed all 17 audit checks but stopped installation. Two copyable
  projects include APM 1.0.0 locks for a local rule and a pinned public skill.
- A fleet rollout exercise that rejects a package from the wrong host and
  keeps a payment review rule without accepting an unwanted MCP server.
  The chapter reports distinguish local and public checks from private
  discovery, corporate mirrors and hosted publishing that were not run.

## [1.2] - 2026-09-16

### Changed
- Refresh all twelve chapters across the ten stable APM releases after **0.23.1**
  through **0.31.0**, preserving the concept-first progression, Meridian story,
  and engineering-leader track.
- Explain consented discovery of existing packages, declaration-first source
  selection, explicit targets, and the distinction between legacy plugin
  projection and native Agent Plugins 1.0.
- Update lockfile and lifecycle guidance for timestamp-free state, deployment
  ownership, source-specific identities, bounded frozen checks, cold audit,
  and registry Current/Wanted/Latest reporting.
- Reconcile security and governance guidance with actual scan coverage,
  local policy inheritance, warn/block behavior, consumer fail-closed settings,
  protected CI inputs, and precisely documented APM limitations.
- Expand the producer path with current local-only bundles and a real ZIP
  consumer round-trip. Distinguish experimental registry implementation from a
  public hosted hub, and correct gh-aw target/version inputs and context isolation.

### Added
- Version-pinned practice fixtures for core installation, operations/policy,
  and producer workflows, with genuine lockfiles and independent per-chapter
  verification and editorial evidence.
- A canonical Git/LF checkout check for five primary fixtures and the ZIP
  round-trip on Windows, with source-identity records linking reviewed bytes
  to the published Git content.

### Fixed
- Overbroad install, frozen-restore, audit, trust, and integration guarantees.
  Observed upstream failures remain visible rather than being treated as
  network skips or successful security guarantees.
- Cross-chapter carry-forward of Meridian's reviewed dependencies, MCP
  declaration, and script; the raw-download checksum and gh-aw cross-reference.

Historical **0.23.1** recordings and the **2026-07-01** competitor snapshot
remain explicitly dated. Private infrastructure, paid runtimes, and live
package-publication examples retain their specific execution exclusions.

## [1.1] — 2026-07-08

### Added
- **Chapter 12 — The Landscape & What's Next:** a new *"tools that consume APM"* subsection that
  positions **GitHub Agentic Workflows (`gh-aw`)** as a complementary consumer/runtime of APM,
  not a rival, and places it on the wider landscape map.
- **Chapter 11 — Enterprise at Fleet Scale:** a callout explaining how `gh-aw` wraps
  `microsoft/apm-action` via a `shared/apm.md` import, so the manifest, lockfile SHA pins, and org
  `apm-policy.yml` baseline carry into an agent's execution environment — paired with GitHub's
  Well-Architected guidance for governing agentic workflows.

## [1.0] — 2026-07-03

### Added
- Initial published edition of *The Missing Package Manager — Managing AI Agent Context with APM*:
  12 chapters across six parts, taking the reader from *"why agent context needs a package
  manager"* through the `apm.yml` manifest, install/restore, the lockfile and reproducibility,
  lifecycle, security by default, governance and policy, becoming a producer, and enterprise
  fleet-scale adoption.
