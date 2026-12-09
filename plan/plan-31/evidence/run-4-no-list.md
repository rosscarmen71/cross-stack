# Live run 4-no-list: /cross-execute for an older plan with no Depends-on Plans list

Skill: `/cross-execute`. Demo path expected: demo 01: an older plan with no list: the agent works one out with a reason, shows it, writes it once confirmed, then checks the plan like any other

## Turn 1

**User:** /cross-execute plan 4

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-execute/SKILL.md`

> tool: `Bash S=/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31; cat $S/skills/principle-work-like-a-professional/SKILL.md; echo ======; cat $S/skills/cross-plan/plans-that-wait.md; echo =====; cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/4-no-list/project && python3 $S/tools/`

**Claude:**

📖 Applying principle-work-like-a-professional

> tool: `Bash S=/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31; cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/4-no-list/project && sed -n '1,200p' $S/agents/cross-execute-chef/AGENT.md | grep -n -A40 -i "run settings" | head -80; echo =====; cat plan/plan-4.md plan/plan-4/task`

> tool: `Bash S=/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31; cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/4-no-list/project && grep -n -i -B2 -A30 "depends-on plans" $S/skills/cross-plan/SKILL.md | head -120; echo ====; for f in plan/plan-1.md plan/plan-2.md plan/plan-3.md`

**Claude:**

**Goal of plan 4:** let the user search their notes by a word (Task 4.1, `app/search.py`).

`plan-waits reminders` found nothing: no queued plan is ready to start and no question about a dropped plan is open.

**Run Settings:** all defaults, except `Parallel entries` = 1, as you already said. I'll run the whole of plan 4 (id confirmed). The run will work on a new branch, `cross/plan-4`, in its own copy of the folder at `.cross-worktrees/cross-plan-4`. Your project folder stays on `main`. `git status` is clean, so there's nothing to commit or stash first.

**Before it can start, I need one answer.** Plan 4 has no `Depends-on Plans` list, so the checker stopped (`no list: plan 4 has no ## Depends-on Plans section`). Here is the list I worked out from the other unfinished plans:

| Plan | Does plan 4 use what it builds? | Why |
|---|---|---|
| 1 · CSV export | No | Search reads the notes that already exist in `app/notes.py`. It doesn't use the CSV export. Plan 1 also edits `app/notes.py`, but editing the same file never puts a plan on this list. |
| 2 · Export menu | No | Plan 4's goal and Road Map say nothing about a menu. |
| 3 · Export shortcuts | No | Plan 4 needs no keyboard shortcut. |

**Proposed list:**
```md
## Depends-on Plans
- none
```

Should I write `- none` into `plan/plan-4.md` and check again? I recommend yes: search is self-contained. If you want a plan on the list, say which one, for example if search should be reachable from plan 2's Export menu.

Principles that shaped this:
- **principle-work-like-a-professional:** it's why I reasoned out each plan's tie to plan 4 instead of writing `none` straight away.
- **Non-negotiable 8:** it's why I'm asking before I write the list into the plan.

## Turn 2

**User:** yes, save it

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-execute/SKILL.md`

> tool: `Read /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/4-no-list/project/plan/plan-4.md`

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-plan/plans-that-wait.md`

> tool: `Grep `

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-plan/templates/plan.md`

**Claude:**

Placing the list after the header line, where the plan template puts it.

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/4-no-list/project/plan/plan-4.md`

> tool: `Bash python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/plan-waits check 4; echo "exit=$?"`

**Claude:**

The check passes, so step 1.3 comes next: setting the status to `in progress`.

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/4-no-list/project/plan/plan-4.md`

> tool: `Read /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/4-no-list/project/plan/plan-4/task-1.md`

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/4-no-list/project/plan/plan-4/task-1.md`

**Claude:**

**Goal of plan 4:** let the user search their notes by a word (Task 4.1, `app/search.py`).

- **List saved.** `plan/plan-4.md` now has a `## Depends-on Plans` section with `- none`, just above `## Goal`, where the plan template puts it.
- **Check passed.** I ran the dependency check again and it said "Nothing stands in the way of plan 4."
- **Statuses set.** Plan 4 and Task 4.1 (`plan/plan-4/task-1.md`) both changed from `approved` to `in progress`.

The next step is to hand the run to the Execution Agent. It gets the goal, the skill path, the project root, plan id 4 (the whole plan) and one Run Settings change: `Parallel entries` = 1.

Principles that shaped this:
- **Non-negotiable 8:** that's why the only plan edits were your confirmed list and the two status changes. I didn't touch the Goal, How or Road Map.
- **principle-work-like-a-professional:** that's why I ran the check again after saving instead of assuming `none` would pass.

STOP: hand over to the Execution Agent now.

## After the run

- Plan Branches made: none
- `.cross-worktrees/` exists: False
- Branches: main, origin/main

- `plan/plan-1.md`: status `approved`
- `plan/plan-2.md`: status `approved`
- `plan/plan-3.md`: status `approved`
- `plan/plan-4.md`: status `in progress` (was `approved`)
  - Depends-on Plans now: '- none'
