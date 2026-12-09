# Spec: You run a plan with /cross-execute

## Behaviors
- <b>Given</b> you run a plan, <b>when</b> a plan it needs was dropped and nobody has answered for it yet, and you pick to change this plan to work without it, <b>then</b> the dropped plan's line is struck through with the date and your answer, this plan goes back to <code>draft</code>, nothing is built, and you are told to change it with /cross-plan.
- <b>Given</b> you run a plan, <b>when</b> a plan it needs was dropped and nobody has answered for it yet, and you pick to move the missing part into this plan, <b>then</b> the dropped plan's line is struck through with the date and your answer, this plan goes back to <code>draft</code>, nothing is built, and you are told to add the part with /cross-plan.
- <b>Given</b> you run a plan, <b>when</b> a plan it needs was dropped and nobody has answered for it yet, and you pick to drop this plan too, <b>then</b> it becomes <code>discarded</code>, nothing is built, and you get the same three choices for every unfinished plan that needs it.
- <b>Given</b> you run an older plan, <b>when</b> it has no Depends-on Plans list, <b>then</b> the agent works one out with a reason for each plan, shows it to you, writes it into the plan once you confirm it, and then checks the plan like any other.
- <b>Given</b> you run a plan, <b>when</b> a plan it needs is not done in main and you pick to build that one first, <b>then</b> the plan at the front of the chain is the one that runs, and the plan you asked for becomes <code>queued</code> with a dated line saying what it waits for.
- <b>Given</b> you run a plan, <b>when</b> a plan it needs is not done in main and you pick not now, <b>then</b> nothing runs, the plan becomes <code>queued</code> with a dated line saying what it waits for, and you are reminded of it the first time you use /cross-execute after its wait is over.
- <b>Given</b> you run a plan, <b>when</b> a plan it needs is not done in main and you say the list is wrong, <b>then</b> the list is corrected with you, the plan is checked again from the start, and there is never a choice to start anyway.
- <b>Given</b> you run a plan whose needed plans are all done in main, <b>when</b> another plan being built (<code>in progress</code>, or its PR still open) edits a file it edits, <b>then</b> you are told which plan and which files, it cannot start, there is no start anyway, and it becomes <code>queued</code>.
- <b>Given</b> you run a plan that nothing holds up, <b>when</b> a <code>paused</code> plan edits a file it edits, <b>then</b> you are told, it starts, and the paused plan gets a dated line saying it gave up its turn: it can resume only once this plan is done, and then takes in the latest main and runs its Checks again first.
- <b>Given</b> you run a plan that nothing holds up, <b>when</b> no paused plan edits the same files either, <b>then</b> it starts with no question, even if a plan that is only approved edits the same files.

## Rules
- The facts come from `tools/plan-waits check <id>`, run in step 1 after the plan id is confirmed: done in main, being built, overlapping files, loops and unanswered drops. The agent never works them out by reading files by hand.
- The questions are asked in the tree's order: an unanswered drop first, then a missing list, then needed plans, then plans being built, then paused plans. The first one that stops the plan ends the check.
- "Done in main" means the plan's file on the latest main says `done`. "Being built" means its status is `in progress` or its Plan Branch `cross/plan-<id>` has an open PR.
- No message or choice ever offers to start anyway.
- Before the check, `plan-waits reminders` runs, and each queued plan whose wait is over gets one line: "Plan `<id>` can start now: `<why>`. Start it?". "Not now" keeps it `queued`.
- When only some Tasks are run, the same tree is walked with the file scopes of those Tasks and of the Tasks added because they depend on them.
- When the user picks "build that one first" in a chain (31 needs 30, which needs 29), the plan at the front (29) is the one that is checked and run.
- A paused plan that gave up its turn is checked like any start when it is resumed.
- During a build, an entry that needs a file outside its scope that another plan being built holds is `needs-human`, its record names that plan, and it can go on only once that plan is done. The rest keeps building.

## Examples
| Input | Expected output |
|-------|-----------------|
| Run plan 31; plan 28 is `approved`, not in main | "Plan 31 needs plan 28 (/cross-plan): it reads the list of what a plan changes from before. Plan 28 isn't in main yet." Choices: build plan 28 first (recommended), not now. |
| Run plan 31; plan 29 is `in progress` and both edit `skills/cross-plan/SKILL.md` | "Plan 29 is being built and also edits `skills/cross-plan/SKILL.md`. Plan 31 can start once plan 29 is done." Plan 31 becomes `queued`. |
| Run plan 31; plan 29 is `paused` and edits the same file | Plan 31 starts. Plan 29's road map evolution gains "2026-12-10: gave up its turn to plan 31." |
| Start `/cross-execute` a week later; plan 28 is now `done` in main | First line: "Plan 31 can start now: plan 28 is in main. Start it?" |

## Not shown in the demo
- The wording of each message is an example. What each must say is in the Rules.
- Starting a waiting plan right after a merge, or by itself in a `Hands-off` run, belongs to Plan: Merges.
- How a resumed plan takes in the latest main uses the run's existing branch steps.
