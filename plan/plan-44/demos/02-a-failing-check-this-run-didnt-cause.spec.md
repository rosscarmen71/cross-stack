# Spec: A failing Check that this run didn't cause

The behaviors behind `02-a-failing-check-this-run-didnt-cause.html`, copied word for word from its `tree-data` block. Each is a requirement of plan 44. The rules of `01-old-bugs-and-tests-that-cant-be-trusted.spec.md` give the exact forms; the rule numbers below point to them.

## Behaviors

- **Given** a failing Check, **when** the judge cannot show the same failure on the commit the run started from, **then** the run caused it, and plan 42's fix loop deals with it.
- **Given** an old bug in a part the plan needs, **when** its fix is ready and the user takes it, **then** it was fixed without asking in its own PR into the Plan Branch, and every Task that needs that part waited for it.
- **Given** an old bug in a part the plan needs, **when** the user closes its fix PR or says no, **then** they are asked what they want instead, and everything that does not need that part keeps building.
- **Given** an old bug in a part the plan does not need, **when** an open ticket already describes the same cause, **then** no second ticket is made, and the old one is linked as Not checked.
- **Given** an old bug in a part the plan does not need, **when** no open ticket describes it, **then** it is not fixed, one ticket is made, the user hears right away, and it is listed first as Not checked.
- **Given** a bad Check in a part the plan needs, **when** it can be repaired so that it demands the same thing, **then** a Verification Handler repairs it, a second fresh agent confirms it, the user gets no message, and the Plan PR lists the repair.
- **Given** a bad Check in a part the plan needs, **when** nothing is left to try to repair it, **then** the user is asked, and the plan waits for the answer while the rest keeps building.
- **Given** a bad Check in a part the plan does not need, **when** one repair, or its one redo, is confirmed, **then** the Check is repaired, the user gets no message, and the Plan PR lists the repair.
- **Given** a bad Check in a part the plan does not need, **when** one repair and its one redo are not confirmed, **then** it gets a ticket, is listed as Not checked, and the plan goes on.
- **Given** a Check that something outside the project stops from running, **when** the plan needs that part, **then** the user is asked right away, and the plan waits while the rest keeps building.
- **Given** a Check that something outside the project stops from running, **when** the plan does not need that part and only the user can sort it out, **then** they are told right away, it is listed as Not checked, and the plan goes on.
- **Given** a Check that something outside the project stops from running, **when** the plan does not need that part and the user cannot sort it out either, **then** it is listed as Not checked, and the plan goes on.

## Rules

- The first question is answered by the judge with proof: the same failure, shown on the Baseline commit in a throwaway copy, with the command and its output (rule 1). Without that proof, the failure is the run's own.
- "What is wrong?" is the judge's kind: `old bug` (the project), `bad Check` (the Check) or `can't run` (something outside the project and its layer) (rule 2).
- "Does the plan need that part?" is the judge's `needed`, with one line why. When it is unclear, the answer is yes (rule 4).
- "Do you take the fix?" is answered by merging the fix PR in `Hands-on`, or by not refusing it in `Hands-off`, where it is merged for the user (rules 11 and 12).
- "Repaired in one try (and one redo)?" counts one Verification Handler's repair and, only if the Check Review rejects it, one redo by a fresh Verification Handler (rule 15).
- "Can only you sort it out?" is yes when the record can name one thing the user can do, such as signing in to a named service (rule 17).
- Every leaf that says Not checked also means one `Not checked:` line first in the Plan PR's `## Bad news` (rule 25).

## Examples

| Situation | Path |
|---|---|
| The waiting-list plan; "cancelling frees the spot" already failed before the run; the user merges the fix PR | yes · the project · yes · yes |
| The same, and the user closes the fix PR | yes · the project · yes · no |
| "a profile photo uploads" already failed; an open `old problem` issue describes the same cause | yes · the project · no · yes |
| "a profile photo uploads" already failed; no issue describes it | yes · the project · no · no |
| "the confirmation email is sent" fails one time and passes the other because it waits a fixed second; the waiting list sends that email | yes · the Check · yes · yes |
| 67 Checks open files that were deleted the day before; the plan needs none of those parts; they check something the project no longer has | yes · the Check · no · no |
| "the calendar syncs" can't run because the Google sign-in expired; the waiting list syncs to the calendar | yes · something outside · yes |
| The same, and the plan does not touch the calendar | yes · something outside · no · yes |
| "prices come from the supplier" can't run because the supplier's test server is down; the plan doesn't need prices | yes · something outside · no · no |
| A Check fails after Task 7.1 and passes on the Baseline commit | no |

## Not shown in the demo

- Where an old problem is found: at the start, from `baseline.md` (rule 7), or later at a Task's own verification or the final verification (rules 9 and 31 to 33). The tree is the same for all three.
- Several Checks with one cause are one old problem, with one fix or one ticket (rule 5).
- The timing of what the user hears is in `03-where-you-hear-about-it.html` and rules 24 to 28.
- A failing Check is run once more only to see whether its result changes, never until it passes (rule 3).
