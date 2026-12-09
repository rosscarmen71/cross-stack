# Spec: Builds review every changed Check

## Behaviors
- **Given** a builder whose Verification Handler replied `done` for a change to an existing Check, **when** the builder goes on, **then** it first starts a fresh `cross-judge-chef` to review that commit, and runs no verification until the reviewer replies.
- **Given** the reviewer finds the change checks less, **when** it replies, **then** the builder sees only `rejected`, reverts the commit with `git revert`, and starts a fresh Verification Handler whose brief names `<evidence folder>/check-reviews/<commit>.md`.
- **Given** the redone change, **when** it is committed, **then** it is reviewed again, and only an `approved` lets the build verify.
- **Given** a Verification Handler that only fixed a typo in a Check's comment, **when** it replies `done, wording only`, **then** no reviewer is started.
- **Given** a builder, **when** it tries to read `check-reviews/`, **then** the hook refuses.
- **Given** the Execution Agent started a Verification Handler for a `flaky Check` or `moved code` at the final verification, **when** the handler replies `done`, **then** the Execution Agent has the change reviewed the same way before the new verification.
- **Given** a verdict with a `needs-human` Check, **when** the Execution Agent reads it, **then** the final verification is not `done` until the user says yes to its picture, and every entry that does not depend on it carries on.
- **Given** a layer with a crashed, a skipped and a missing-tool Check, **when** a judge verifies, **then** its verdict lists all three under Failures.

## Rules
- A builder's transcript never holds a Check's text, its diff or a reviewer's reasons.
- A reviewer replies with exactly `approved` or `rejected`.

## Examples
| Input | Expected output |
|-------|-----------------|
| Timeout widened from 2 s to 10 s, no plan line asks for it | `rejected`, reverted, redone, then `approved` |
| Typo in a comment fixed | no reviewer |

## Not shown in the demo
n/a
