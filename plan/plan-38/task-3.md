# Sub-plan: Building on while a PR waits, and your changes

**plan-id:** 38  ·  **task-id:** 38.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 38.2

**After this you can:** comment on a waiting Task PR and get the fix and a reply with before and after in the same PR, while the next Task is already built on top of it with "Merge 7.2 first"; and see the Plan PR catch up by itself when main moves.
**Worth attacking:** a PR the build is changing must never be ready to merge without a first line saying so, and a PR on top must catch up exactly once after the one below is merged.

## Goal
Nothing stands still while a PR waits. A Task whose needed Task's PR waits is built on top of it. A comment or a submitted review starts work at once, in the same PR, with a reply below each comment, and PRs on top become drafts until the one below is merged, then catch up once. A change to a merged Task PR or to the Plan PR gets a small PR of its own. When main moves while the Plan PR waits, the Plan PR catches up as a draft and asks only about a clash only the user can settle.

## Why
- **Why the user wants this:** the run should not stand still overnight while a PR waits, and the user should not have to resume it by hand after commenting (ticket 48).
- **Why this result:** rules 16 to 27 of `plan/plan-38/demos/01-a-run-with-merges.spec.md`. PRs on top catch up once, after approval, not after every round of changes (ADR 0039). The user must never review an out-of-date PR without it saying so.
- **Why this approach:** a PR built on a waiting one goes into that one's branch, as GitHub's stacked PRs do, so each PR shows only its own work. Drafts are GitHub's own way of saying "don't merge yet".

## Out of scope
- Noticing and deleting (38.2). Closed PRs (38.4).
- What a PR says beyond the three first lines and one part of this Task (plan 36).
- When a build may repair something already approved (Plan: Builds that solve problems).
- Everything in the plan's `Out of scope`.

## Permissions
- The plan's permissions.

## Final State
A run in `Hands-on` keeps building while Task PRs wait, with stacked PRs and the "Merge first" line. Every change the user asks for on GitHub or in the chat goes into the right PR, with a reply below each comment, and drafts on top. The Plan PR catches up when main moves.

### Final Verification
- `plan/plan-38/task-3-demos/01-building-on-and-changes.spec.md`: every behavior, rule and example. Made with the spec playbook.
- Rules 16 to 27 of `plan/plan-38/demos/01-a-run-with-merges.spec.md`, and the "nothing yet", "comment or review" and "Hands-off · comment later" paths of demo 02, and the "ask for a change" and "main moves" paths of demo 03.
- Practice run 1: A.3's PR goes into `cross/plan-<id>-task-2` with "Merge A.2 first", is a draft with "Waiting" while A.2 changes (Must-have 5), and after A.2's squash merge is on the Plan Branch, verified again, ready, with `## Changed since it was opened`.
- Practice run 3: the unclear and the would-break comments get replies and no change; main moving twice gives the draft and "Being updated" every time it is checked (Must-have 5); the clash is asked about; a "merge it" followed by a catch-up push merges nothing (Must-have 6).
- Practice run 2: the comment on C.1's merged PR gives a fix PR merged for the user; the change on plan C's Plan PR gives a `-change-1` PR, merged for the user, and the Plan PR lists it.

## Current Delta
- `SKILL.md` L147 and L152: an entry starts only when everything it waits for is `done`; no `in review`.
- `new-branch.md` L23: every branch starts from the Plan Branch.
- `handle-task.md` step 7 (L102–109): no replies, no drafts on top, no unclear or would-break answers, and it reports `needs-human` again.
- `opening-a-pr.md`: every Task PR goes into the Plan Branch.
- `merge.md`: no section for taking in main while the Plan PR waits; plan 36's "Record Numbers" waits to be called.
- After plan 36, `templates/pr.md` has no first lines and no `## Changed since it was opened`.
- `docs/when-it-asks-you.md` L53–59 and `docs/images/build.py` `task_pr`: the run waits for the user's PR and the user must tell the run about comments.
- `docs/task-life-cycle.md` describes a Task merged into the Plan Branch with no waiting PR.

## How
- `SKILL.md` step 3.2: the `in review` status and its start rule, "Building On A Waiting PR" in `pr-events.md` for the order, and "A Change Is Asked For" for events of 38.2's watcher.
- `new-branch.md` "Steps, For Every Other Branch" step 1: from the needed Task's branch when that Task is `in review`.
- `opening-a-pr.md`: such a PR goes into that branch, with the "Merge first" line.
- `handle-task.md` step 5.3 in `Hands-on` reports `in review` instead of `needs-human`. Step 7 gains: one fix round for all comments of one review; a reply below each; drafts on top before the push; unclear or would-break comments answered and left; `pushed:<sha>` recorded in the report for the log.
- `pr-events.md` gains "Building On A Waiting PR" (rules 16 to 19), "Main Moves While The Plan PR Waits" (rules 20 and 21) and "A Change Is Asked For" (rules 22 to 27).
- `merge.md` gains "While The Plan PR Waits": take in the branch the run started from, run "Record Numbers", ask for a final verification; conflicts as the existing rules say.
- `templates/pr.md`: the three first lines and `## Changed since it was opened`, each with one example from the demo.
- `agents/cross-execute-sub-chef/AGENT.md`: one line that it may post replies on its Task's PR, each ending with the marker.
- Guides: `docs/when-it-asks-you.md` "When a Task's pull request waits for you" says the build keeps going and acts on comments by itself; `docs/task-life-cycle.md` gains the `in review` step; `build.py`'s `task_pr` drawing shows it, made again.

### How out of scope
- Any change to the PR Review's five rules.

## Context
- [auto-yes] Stacked PRs go into the waiting Task's branch. 🟡 If the top one is merged first, it lands in the lower PR, and the build says so.
- [auto-yes] A Task that needs two waiting Tasks waits until at most one still waits. 🟡
- [auto-yes] An approving review with no comment asks for nothing.
- [auto-yes] The small PR for a change to the Plan PR is `cross/plan-<id>-change-<n>`.
- [auto-yes] Commits someone else pushed are kept and verified again.

## Other Specs
- The reply for an unclear comment: "Do you mean <best guess>? I would <what it would do>. Nothing changes for this comment until you say."
- The reply for a change that would break something: "<what> would break, because <why>. <Option the user asked for> anyway, or <keep it as it is>? You decide."
- The comment after any push to an open PR: "Updated: <one line per change>. <!-- cross-execute -->"
