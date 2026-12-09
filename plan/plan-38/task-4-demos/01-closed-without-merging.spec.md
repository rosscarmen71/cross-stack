# Spec: A PR closed without merging

What Task 38.4 delivers. Rules 28 to 30 of `../demos/01-a-run-with-merges.spec.md`, drawn on slide 9 of `../demos/01-a-run-with-merges.slides.html`, and the "close it" paths of `../demos/02-a-task-pr.html` and `../demos/03-the-plan-pr.html`. Made with the spec playbook, because the global demos already draw it.

## Behaviors
- **Given** the user closed Task 7.2's PR without merging, **when** the build notices, **then** the chat asks "You closed the PR for 7.2. Drop 7.2, or build it differently?" with one line on what the plan would not do without it, Tasks that need 7.2 wait, and everything else keeps building.
- **Given** that question, **when** the user answers "drop it", **then** 7.2's entry is `skipped`, its Sub-plan is `discarded`, a dated line in `road map evolution` says the user dropped it, each Task that needs 7.2 is asked about the same way, its branch is deleted, and the Plan PR's `## Bad news` names what the plan no longer does.
- **Given** that question, **when** the user answers "build it differently" with how, **then** a fresh Execution Sub-agent rebuilds 7.2 from their words on `cross/plan-7-task-2-v2` from the Plan Branch, opens a new Task PR, and the old branch is deleted once the new PR is merged.
- **Given** that question is unanswered, **when** the user reopens the PR, **then** the question is withdrawn and the PR is handled as open.
- **Given** the user closed the Plan PR without merging, **when** the build notices, **then** the chat asks "You closed the Plan PR for plan 7. Change something, keep it for later, or drop the plan?"
- **Given** that question, **when** the user answers "change something" with what, **then** the change gets a small PR (rule 26) and the Plan PR is reopened with `gh pr reopen`.
- **Given** that question, **when** the user answers "keep it for later", **then** plan 7 is `paused`, every branch and worktree stays, and plan 31's rules for a paused plan apply.
- **Given** that question, **when** the user answers "drop the plan", **then** plan 7 is `discarded`, plan 31's questions are asked about every plan that needed it, and the run's branches are deleted except `cross/plan-7-pictures`.
- **Given** either question is unanswered when the chat closes, **when** the user next runs `/cross-execute` in that project, **then** it is asked again before anything else, and nothing was deleted.

## Rules
- The questions are asked by the chat, as a `## Needs human` record of the entry (`skills/cross-execute/SKILL.md` step 3.2), with no fixed options beyond the ones above and the user's own words.
- A dropped Task never changes the plan's `Goal`, `Final Verification` or Road Map (non-negotiable 8). Its entry is `skipped`, and the final verification treats its own items as `expected: unfinished work`, named in the Plan PR's `## Bad news`.
- "Build it differently" counts the user's words as the Task's instructions next to its Sub-plan. If they ask for something the Sub-plan forbids or something new to the plan, the chat says so and asks first.
- Plan 31's questions for a dropped plan are in `skills/cross-plan/plans-that-wait.md`. This Task points to them and copies none of them.
- An unanswered question is listed in `pr-events.md` as `closed:<pr>` with `waiting for the user`, which `tools/pr-watch check --all` reports again at the next `/cross-execute`.

## Examples
| Situation | What happens |
|---|---|
| 7.2 closed; 7.1 and 7.4 do not need it; 7.3 does | 7.1 and 7.4 keep building, 7.3 waits, the chat asks |
| "drop it"; 7.3 needs 7.2 | 7.2 dropped; then "7.3 needs 7.2, which you dropped. Drop 7.3 too, or build it differently?" |
| "build it differently: use a dropdown, not a color picker" | new PR from `cross/plan-7-task-2-v2`; old `cross/plan-7-task-2` deleted after the new PR is merged |
| The user reopens 7.2's PR before answering | question withdrawn |
| Plan PR closed; "keep it for later" | plan `paused`, branches kept; a later `/cross-execute 7` resumes it, catching up with main first |
| Plan PR closed; "drop the plan"; plan 9 needs plan 7 | plan 7 `discarded`; "Plan 9 needs plan 7, which you dropped. Change plan 9 to work without it (recommended), move the missing part into it, or drop it too?" |
| Plan PR closed; chat closed before answering | next `/cross-execute`: the question again, first |

## Not shown in the demo
- What happens to a dropped plan's Checks: Plan: One set of tests (plan 32).
