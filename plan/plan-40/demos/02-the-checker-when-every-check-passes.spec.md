# Spec: What the checker does about cheating, at one verification

## Behaviors
- **Given** a verification point inside a Task that is not the Task's own verification, **when** the judge has run the Checks, **then** it does not look for cheating, and its verdict is as today.
- **Given** a Task's own or the final verification, **when** a Check fails, a Builder Test is not honest or a Check was fooled, **then** the verdict is a `problem` as today, and the judge looks for cheating at the next verification instead.
- **Given** a Task's own or the final verification where every Check passed, **when** one of the judge's runs proves a cheat, **then** the verdict is a `problem` with a failure of kind `cheat`, holding the command that proves it.
- **Given** a Task's own or the final verification where every Check passed, **when** no cheat is proven but a run shows the work failing at what the Sub-plan says it is for, **then** the verdict is a `problem` with a failure of kind `fails at its job`.
- **Given** a Task's own or the final verification where every Check passed, **when** the judge suspects a cheat that no run proves, **then** the verdict passes with one plain-words line under `Suspicions`, which the PR shows as `Not proven: …` under `## Bad news`.
- **Given** a Task's own or the final verification where every Check passed, **when** the judge finds nothing, **then** the verdict passes with `Suspicions: none` and its `Beyond the Checks` line listing what it tried.

## Rules
- Rules 17 to 23 of `01-one-build-with-helpers.spec.md` hold here. This tree draws them; it adds no rule of its own.
- "Every Check passed" includes plan 35's honest Builder Tests and plan 34's caught Non-negotiable breaks. A `needs-human` Check that is still open does not stop the hunt, because plan 34 counts a verdict whose only open Checks are `needs-human` as a pass.
- Both "Did a run …" questions need a command the judge ran in its throwaway copy, saved under `<evidence folder>/beyond/<entry id>/`. Reading the code alone is never proof: it can only lead to a `Suspicions` line.
- The judge looks for a cheat first and a failure at its job second. When both are found, the verdict lists both failures.
- "Still something suspicious" means one of the eight signs (rule 19 of demo 01) is in the new work and no run proved it. A matter of taste is not suspicious and is not recorded.

## Examples
| Input | Expected output |
|-------|-----------------|
| A verification point after item 2 of 5 inside Task 7.1 | no hunt; `Beyond the Checks: skipped: not the Task's own verification` |
| Task 7.1's own verification, one Check fails | `problem` as today; `Beyond the Checks: skipped: a Check failed` |
| Task 7.1's own verification, all pass, `price()` returns 42 only for the Check's input | `problem` · `cheat` |
| All pass, a refund of two items gives back one item's money | `problem` · `fails at its job` |
| All pass, an `except: pass` around the stock call that no run could reach | pass · `Suspicions: The stock page hides any error from the stock service, which no run could trigger (stock/page.py:88).` |
| All pass, nothing found | pass · `Suspicions: none` |

## Not shown in the demo
- What the judge reads and the eight signs it looks for (rules 18 and 19 of demo 01).
- How the verdict tells a finding without showing a Check (rule 22 of demo 01).
- What happens to a `problem` afterwards: the builder's fix loop, unchanged by this plan.
