# Sub-plan: A PR closed without merging

**plan-id:** 38  ·  **task-id:** 38.4  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 38.3

**After this you can:** close a Task PR or the Plan PR without merging and be asked what you want, with everything else still building and nothing deleted until you answer.
**Worth attacking:** no branch, worktree or status may change between the close and the user's answer, except the question being recorded.

## Goal
A PR closed without merging is a question, not a delete. For a Task PR: drop the Task or build it differently, while everything that does not need it keeps building. For the Plan PR: change something, keep it for later, or drop the plan, with plan 31's questions for plans that needed it. Nothing is deleted until the user answers, and an unanswered question comes back at the next `/cross-execute`.

## Why
- **Why the user wants this:** closing a PR should never lose work the user may still want (ticket 48, "Nothing is deleted until they answer").
- **Why this result:** rules 28 to 30 of `plan/plan-38/demos/01-a-run-with-merges.spec.md`, and ADR 0015: the branch of a PR closed without merging stays until the user says what they want.
- **Why this approach:** the questions reuse the `## Needs human` record and plan 31's rules for a dropped or paused plan, so nothing is written twice.

## Out of scope
- What happens to a dropped plan's Checks (plan 32).
- Everything in the plan's `Out of scope`.

## Permissions
- The plan's permissions.

## Final State
`pr-events.md` has "A PR Closed Without Merging". Closing a Task PR or the Plan PR without merging leads to the questions of rules 28 and 29, everything else keeps building, and nothing is deleted before the answer.

### Final Verification
- `plan/plan-38/task-4-demos/01-closed-without-merging.spec.md`: every behavior, rule and example. Made with the spec playbook.
- Rules 28 to 30 of `plan/plan-38/demos/01-a-run-with-merges.spec.md`, and every "close" path of demos 02 and 03.
- Practice run 3: E.2 closed, chat closed before answering, asked again in the new chat, "build it differently" gives a `-v2` PR; E.3 closed, "drop it": E.3 `skipped` and its Sub-plan `discarded`, and the Plan PR's `## Bad news` names it. No branch was deleted before an answer (Must-have 4).
- Practice run 4: plan F closed, no answer, asked again; "change something" reopens it. Plan H closed: "keep it for later" makes it `paused` with every branch kept; closed again: "drop the plan" makes it `discarded` and asks plan 31's questions about plan J.

## Current Delta
- Nothing notices a closed PR, and nothing asks.
- `SKILL.md` step 3.2.4 drops an entry only on the user's word, with no link to a closed PR.
- `docs/workflow.md` "Coming back to a plan" and `docs/when-it-asks-you.md` have no row for a closed PR.

## How
- `pr-events.md` gains "A PR Closed Without Merging": rules 28 to 30, the two questions word for word, what each answer does, and "reopened" withdrawing the question.
- `SKILL.md` step 3.2.4: a closed PR gives its entry a `## Needs human` record with the question; the answers "drop it" and "build it differently" map to the existing "Drop the entry" and "Guidance for the work" (on a new `-v<m>` branch); a dropped plan uses plan 31's rules file.
- Guides: one row in `docs/workflow.md` "Coming back to a plan" and one in `docs/when-it-asks-you.md`'s table for a PR you closed.

### How out of scope
- A way to drop a Task other than closing its PR or saying so.

## Context
- [auto-yes] A dropped Task does not stop the plan; the Plan PR's bad news says what it no longer does. 🟡
- [auto-yes] "Build it differently" uses a new `-v<m>` branch; the old branch goes once the new PR is merged. 🟡
- [auto-yes] Unanswered questions come back at the next `/cross-execute`.

## Other Specs
- The Task question: "You closed the PR for <task id>. Drop <task id>, or build it differently? Without it, <what the plan would not do>."
- The Plan question: "You closed the Plan PR for plan <id>. Change something, keep it for later, or drop the plan?"
