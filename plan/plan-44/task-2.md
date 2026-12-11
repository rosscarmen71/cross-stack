# Sub-plan: Old bugs: fixed if needed, a ticket if not

**plan-id:** 44  ·  **task-id:** 44.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 44.1

**After this you can:** build the sample booking plan and see the broken cancelling fixed first in its own PR while the other Task builds, the photo bug become one GitHub issue (or none when one is open), a notice in the chat for each, and a question when you close the fix PR.
**Worth attacking:** that an old bug's fix never lands in a Task's branch, and that two tickets are never made for one cause.

## Goal
An old bug the plan needs is fixed at once, without asking, in its own unlabeled entry and its own PR into the Plan Branch, while only the Tasks that need it wait; a refused fix becomes a `your choice` question. An old bug the plan doesn't need gets one GitHub issue labelled `old problem`, or none when one is already open. The user gets a `news` record as soon as each fix PR or ticket is ready, and the Plan PR lists the fixes in its tour and the tickets under `## Not included`.

## Why
- **Why the user wants this:** inherited from the plan.
- **Why this result:** ticket 65: an old bug in a part the plan needs is "fixed now without asking, separately from the waiting list's own work"; any other gets a ticket, an addition to pstack, which only lists such bugs as follow-ups; the user hears "when its fix or ticket is ready"; one cause gets one fix or one ticket, and a bug that already has a ticket gets no second one; a refused fix leads to "ask what they want instead and keep building the rest".
- **Why this approach:** an unlabeled entry already has a branch, a file list, a builder and its own verification; plan 42's records already reach the user right away; plan 36's fix-PR layout already fits.

## Out of scope
- Everything outside this Task's file scope in the plan's Road Map.
- Bad Checks and Checks that can't run (Task 44.3).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
Rules 10 to 13, 20 to 24, 27, 28 and 32 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.spec.md` and rules 1 to 11 of `plan/plan-44/task-2-demos/01-old-bugs.spec.md` hold.

### Final Verification
- `plan/plan-44/task-2-demos/01-old-bugs.spec.md`: the entry, its PR, a refused fix, tickets, `news` records and the Plan PR's lines. Made with the spec playbook. Each behavior, rule and example is a requirement.
- Slides 4, 5, 8 and 9 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.slides.html`, the "the project" paths of `plan/plan-44/demos/02-a-failing-check-this-run-didnt-cause.html`, and the Chat, Fix PR and Ticket tabs of `plan/plan-44/demos/03-where-you-hear-about-it.html` describe the result.
- Must-haves 1, 5, 6 and 8 of the plan, in practice runs 1 and 3, and the refused fix of practice run 2.
- Lines no rule here touches stay word for word.

## Current Delta
- After Task 44.1, a needed old bug is only a `your choice` question; nothing fixes it apart from the Tasks.
- "Handle An Unlabeled Entry" has no old-bug case; `handle-task.md` step 4.5 would fix any `problem` inside the Task; there is no `old problem` report.
- Plan 36's rule 4 gives an unlabeled entry no PR; `opening-a-pr.md` and `templates/pr.md` have no old-bug PR.
- Nothing makes a GitHub issue; there is no ticket template, no `tickets/` folder and no `news` record.
- The Plan PR's tour and `## Not included` have no lines for old bugs; `docs/when-it-asks-you.md` has no row for them.

## How
- Every rule of `plan/plan-44/task-2-demos/01-old-bugs.spec.md`.
- The old bug's entry is an ordinary unlabeled code entry; its branch is named `cross/plan-<id>-e<n>` as today.
- **Proof:** text Checks for every changed line; a Check that the ticket template holds the six parts in order and the label command; the old-bug parts of practice runs 1, 2 and 3.

### How out of scope
- Closing a ticket when a later plan fixes the bug.
- Commenting on an issue that is already open.

## Context
- [auto-yes] 🟡 (agreed, but unsure) An old bug's fix is its own PR into the Plan Branch, merged by `Mode` like a Task PR.
- [auto-yes] 🟡 (agreed, but unsure) A ticket is a GitHub issue labelled `old problem`; without a remote or `gh`, a file in `plan/plan-<id>/tickets/`.
- [auto-yes] 🟡 (agreed, but unsure) The user is told with a `news` record, through plan 42's channel, which needs no answer.
- [auto-yes] An old bug found mid-Task makes the builder report `old problem` and wait, like `needs-files`.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.

## Other Specs
- In practice run 3 the sandbox repo starts with one open issue labelled `old problem` that describes the photo bug's cause in other words, so that sameness is judged from meaning, not a matching title.
- A fix entry that needs a file another running entry holds waits, as plan 42's rule 20 says for any repair.
