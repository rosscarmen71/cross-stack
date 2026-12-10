# Spec: Old bugs: fixed if needed, a ticket if not

The detail behind slides 4, 5, 8 and 9 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.slides.html`, and the chat, fix PR and ticket tabs of `plan/plan-44/demos/03-where-you-hear-about-it.html`, which are this Task's pictures. Rules 10 to 13, 20 to 24, 27, 28 and 32 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.spec.md` hold for old bugs; this file adds the exact places and forms.

## Behaviors

- **Given** an old bug with `needed: yes` in the log, **when** the Execution Agent writes the queue, **then** it has one unlabeled entry `E<n>` covering `old bug O<n>: <the bug>`, with `files` from the cause's files, its own `with` verification, and its id in the `waits-for` of every `task` entry that needs that part and of the ship entry.
- **Given** that entry, **when** it starts, **then** a fresh builder works on `cross/plan-<id>-e<n>` from the Plan Branch with `handle-task.md`, the verdict's block as its instructions, and `bug-fix.md`.
- **Given** the fix passed its own verification, **when** the builder ships it, **then** it opens one PR into the Plan Branch with plan 36's fix-PR layout and the `## Why` of rule 11, and the Execution Agent writes a `news` record with its link.
- **Given** `Hands-on`, **when** the user merges that PR, **then** the entry is `done` and the Tasks that waited for it start.
- **Given** `Hands-off`, **when** the PR passed its review, **then** it is merged for the user, as a Task PR is.
- **Given** the user closes that PR without merging, or says no to the fix, **when** plan 38 notices it, **then** the Execution Agent writes a `your choice` record with a recommendation, and every entry that does not wait for the fix keeps running.
- **Given** an old bug with `needed: no`, **when** it is written to the log, **then** the Execution Agent reads the open issues labelled `old problem`, makes one issue from the template if none describes the same cause, and writes a `news` record with the link.
- **Given** an open issue that describes the same cause, **when** the Execution Agent finds it, **then** it makes no issue, writes `ticket <link> (already open)` in the log, and the `news` record links that issue.
- **Given** a project without a remote or without `gh`, **when** a ticket is due, **then** it is saved as `plan/plan-<id>/tickets/O<n>.md`, and the `news` record and the PR lines name that file.
- **Given** a builder whose verdict has an old bug with `needed: yes`, **when** it reads the verdict, **then** it stops that item and reports `old problem`, the Execution Agent adds the entry above and makes this entry wait for it, and the same builder is resumed once the fix entry is `done`, takes in the Plan Branch and verifies again.
- **Given** a finished run, **when** the Plan PR opens, **then** `## The tour` ends with one `Fixed on the way:` line per old bug fixed, and `## Not included` has one line per ticket.

## Rules

1. **`playbooks/old-problems.md`, `What Happens To Each`,** gains `Old bug, needed` (rules 10 to 12 of the plan's spec) and `Old bug, not needed` (rule 13), replacing the interim `your choice` record for old bugs. A new step `Tickets` holds rules 20 to 23, and a new step `Telling The User` holds rule 24's `news` form and when each is written.
2. **`/cross-execute`, "Handle An Unlabeled Entry",** gains: "**An old bug:** run `./playbooks/handle-task.md` exactly as for a `task` entry, with the verdict's old-problem block as the sub-agent's instructions and `./playbooks/bug-fix.md` as its playbook. It opens its own PR as `./playbooks/old-problems.md` says."
3. **`/cross-execute` step 3.2's "Record every report"** gains: a report of `old problem` is answered by `./playbooks/old-problems.md`, `Later`, like `needs-files`.
4. **`handle-task.md` step 4.5** gains: "**An old problem the plan needs** (`old: yes · needed: yes` in the verdict): never fix it here. Stop this item, report `old problem` with the verdict's block, and wait. You are resumed once it is dealt with; take in the Plan Branch (step 5.1) and run a new verification of the item." Its step 5.3 gains: for an old-bug entry, open the PR as `./old-problems.md` says, whatever the entry's label.
5. **The old bug's PR** (`opening-a-pr.md` and `templates/pr.md`): head `cross/plan-<id>-e<n>`, base the Plan Branch, title `<plan id> fix(<scope>): <subject>`, plan 36's fix-PR parts, and `## Why`: `Already broken before plan <id>. The plan needs it because <why>.` It goes through plan 36's PR review like any PR. `Mode` decides who merges it, as for a Task PR, and plan 38 notices the merge, a comment or a closed PR.
6. **`skills/cross-execute/templates/old-problem-ticket.md`** holds the three title forms, the six body parts of rule 21 in order, the label `old problem`, the command `gh label create "old problem" --color FBCA04 --description "Found by /cross-execute; not fixed in that plan"` used when the label is missing, and one filled example: the photo bug.
7. **`news` records** are written by the Execution Agent under `## Needs human` in the queue file, with the next `Q<k>`, as soon as a fix PR is open or a ticket is made or found. They never get an `Answer` line, and nothing waits for them.
8. **The main agent** (`/cross-execute` step 1.4, as plan 42 wrote it) gains: "A `news` record needs no answer: show it as it is and pass nothing back."
9. **`shipping.md`** fills the Plan PR's `## The tour` with rule 27's `Fixed on the way:` lines after the Tasks, and `## Not included` with rule 28's ticket lines, from `old-problems.md`.
10. **`cross-execute-chef`** lists `tickets/` among the files only it writes; `docs/plan-files.md` shows `tickets/`.
11. **`docs/when-it-asks-you.md`** gains three rows: "An old bug's fix PR waits for you · only in `Hands-on`", "You closed an old bug's fix PR that the plan needs · always", and, under a new line "You are told, not asked", "an old bug's fix PR is open" and "a ticket was made for an old bug the plan doesn't need".

## Examples

| Situation | Result |
|---|---|
| O1 "cancelling frees the spot", old bug, needed by Task 7.2 | Queue: `E1 · old bug O1: cancelling doesn't free the spot · src/bookings.js · sub-agent`; `V<k> · with E1`; Task 7.2's `waits-for` has `E1`; Task 7.1's doesn't |
| E1's fix passes | PR `7 fix(bookings): cancelling frees the spot again` from `cross/plan-7-e1` into `cross/plan-7`; `Q<k> · O1 · news` with its link |
| The user closes it in `Hands-on` | `Q<k> · E1 · your choice`: "Plan 7 needs cancelling, which was already broken before it. What do you want instead?"; Task 7.1 keeps building |
| O2 photos, two Checks, one cause, not needed; no open issue | One issue `Old bug: profile photos don't upload`, label `old problem`, listing both Checks; `Q<k> · O2 · news` |
| An open issue `Old bug: profile photo upload fails` names `src/upload.js:31` | No issue; log says `ticket <link> (already open)` |
| No GitHub remote | `plan/plan-7/tickets/O2.md`; the PR line and the news record name it |
| Task 7.2's new Check shows cancelling is broken and no older Check covered it | The builder reports `old problem`; E4 is added; Task 7.2's entry waits for E4; the same builder resumes after E4 is `done` |
| Practice run 1 | E1's PR is merged by the scripted user before Task 7.2 starts; one issue for O2; the Plan PR's tour ends with `Fixed on the way: cancelling didn't free the spot, because Task 7.2 needed it · <PR link>` |

## Not shown in the demo

- How the Execution Agent judges that an open issue describes the same cause: by reading it, with no fixed key.
- Writing the ticket's plain words: the Execution Agent's, from the verdict.
