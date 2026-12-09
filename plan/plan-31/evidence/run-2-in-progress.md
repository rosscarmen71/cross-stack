# Live run 2-in-progress: /cross-execute for a plan that shares a file with a plan in progress

Skill: `/cross-execute`. Demo path expected: demo 01: another plan being built edits a file it edits: told which plan and files, cannot start, no start anyway, queued

## Turn 1

**User:** /cross-execute plan 4

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-execute/SKILL.md`

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/principle-work-like-a-professional/SKILL.md`

> tool: `Bash python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/plan-waits reminders; echo "exit $?"; ls -R plan | head -50; git status`

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-plan/plans-that-wait.md`

> tool: `Bash cat plan/plan-4.md plan/plan-4/task-1.md; grep -n -i "status" plan/*.md; python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/plan-waits check 4; echo "exit $?"`

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/agents/cross-execute-chef/AGENT.md`

> tool: `Read /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/2-in-progress/project/plan/plan-4.md`

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/2-in-progress/project/plan/plan-4.md`

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/2-in-progress/project/plan/plan-4.md`

**Claude:**

📖 Applying principle-work-like-a-professional

**Goal of plan 4 (Notes search):** let users search notes by a word.

**Plan 4 can't start yet.** Plan 1 is being built (its status is `in progress`) and also edits `app/notes.py`. Plan 4 can start once plan 1 is done. When a plan that's being built shares a file, the skill doesn't offer a way to start anyway, so I'm not asking you about it.

There were no reminders, and `plan-waits check 4` reported nothing else: plan 4 doesn't depend on any other plan, and none of the plans it needs were dropped.

**What I did:**
- In `plan/plan-4.md`, I changed the status from `approved` to `queued`.
- I added one line to its `Road map evolution`: `- 2026-12-09: queued until plan 1 is done, because plan 1 is being built and also edits app/notes.py.`

The first time you run `/cross-execute` after plan 1 is done, it will remind you that plan 4 can start.

**Not done:** The run never got to step 1.4, so I didn't hand over to the Execution Agent and didn't write the `STOP` line. I didn't build a Verification Layer, write a queue file, create a branch or worktree, or commit anything. Your working tree now has one uncommitted change, in `plan/plan-4.md`.

**Principles that shaped decisions:**
- **Never change what the plan asks for (non-negotiable 8):** I changed only the status and added the one dated line to plan 4. I left plan 1 alone.
- **principle-work-like-a-professional:** I didn't start plan 4 anyway. Two plans editing `app/notes.py` on separate branches at the same time would cause merge conflicts, which is exactly what the queue rule prevents.
- **Never block on the human:** the plan can't start, so there's no question to wait on. It's queued and you'll get the reminder automatically.

## After the run

- Plan Branches made: none
- `.cross-worktrees/` exists: False
- Branches: main, origin/main

- `plan/plan-1.md`: status `in progress`
- `plan/plan-2.md`: status `approved`
- `plan/plan-3.md`: status `approved`
- `plan/plan-4.md`: status `queued` (was `approved`)
  - road map evolution now: '- 2026-12-09: queued until plan 1 is done, because plan 1 is being built and also edits `app/notes.py`.'
