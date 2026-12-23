# Two clean restores with APM 1.0.0

Choose a project under `core/`. Copy **one directory at a time**, including hidden
files, into a new, empty Git repository outside the book. Keep the Git LF bytes.
Use the standalone APM 1.0.0 CLI or an isolated installation of `apm-cli==1.0.0`.
Run the following from the directory containing the copied `apm.yml`:

```sh
apm --version
apm install --frozen
apm audit --ci
```

| Project | Expected result |
| --- | --- |
| [local-instruction](core/local-instruction) | One local rule, no package download. Find `paymentAttemptId` under `.github/instructions/`, `.claude/rules/` and `.cursor/rules/`. |
| [pinned-skill](core/pinned-skill) | Requires public GitHub access on a cold cache. Look for `style-checker/SKILL.md` and `LICENSE` in both `.agents/skills/` and `.claude/skills/`. |

These are the **end states** of the exercises. The sources are the same as in
[edition 1.2](../1.2/core); the locks are real 1.0.0 output. The first install
should populate the checkout without rewriting the lock. A check in a project
without a Git remote is not an organization policy test.

For Chapter 1's upgrade, start with the **old** local instruction project and its
lock in another disposable copy. For the first resolution in Chapters 2 and 5,
start with only the public project's `apm.yml`. Compare the resulting locks to
these, not to each other. Chapter-specific operations and producer examples use
the earlier sources as directed in the text; don't reuse their old locks by default.

See the [upgrade observations](../../../../content/research/updates/1.3/ch01-verification.md)
and [public exercise](../../../../content/research/updates/1.3/ch02-verification.md).
