# Spec: A way out for Overtaken Checks (Checks a finished plan made wrong)

## Behaviors
- **Given** an old Check that fails on the Baseline, **when** the judge proves the failure comes from a commit inside a finished plan's approved scope (naming the commit and the plan), **then** the Check is an Overtaken Check, not an old bug or a bad Check.
- **Given** one or more Overtaken Checks in a run, **when** the run's first verification that finds them ends, **then** the user gets one question listing every Overtaken Check, each with the plan and commit that changed it and three answers: re-anchor to today, remove, keep red. The plan does not stop; the Overtaken Checks are "Not checked" until answered.
- **Given** the answer re-anchor, **when** a Verification Handler re-anchors the Check, **then** Check Review confirms it is at least as strict about today's approved state as it was about the old one, and a planted break of today's state turns it red (for example, a broken README link turns the re-anchored README guard red).
- **Given** the answer remove, **then** the Check is deleted with a record naming the user's answer, the plan and the commit.
- **Given** the answer keep red, **then** the answer is recorded and the Check stays red.
- **Given** a Check the user already answered about, **when** any later run finds it red, **then** it is never offered as overtaken again.
- **Given** a real old bug (for example a leftover PNG), **then** it keeps today's ticket path and is never offered as overtaken.

## Rules
- No Check is re-anchored or removed without the user's answer.
- One question per run, listing every Overtaken Check; never one question per Check.

## Examples
| Input | Expected output |
|-------|-----------------|
| `readme_and_gitignore_diff` red; plan 5's commit replaced the README text it wants | Listed as stale with plan 5 and the commit |
| User answers re-anchor | Green on today's README; a broken README link turns it red |
| User answers remove for `only_allowed_changes` | Gone from the layer, with a record of the answer |
| Leftover PNG Check red, no finished plan's commit to blame | Not offered; ticket as today |
| Next plan, `readme_and_gitignore_diff` kept red last time | Not asked again |

## Not shown in the demo
- Commit ids are made up.
- How the answer is recorded and how the removal is written is decided in the `how`.
