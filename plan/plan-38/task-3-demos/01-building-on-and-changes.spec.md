# Spec: Building on while a PR waits, and your changes

What Task 38.3 delivers. Rules 16 to 27 of `../demos/01-a-run-with-merges.spec.md`, drawn on slides 4, 6, 7 and 8 of `../demos/01-a-run-with-merges.slides.html`, and the "nothing yet", "comment or review" and "Hands-off · comment later" paths of `../demos/02-a-task-pr.html`, and the "ask for a change" and "main moves" paths of `../demos/03-the-plan-pr.html`. Made with the spec playbook, because the global demos already draw it.

## Behaviors
- **Given** Task 7.2's PR is `in review` and 7.3 needs only 7.2, **when** 7.3 is ready to start, **then** it starts on `cross/plan-7-task-3` from `cross/plan-7-task-2`, and its PR goes into `cross/plan-7-task-2` with the first line `> **Merge 7.2 first.** This PR is built on the PR for 7.2.`
- **Given** 7.4 needs 7.2 and 7.3, whose PRs both wait, **when** the queue is checked, **then** 7.4 does not start until at most one of them still waits.
- **Given** a submitted review on 7.2 with `changes requested`, **when** the build notices, **then** a fresh Execution Sub-agent fixes it in 7.2's worktree, its verification and the PR Review run again, it pushes, 7.3's PR is a draft with `> **Waiting:** 7.2 is being changed.`, and a reply below each comment shows before and after.
- **Given** 7.2 is merged after that change, **when** the build notices, **then** 7.3's PR is moved onto `cross/plan-7`, takes in the Plan Branch once, is verified and reviewed again, loses both first lines, gains `## Changed since it was opened`, and is marked ready.
- **Given** the Plan PR is open, **when** main moves on GitHub, **then** the Plan PR becomes a draft with the "Being updated" line, the Plan Branch takes in main, the renumber check runs, the final verification runs again, and the PR is ready again with `## Changed since you approved` listing what came in.
- **Given** the user asks for a change on the open Plan PR, **when** the build notices, **then** a small PR from `cross/plan-7-change-1` into `cross/plan-7` is opened through the PR Review, merged by the user (`Hands-on`) or for them (`Hands-off`), and the Plan PR is checked again and updated.
- **Given** the user pushed a commit to 7.2's branch from GitHub, **when** the build notices, **then** it keeps the commit, verifies the branch again, and lists the commit in the description.

## Rules
- **Queue.** `SKILL.md` step 3.2's statuses gain `in review`: "its Task PR waits for the user". An entry may start when every entry in its `waits-for` is `done`, or is a `task` entry `in review` and is the only one of its `waits-for` not `done` (rule 17). The final verification starts only when every entry it waits for is `done`.
- **Branches.** `new-branch.md` "Steps, For Every Other Branch" step 1 starts the branch from the needed Task's branch when that Task is `in review`. The PR then goes into that branch (`opening-a-pr.md`).
- **Template.** Plan 36's `skills/cross-execute/templates/pr.md` gains three first lines, each above `## Bad news` and used only when true: `> **Merge <task id> first.** …`, `> **Waiting:** <task id> is being changed.`, `> **Being updated** with the latest main. Wait for this line to go before you merge.`, and one part for a Task PR, `## Changed since it was opened`, after `## Choices made for you`. Plan 36's PR Review rules hold for all of them.
- **Replies.** Each reply is posted below the comment it answers (`gh api repos/<owner>/<repo>/pulls/<pr>/comments/<id>/replies` for a line comment, a PR comment quoting it otherwise), follows plan 36's rule 13 for before and after, and ends with `<!-- cross-execute -->`. The run records every pushed commit as `pushed:<sha>` and every reply in `pr-events.md`.
- **Taking in main** is a new section of `merge.md`, "While The Plan PR Waits", that uses plan 36's "Record Numbers" section. A merge conflict follows the existing rules of `merge.md`: resolved when clear, otherwise asked.
- **Drafts.** `gh pr ready <n> --undo` to make a draft, `gh pr ready <n>` to undo it. The first line goes in with the same push or edit.
- **One catch-up.** A PR on top is not updated after each round of changes below it, only once after the PR below is merged (ADR 0039).

## Examples
| Situation | What happens |
|---|---|
| 7.2 in review, 7.3 needs 7.2 | 7.3 built from `cross/plan-7-task-2`, PR base `cross/plan-7-task-2`, first line "Merge 7.2 first" |
| 7.4 needs 7.2 and 7.3, both in review | 7.4 waits; once 7.2 is merged, 7.4 starts from 7.3's branch |
| A single comment "make the color darker" on 7.2 | work starts at once; 7.3's PR a draft; fix pushed; reply with before and after |
| A review with 3 line comments, submitted | one fix round for all 3; one reply below each |
| An approving review with no comment | nothing to do |
| The user merges 7.2 with "Squash and merge" | 7.3 moved onto the Plan Branch, catches up once, ready |
| `Hands-off`, a comment on merged 7.1 | a fix PR `7.1 fix(calendar): …` from `cross/plan-7-task-1-fix-1`, merged for them |
| main moves while the Plan PR waits, no conflict | draft, take in, renumber check, final verification, ready, "Changed since you approved" |
| main moves and changes the same line differently | asked about that conflict only; stays a draft |
| A comment on the Plan PR "rename the button to Plan" | small PR `7 fix(calendar): …` from `cross/plan-7-change-1`; Plan PR updated after it is merged |

## Not shown in the demo
- Merging, noticing and deleting branches: Task 38.2. Closed PRs: Task 38.4.
