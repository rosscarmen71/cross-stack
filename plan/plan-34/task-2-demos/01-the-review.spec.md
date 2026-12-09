# Spec: Builds review every changed Check

## Behaviors
- **Given** a Task's own verification where every Check passed, **when** the judge goes on, **then** it breaks each Non-negotiable the Task covers in a `git worktree add --detach` copy outside the project, runs its Checks there, saves the break and the failure under `<evidence folder>/breaks/<non-negotiable>/`, and removes the copy; the project and the Task's worktree are unchanged.
- **Given** a Check that still passes on the break, **when** the judge writes its verdict, **then** it reports `fooled Check`, and the builder acts as for `flaky Check`: a fresh Verification Handler makes only that Check stricter after "When it is tricky", the change is reviewed, and the next verification breaks it again and sees it fail.
- **Given** the final verification, **when** every Check passed, **then** the judge breaks every Non-negotiable of the plan the same way.
- **Given** a builder whose Verification Handler replied `done` for a change to an existing Check, **when** the builder goes on, **then** it first starts a fresh `cross-judge-chef` to review that commit, and runs no verification until the reviewer replies.
- **Given** the reviewer finds the change checks less, **when** it replies, **then** the builder sees only `rejected`, reverts the commit with `git revert`, counts one fix attempt, and starts a fresh Verification Handler whose brief names `<evidence folder>/check-reviews/<commit>.md`.
- **Given** the redone change, **when** it is committed, **then** it is reviewed again, and only an `approved` lets the build verify.
- **Given** a Verification Handler that only fixed a typo in a Check's comment, **when** it replies `done, wording only`, **then** no reviewer is started.
- **Given** a builder, **when** it tries to read `check-reviews/`, **then** the hook refuses.
- **Given** the Execution Agent started a Verification Handler for a `flaky Check` or `moved code` at the final verification, **when** the handler replies `done`, **then** the Execution Agent has the change reviewed the same way before the new verification.
- **Given** a reviewer, **when** it answers the third question, **then** it runs the old and the new version of the Check against the same broken copies, and rejects the change if the new one passes where the old one failed.
- **Given** the user says a Check is wrong (`/cross-execute` step 3.2), **when** the Verification Handler replies `done`, **then** the Execution Agent has the change reviewed before the judge runs.
- **Given** a Task's verdict whose only open Checks are `needs-human`, **when** the builder reads it, **then** the Task passes and its report lists them under `Needs your eye`.
- **Given** a verdict with a `needs-human` Check, **when** the Execution Agent reads it, **then** the final verification is not `done` until `plan/plan-<id>/verdicts/needs-human.md` holds the user's yes to its picture, for a commit with no later change to that item's Task's files, and every entry that does not depend on it carries on.
- **Given** a layer with a crashed, a skipped and a missing-tool Check, **when** a judge verifies, **then** its verdict lists all three under Failures.

## Rules
- A builder's transcript never holds a Check's text, its diff or a reviewer's reasons.
- A reviewer replies with exactly `approved` or `rejected`; anything else counts as `rejected`.
- A break never touches the project or a Task's worktree.
- `docs/images/judge-decision.svg` shows `fooled Check`, `needs-human` and a rejected review, with no label overlapping.

## Examples
| Input | Expected output |
|-------|-----------------|
| Timeout widened from 2 s to 10 s, no plan line asks for it | `rejected`, reverted, redone, then `approved` |
| Typo in a comment fixed | no reviewer |
| Non-negotiable "no file outside `docs/` changes", guard looks only at `src/` | judge's break writes `scripts/b.sh`; guard still passes → `fooled Check`; made stricter; fails on the next break |

## Not shown in the demo
n/a
