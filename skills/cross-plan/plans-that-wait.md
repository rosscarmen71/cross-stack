# Plans that wait for each other

The rules `/cross-plan` and `/cross-execute` follow when a plan needs another plan, shares a file with one, or needed a plan that was dropped. Both skills point here and copy none of it.

## Running the checker

The facts come from `tools/plan-waits`, run from the project root as `python3 <stack>/tools/plan-waits`, where `<stack>` is the folder that holds `skills/` and `tools/`. Never work them out by reading plan files by hand.

* `plan-waits check <id>` reports, for that plan: a missing `Depends-on Plans` list, each needed plan that was dropped with no answer, each needed plan not done in main (and the front of the chain), any loop, each plan being built that shares files with it, and each `paused` plan that shares files with it. Add `--tasks <task ids>` when only some Tasks run, including the ones added because they depend on them.
* `plan-waits reminders` reports every `queued` plan whose wait is over, and every unanswered question about a dropped plan.
* Exit code 0: nothing stands in the way (a paused plan that shares files does not). 1: something does, or `reminders` has something to tell. 2: it could not read the project; tell the user its message and stop.
* "Done in main" means the plan's file on the latest main says `done`. "Being built" means its status is `in progress`, or its Plan Branch `cross/plan-<id>` has an open PR.

Ask about what it reports in this order, and stop at the first section below that stops the plan: an unanswered drop, a missing list, needed plans and loops, plans being built, paused plans. Every date is today's date, as `YYYY-MM-DD`. Each question offers a recommendation and says why.

## Run too early

**When:** a plan it needs is not done in main.

**Say:** each needed plan and why it is needed, from the plan's list. In a chain, name the plan at the front. For example: "Plan 31 needs plan 28 (/cross-plan): it reads the list of what a plan changes from before. Plan 28 isn't in main yet."

**Choices:**

1. **Build the needed one first** (recommended). The plan at the front of the chain is checked and run instead. The plan the user asked for is `queued` (see Queued), and so is every plan between them in the chain.
2. **Not now.** Nothing runs. Only the plan the user asked for is `queued` (see Queued); the plans in its chain keep their status.
3. **The list is wrong.** Correct the `Depends-on Plans` list with the user, write it into the plan, and check the plan again from the start.

There is no start anyway.

A loop has no front: draw it for the user, such as `31 → 32 → 31`, and ask which plan gives way. That plan goes back to `draft`, to be changed with `/cross-plan` so the loop is gone.

## Queued

**When:** the plan has to wait, because a plan it needs is not done in main or a plan being built shares a file with it.

**Do:** set the plan's status to `queued`, and add a dated line to its `road map evolution` naming what it waits for, such as `- 2026-12-10: queued until plan 28 is done in main.` Tell the user they will be reminded the first time they use `/cross-execute` once the wait is over.

## A plan being built shares a file

**When:** another plan that is being built has a file scope that overlaps this plan's.

**Say:** which plan and which files, and that this plan can start once that plan is done. For example: "Plan 29 is being built and also edits `skills/cross-plan/SKILL.md`. Plan 31 can start once plan 29 is done."

**Do:** the plan cannot start, and offers no choice to start it. It is `queued` (see Queued).

## A paused plan shares a file

**When:** a `paused` plan has a file scope that overlaps this plan's, and nothing else stops this plan.

**Say:** which plan and which files, and that this plan starts now while the paused plan gives up its turn.

**Do:** the plan starts. Add a dated line to the paused plan's `road map evolution`: `- <date>: gave up its turn to plan <id>.` When the paused plan is resumed, it is checked like any start, so it waits while that plan is being built. Once it may resume, its Plan Branch takes in the latest main and its Checks run again before anything is built.

## A needed plan was dropped

**When:** an unfinished plan lists a `discarded` plan on a line that is not struck through. This holds whether the plan was dropped by a skill or by hand.

**Say:** "Plan <id> needs plan <dropped id> (<title>), which was dropped." Ask about each such plan, one at a time.

**Choices:**

1. **Change this plan to work without it** (recommended, because it keeps what was already approved). Set the plan to `draft`, and tell the user to change it with `/cross-plan`.
2. **Move the missing part into this plan.** Set the plan to `draft`, and tell the user to add the part with `/cross-plan`.
3. **Drop this plan too.** Set the plan to `discarded`, and ask the same three questions about every unfinished plan that needs it.

**Do:** whatever the answer, strike the line through in the plan's `Depends-on Plans` list, as `- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.` The plan cannot be built until it is answered.

## The reminder

**When:** `plan-waits reminders` reports a `queued` plan whose wait is over.

**Say:** one line for each such plan, before anything else: "Plan `<id>` can start now: `<why>`. Start it?"

**Choices:**

1. **Start it.** Run it as if the user had asked for it, starting with its check.
2. **Not now.** It stays `queued`, and is reminded again next time.
