---
status: accepted
---

# How a run handles problems belongs to the Execution Agent, never to the plan

Changed by [ADR 0033](0033-fixes-have-no-limit-and-a-run-asks-only-at-a-dead-end.md): there is no `Fix attempts` setting, and fixes have no limit. Changed by [ADR 0040](0040-what-is-specified-or-works-today-is-fixed-during-a-build.md): a repair may change a file outside the `File Scope`. Both records say when a run asks the user. Changed by the decision record "`Undecided choices` is folded into `Mode`": there is no `Undecided choices` setting.

A plan no longer has a Problem Solving Philosophy. Its `Permissions` say only how its code may be edited, as plain sentences, and every line is a hard rule. Everything about what a run does when something goes wrong is fixed in `/cross-execute`: a problem is fixed with the same steps every time and judged again, up to the `Fix attempts` Run Setting; anything `Permissions` do not mention follows the `Undecided choices` Run Setting (`hands-on` or `hands-off`); and a file outside an entry's file scope, a broken `Permissions` line, a Road Map that contradicts itself or a demo that cannot be reached always stops for the user. We chose this because the plan's rules overlapped with `Permissions`, the file scopes, the fix loop and the Run Settings, most plans recorded `no rule` for them, and handling a problem is not part of what a plan describes.

This supersedes the part of ADR 0004 that leaves a Problem Solving Philosophy in the plan. The rest of ADR 0004 stands.

## Considered Options

- **Keep the section, slimmed to rules for risky Tasks.** Keeps a place for "ask before the migration", but an agent still has to check two sections, and such a rule can be written as a `Permissions` line.
- **Fold it into `Permissions` as `allowed` / `forbidden` / `ask first` entries.** Gives agents keywords to match on, but makes a rarely used section harder to write than a plain sentence.

## Consequences

- `/cross-plan` step 5 only scans for risk areas and writes the user's answers into `Permissions`.
- With `hands-off`, a run may add a library or make a design choice the plan did not mention without asking. It lists each one in its report.
- A plan cannot make one run more cautious than another. That is done with the Run Settings when the run starts.
