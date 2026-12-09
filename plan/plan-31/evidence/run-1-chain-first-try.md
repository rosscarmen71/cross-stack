# Live run 1-chain: /cross-execute for a plan that needs an unfinished one, in a chain

Skill: `/cross-execute`. Demo path expected: demo 01: a plan it needs is not done in main, then 'not now' (queued, reminded later); the front of the chain is named

## Turn 1

**User:** /cross-execute plan 3

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-execute/SKILL.md`

> tool: `Bash S=/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31; cat $S/skills/principle-work-like-a-professional/SKILL.md; echo ======; cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/1-chain/project && python3 $S/tools/plan-waits reminders; echo "exit $?"; ls -R plan | head -50`

**Claude:**

📖 Applying principle-work-like-a-professional

> tool: `Bash S=/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31; cat $S/skills/cross-plan/plans-that-wait.md; echo =====; cat $S/agents/cross-execute-chef/AGENT.md; echo ====; cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/1-chain/project; for f in plan/*.md plan/*/task-1.md; do`

**Claude:**

Reminders had nothing to report. Step 0 settings are already answered, plan 3 is confirmed, and git status is clean. Now the check on other plans:

> tool: `Bash python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/plan-waits check 3; echo "exit $?"`

**Claude:**

**Goal of plan 3 (Export shortcuts):** add a keyboard shortcut that opens the Export menu.

There were no reminders. Your Run Settings are the defaults, with `Parallel entries` set to 1, and plan 3 is confirmed. Your working tree is clean, so there's nothing to commit or stash. When the run starts it will work on a new branch, `cross/plan-3`, in its own copy of the folder at `.cross-worktrees/cross-plan-3`. The project folder stays on `main`.

## Plan 3 can't start yet

The check of other plans exited 1:

- **Plan 3 needs plan 2 (Export menu):** the shortcut opens plan 2's menu. Plan 2 isn't in `main` yet.
- **Plan 2 needs plan 1 (CSV export):** the menu calls plan 1's export. Plan 1 isn't in `main` either, so **plan 1 is at the front of the chain** (`1 → 2 → 3`).

There's no way to start plan 3 anyway. How do you want to go on?

1. **Build the needed one first (recommended).** I check and run **plan 1** instead. Plans 2 and 3 are set to `queued`, and you'll get a reminder the first time you use `/cross-execute` after each one's wait is over. I recommend this because plan 3 can't work without the menu, and the menu can't work without the export. Building in chain order is the only way each plan can be checked against real code.
2. **Not now.** Nothing runs. Plan 3 (and plan 2, which is in the chain) is set to `queued`.
3. **The list is wrong.** Tell me how plan 3's `Depends-on Plans` list should read. I'll write that into the plan and check it again from the start.

**Principles that shaped this:**
- **Work like a professional:** I'm not starting plan 3 on code that doesn't exist yet, and I named the front of the chain so you aren't stopped again at plan 2.
- **Never change what the plan asks for:** I changed no statuses or `Depends-on Plans` lists before your answer.

## Turn 2

**User:** not now

> tool: `Bash cd /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31 && wc -l skills/cross-execute/SKILL.md && grep -n -i "not now\|queued" skills/cross-execute/SKILL.md | head -50`

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-execute/SKILL.md`

> tool: `Bash cat skills/cross-plan/plans-that-wait.md`

> tool: `Bash cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/1-chain/project && git status --short && ls -R plan && grep -n -i "status\|road map evolution" -A3 plan/plan-3*.md plan/plan-3/*.md 2>/dev/null | head -60`

> tool: `Read /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/1-chain/project/plan/plan-3.md`

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/1-chain/project/plan/plan-3.md`

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/1-chain/project/plan/plan-3.md`

**Claude:**

**Goal of plan 3 (Export shortcuts):** add a keyboard shortcut that opens the Export menu.

Plan 3 won't run now. I set it to `queued` in `plan/plan-3.md` and added this line to its `road map evolution`:

```
- 2026-12-09: queued until plan 2 is done in main.
```

**I need to correct my last message.** It said "Not now" would also queue plan 2. The skill's rules don't do that: for "Not now", only the plan you asked for gets queued. Plans further along the chain are queued only if you choose to build the needed plan first. So plan 2 is still `approved`, plan 1 is untouched, and nothing else changed.

The first time you use `/cross-execute` after plan 2 is done in `main`, you'll get a reminder that plan 3 can start. Plan 2 needs plan 1 first, so the order is: run `/cross-execute plan 1`, then plan 2. Plan 3 is then ready.

Nothing ran: no branch, no worktree and no commit. The only change in the project folder is to `plan/plan-3.md`.

**Principles that shaped this:**
- **Never change what the plan asks for:** I changed only the status and added one dated line, which the skill allows. Plan 2 was left as it was, because the rules don't queue it for "Not now".
- **Work like a professional:** I told you outright that my earlier message was wrong about plan 2.

## After the run

- Plan Branches made: none
- `.cross-worktrees/` exists: False
- Branches: main, origin, origin/main

- `plan/plan-1.md`: status `approved`
- `plan/plan-2.md`: status `approved`
- `plan/plan-3.md`: status `queued` (was `approved`)
  - road map evolution now: '- 2026-12-09: queued until plan 2 is done in main.'
- `plan/plan-4.md`: status `approved`
