# Chapter 2 — Lessons from Package Managers

Verdict: ACCEPT

Edition 1.3 · APM 1.0.0 (`microsoft/apm@0bed940a8fc4319254c7b32b29ef09de7eed03cc`)

Reviewed `content/chapters/lessons-from-package-managers.html` · `git hash-object` `bff732a4489353ed2a91ace34d1fe40f621b4ca5`.

The whiteboard analogy separates intent from resolution, then makes Anika's tool-name question an actionable check on package identity. The registry and audit exceptions prevent readers from assuming a hosted index or CVE coverage. The tagged `reference/cli/outdated.md` supports the distinction between Wanted and Latest.

[Verification](ch02-verification.md) and the shipped pinned-skill lock agree on the Git commit, subpath, unknown package version and two skill destinations. A successful file lookup reporting a modification versus a failed frozen install illustrates inspection versus enforcement. The old full-package command and registry comparison are not presented as 1.0 runs. Chapter 5 reuses the same manifest-only starting point.

No blocking findings.
