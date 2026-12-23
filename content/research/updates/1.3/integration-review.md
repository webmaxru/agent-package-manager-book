# Edition 1.3 — Independent integration review

Verdict: ACCEPT

APM 0.31.0 → APM 1.0.0 · reviewed `microsoft/apm` tag `v1.0.0`, commit `0bed940a8fc4319254c7b32b29ef09de7eed03cc`.

Reviewed source SHA-256: `d3433a9c6d2a7f278519bfe2b6a2fe871720d857f9959bd86af44855c341019e` (UTF-8, canonical LF, `content/toc.yml` then the twelve chapter fragments in TOC order, no separators). Individual Git blob IDs are in the chapter reviews.

**Accept:** 01–12. All four prior findings are resolved. No remaining blocker.

## Re-review dispositions

1. **HIGH — resolved, [10](ch10-review.md), consumer handoff.** Extraction does not declare or authorize `local-fetch`. Checking both native settings files preserves the decision in Chapters 8 and 12.
2. **HIGH — resolved, [11](ch11-review.md), supplier scope.** All grants now specify GitHub.com. The public skill passes under the printed policy, fails when the host no longer matches and passes again after restoration. The target refusal remains a separate control.
3. **MEDIUM — resolved, [05](ch05-review.md), checkout identity.** The fictional `origin` now selects `meridian-finance`, the organization hosting the policy. The URL check is not represented as private discovery.
4. **MEDIUM — resolved, [11](ch11-review.md), pilot promotion.** The instructions-only replacement removes the server dependency before enforcement. The paired local graph control retains the retry rule without admitting the server. Private promotion still requires a clean restore and policy audit on the actual graph.

## Evidence and continuity

I compared [the impact matrix](impact.md), the twelve fresh verification records, the brief and TOC with the fragments and tagged source. All chapters use the same six ordered slots and include both Meridian and leadership passages. All 130 relative links resolve to chapter files and, where given, existing IDs. The progression from unmanaged files through ownership, deliberate change, admission, distribution and fleet decisions is consistent.

For the re-review I checked the three revised fragments and verification records, compared the [fleet controls](ch11-verification.md#revised-fleet-controls) with the supplied raw logs and outputs, and recomputed the source fingerprint. The other nine chapter blobs still match their accepted reviews. The local graph comparison uses Chapter 8's target-only blocking policy; the separate Git supplier tests use Chapter 11's printed baseline.

The four 1.0 breaks are covered: removed `agents` CLI/config spelling versus singular legacy input, root `<VAR>` refusal versus dependency holdback, retirement of APM-owned Windsurf hooks, and incompatible audit policy switches. The book separates format support from byte replay and from conformance. Historical recordings, anonymous public acquisitions, local negative controls and unavailable private or hosted exercises are distinguishable. The matrix's exclusions do not hide another required migration step.

I compared the two `backend/examples/updates/1.3/core/` source sets with 1.2 and recomputed the LF lock digests. `local-instruction` matches `5b57523faa688b9646f815ee1f90f5c7f3e7ea0e21fd56abb2e04dae30b00fec` (three workspace projections); `pinned-skill` matches `0d98b6b5ed2731807fbf47948efc9c0926546ff2b4100400664b6ea1ce9b0ee2` (one Git selection, two skill copies with licenses). Both are format 4, writer 1.0.0. CLI outcomes cited in this review are from the verification records, not a new execution. This is a manuscript review, not a release or GitHub approval.
