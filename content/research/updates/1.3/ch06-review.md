# Chapter 6 — The Lockfile & Reproducibility

Verdict: ACCEPT

Edition 1.3 · APM 1.0.0 (`microsoft/apm@0bed940a8fc4319254c7b32b29ef09de7eed03cc`)

Reviewed `content/chapters/the-lockfile-and-reproducibility.html` · `git hash-object` `3b32bd961a10ba2230f8a0c5dd0fe273c3ae5b70`.

Priya's incomplete pull request motivates reading owners, package identity and file hashes before choosing a repair. The four local files are sufficient for the exercise; network access is distinguished from replay and required for the optional public repair. The leader guidance follows from the separate source and deployment diffs.

The tagged `reference/compatibility.md`, `reference/lockfile-spec.md` and `src/apm_cli/deps/lockfile.py` support formats 1–4, the 0.39.2 writer boundary and hash framing. [Verification](ch06-verification.md) distinguishes lock-only resolution, source drift, edited output, missing dependency and the older Cursor render. The repeat evidence, not the unexplained Windows exit, supports recovery. The old transitive ownership transcript is not substituted for the current graph.

No blocking findings.
