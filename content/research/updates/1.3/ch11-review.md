# Chapter 11 — Enterprise at Fleet Scale

Verdict: ACCEPT

Edition 1.3 · APM 1.0.0 (`microsoft/apm@0bed940a8fc4319254c7b32b29ef09de7eed03cc`)

Re-reviewed `content/chapters/enterprise-at-fleet-scale.html` · `git hash-object` `d7e24b8985a32048eb41ff3cfe01828f2e5386bb`.

The reader-first upgrade, cold versus warmed acquisition, policy selection and SARIF examples are well differentiated in [verification](ch11-verification.md). The tagged import forwards the CLI version twice and defaults to 0.28.0. Neither a local legacy round trip nor inspection of Action pins is described as a hosted run. The leader's denominator and rollback criteria are practical.

## Re-review dispositions

1. **HIGH — resolved, `ch11-org-policy-current`, lines 610–641.** All three grants specify `github.com`; the hostless deny intentionally spans hosts. This matches Chapter 9 and tagged `src/apm_cli/policy/matcher.py:288–290`. I compared the printed YAML with both saved baselines. The logs show status, frozen install and audit passing on both 1.3 fixtures; both SARIF result lists are empty and the locks match the shipped copies. The mismatched-host control rejects the GitHub skill under `dependency-allowlist` (exit 1), then passes after restoration. The separate Copilot-only addition rejects Claude and Cursor under `compilation-target` (exit 1).
2. **MEDIUM — resolved, lines 644–655.** Checkout now requires a reviewed instructions-only release, a regenerated lock, absence of the tools edge and server connection, retention of the retry rule, and passing frozen restore and audit before promotion. Chapter 8's local blocking rule, not the Git supplier baseline, is held constant for this comparison. The first install names `local-fetch` and fails. The replacement pack drops `../tools`; its install, frozen install and audit pass. I checked the resulting lock, both rendered retry instructions and absence of the native MCP files. This resolves the conflict without granting the server or claiming a private rollout.

I reviewed the [revised fleet controls](ch11-verification.md#revised-fleet-controls) and the supplied raw logs and files, not a new CLI execution. No unresolved findings.
