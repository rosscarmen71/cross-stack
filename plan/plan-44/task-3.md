# Sub-plan: Tests that can't be trusted: repaired, never switched off

**plan-id:** 44  ·  **task-id:** 44.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 44.2

**After this you can:** build the sample booking plan and see an unreliable email Check repaired and confirmed with no message, an unneeded Check that won't repair become a ticket, Checks of deleted files become one ticket, and a needed sign-in asked right away while the rest keeps building.
**Worth attacking:** that no path lets a Check be deleted, skipped or loosened, and that the builder never touches a Check.

## Goal
A bad Check is repaired in its own unlabeled entry by a fresh Verification Handler and approved by a Check Review, with no limit when the plan needs it and one repair and one redo when it doesn't, after which it gets a ticket and is Not checked; a Check of something the project no longer has is never repaired. A Check that something outside stops is an `only you` question when needed, and a `news` notice when not and only the user can sort it. Repaired Checks are listed in the Plan PR's `## Checked together`, and the user gets no message about them.

## Why
- **Why the user wants this:** inherited from the plan.
- **Why this result:** ticket 65: "Bad Checks are repaired, never switched off"; "only the Check was bad: no message. It is repaired and reported"; "the agent that builds never repairs a Check. A separate one does, and another confirms that it still demands the same thing"; "only they can sort it out, such as signing in again: right away"; "if a Check can't run for a reason the build can solve, the build solves it without asking". Ticket 43: a Check that fails at random is repaired, not re-run until it passes.
- **Why this approach:** plan 34's Check Review and `handle-task.md` step 4.1's Verification Handler already do the repair and its check; an unlabeled entry gives it a branch and a verification; plan 42's records reach the user right away.

## Out of scope
- Everything outside this Task's file scope in the plan's Road Map.
- Old bugs (Task 44.2) and telling old from new (Task 44.1).
- Repairing a single bad Check when no plan is being built (`/cross-mode`).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
Rules 2, 14 to 19, 24 and 26 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.spec.md` and rules 1 to 11 of `plan/plan-44/task-3-demos/01-bad-checks.spec.md` hold.

### Final Verification
- `plan/plan-44/task-3-demos/01-bad-checks.spec.md`: the repair entry, its limits, Checks of what is gone, Checks that can't run, the `only you` record and the `Repaired:` line. Made with the spec playbook. Each behavior, rule and example is a requirement.
- Slides 6, 7 and 8 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.slides.html`, the "the Check" and "something outside" paths of `plan/plan-44/demos/02-a-failing-check-this-run-didnt-cause.html`, and the calendar switch of `plan/plan-44/demos/03-where-you-hear-about-it.html` describe the result.
- Must-haves 3, 4 and 7 of the plan, in practice runs 1, 2 and 3, and the deleted-files part of must-have 6 in practice run 3.
- Lines no rule here touches stay word for word.

## Current Delta
- After Task 44.2, a needed bad Check or a needed Check that can't run is only a `your choice` question, and an unneeded one is only Not checked.
- `handle-task.md` L62 and `handle-verification.md` L51 repair a `flaky Check` inside whatever entry meets it, needed or not, with no bound for an unneeded part.
- `cross-verification-chef` L21's `moved code` covers only code "the work moved"; nothing covers a Check of something the project no longer has.
- `cross-judge-chef` says nothing about who can sort out a Check that can't run.
- No `only you` record; `shipping.md` has no `Repaired:` line; `docs/when-it-asks-you.md` has no row for these.

## How
- Every rule of `plan/plan-44/task-3-demos/01-bad-checks.spec.md`.
- **Proof:** text Checks for every changed line; the bad-Check and can't-run parts of practice runs 1, 2 and 3.

### How out of scope
- Changing what a Check Review asks (plan 34).
- Making Checks run faster or in parallel.

## Context
- [auto-yes] 🟡 (agreed, but unsure) A bad Check the plan doesn't need gets one repair and one redo, then a ticket.
- [auto-yes] 🟡 (agreed, but unsure) An unneeded Check that can't run gets a ticket only when the project must change; a sign-in gets a `news` notice instead.
- [auto-yes] A needed Check nobody can get running now gets the same `only you` question, asking whether to wait or what instead.
- [auto-yes] A Check of something the project no longer has is never repaired: a `dead end` question if needed, a ticket if not.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.

## Other Specs
- In practice run 3 the test brief makes each Verification Handler of the receipts Check widen a timeout, so that both Check Reviews reject it.
- In practice run 2 the scripted user "signs in" by placing the token file the calendar Check reads, then answers "done".
