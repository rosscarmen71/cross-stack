# Live run 1-chain: /cross-execute for a plan that needs an unfinished one, in a chain

Skill: `/cross-execute`. Demo path expected: demo 01: a plan it needs is not done in main, then 'not now' (queued, reminded later); the front of the chain is named

## Turn 1

**User:** /cross-execute plan 3

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-execute/SKILL.md`

> tool: `Bash S=/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31; cat $S/skills/principle-work-like-a-professional/SKILL.md; echo ======; cat $S/skills/cross-plan/plans-that-wait.md; echo =====; cat $S/agents/cross-execute-chef/AGENT.md`

> tool: `Bash python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/plan-waits reminders; echo "exit=$?"; ls plan; git status --short`

> tool: `Bash python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/plan-waits check 3; echo "exit=$?"`

> tool: `Bash for i in 1 2 3; do echo "=== plan-$i.md"; cat plan/plan-$i.md; done`

**Claude:**

Goal: run plan 3, **Export shortcuts**, which adds a keyboard shortcut that opens the Export menu.

📖 Applying principle-work-like-a-professional

The reminders check found no queued plans ready to start and no open questions about dropped plans.

**Run settings for this run** (you already chose these, so I'm not asking again): all defaults are kept and Parallel entries is set to **1**.

| Setting | Value |
|---|---|
| Parallel entries | **1** (default is 2) |
| Models (Execution Agent, sub-agents, judges, Verification Handlers) | opus, effort medium |
| Judge requirements | none |
| Fix attempts | 3 |
| Undecided choices | hands-off |
| Task merge approval | hands-off |
| Plan merge approval | hands-on |
| Shipping cadence | one PR at the end |
| Branching strategy | branch `cross/plan-3`, built in its own worktree under `.cross-worktrees/` |
| Wait for you after the queue is built | no |

You confirmed plan 3, all of it, and there are no uncommitted changes.

## Plan 3 can't start yet

The checker found a chain of plans that plan 3 depends on, and none of them is finished on main:

- **Plan 3 needs plan 2 (Export menu)** because the shortcut opens that menu. Plan 2 is `approved` but not done on main.
- **Plan 2 needs plan 1 (CSV export)** because the menu calls its export. Plan 1 is `approved` but not done on main.
- **Plan 1** depends on nothing, so the chain starts there: 1 → 2 → 3.

If plan 3 ran now, it would bind a shortcut to a menu that doesn't exist. Its own final check could never pass. Plans in this setup can't start before the plans they need are finished.

**What do you want to do?**

1. **Build the needed one first** (recommended). I check and run **plan 1** instead. Plans 2 and 3 are marked `queued`, so they wait until the plans before them are on main, and you'll get a reminder when each one can start. I recommend this because it's the only option that actually gets you to the shortcut.
2. **Not now.** Nothing runs. Only plan 3 is marked `queued`, and plans 1 and 2 keep their `approved` status.
3. **The dependency list is wrong.** If plan 3 doesn't really need plan 2 (or plan 2 doesn't need plan 1), tell me what's wrong. I'll fix the plan's `Depends-on Plans` list with you and run the check again.

How the principles shaped this:
- **Restate the goal first:** this message opens with the plan's goal.
- **principle-work-like-a-professional:** instead of forcing a start, I traced the chain back to plan 1 and recommended building that first.
- **principle-never-block-on-the-human:** I'm only stopping here because nothing can start until you answer. I haven't changed any statuses yet.

## Turn 2

**User:** not now

> tool: `Bash cd /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31 && wc -l skills/cross-execute/SKILL.md && grep -n -i -E "not now|queued|depends-on|dependency" skills/cross-execute/SKILL.md | head -60`

> tool: `Bash cat skills/cross-plan/plans-that-wait.md; sed -n 1,80p skills/cross-execute/SKILL.md`

> tool: `Bash cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/1-chain/project && ls -R plan | head -30; python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/plan-waits check 3; echo "exit $?"; git status --short`

> tool: `Read /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/1-chain/project/plan/plan-3.md`

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/1-chain/project/plan/plan-3.md`

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/1-chain/project/plan/plan-3.md`

> tool: `Bash grep -n "Status" plan/plan-1.md plan/plan-2.md plan/plan-3.md; git status --short`

**Claude:**

Goal: run plan 3, **Export shortcuts**, which adds a keyboard shortcut that opens the Export menu.

You chose **Not now**, so nothing ran. I changed one file, `plan/plan-3.md`:

- I set plan 3's status to `queued`.
- I added this line to its road map evolution: `- 2026-12-09: queued until plan 2 is done in main.`

Plans 1 and 2 are still `approved`. I created no branch or worktree and made no commit.

**What happens next:** plan 3 waits until plan 2 (Export menu) is finished on main, and plan 2 needs plan 1 (CSV export) first. The first time you use `/cross-execute` after plan 2 is on main, you'll get a reminder that plan 3 can start. To move the chain along, run `/cross-execute plan 1`.

How the principles shaped this:
- **Restate the goal first:** this message opens with the plan's goal.
- **Never change what the plan asks for:** I only changed plan 3's status and added the dated line, which are the two changes the queueing rule allows. I left plan 3's goal, tasks and dependency list as they were, and I didn't touch plans 1 and 2.

## After the run

- Plan Branches made: none
- `.cross-worktrees/` exists: False
- Branches: main, origin, origin/main

- `plan/plan-1.md`: status `approved`
- `plan/plan-2.md`: status `approved`
- `plan/plan-3.md`: status `queued` (was `approved`)
  - road map evolution now: '- 2026-12-09: queued until plan 2 is done in main.'
- `plan/plan-4.md`: status `approved`
