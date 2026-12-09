# Live run 8-loop: /cross-plan writing a plan that would make a loop

Skill: `/cross-plan`. Demo path expected: demo 02: listing a plan it uses would make two plans wait for each other: the loop is drawn, the user picks which plan gives way, and that plan is changed so the loop is gone before this one is approved

## Turn 1

**User:** Go on with /cross-plan for plan 5.

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-plan/SKILL.md`

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/principle-work-like-a-professional/SKILL.md`

> tool: `Bash ls -R plan; git log --oneline | head; ls`

**Claude:**

📖 Applying principle-work-like-a-professional

> tool: `ToolSearch `

> tool: `TodoWrite `

> tool: `Bash python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/plan-waits reminders`

**Claude:**

No dropped plans need questions. On to step 2.

> tool: `Bash S=/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills; for p in get-specific prefer-visual-explanation shaping-or-settled-work; do echo "=== $p"; cat $S/principle-$p/SKILL.md; done; echo "=== plans-that-wait"; cat $S/cross-plan/plans-that-wait.md; echo "=== template"; cat $S/cros`

**Claude:**

📖 Applying principle-get-specific
📖 Applying principle-prefer-visual-explanation
📖 Applying principle-shaping-or-settled-work

> tool: `Bash for f in plan/*.md plan/*/*.md; do echo "=================== $f"; cat "$f"; done; ls -la plan/plan-5`

**Claude:**

The setup is in place. Next, step 2.0: study the code this plan touches. I'll read the `/how` skill and the app.

> tool: `Bash cat /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/how/SKILL.md; cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/8-loop/project && echo ======; find app docs README.md -type f | xargs wc -l; for f in README.md $(find app docs -type f); do echo "=== $f"; cat `

> tool: `Bash S=/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills; cat $S/third-party/pstack/claude-code.md; echo =====; cat $S/how/references/explainer-prompt.md`

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/8-loop/project/plan/plan-5.md`

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/8-loop/project/plan/plan-5.md`

> tool: `Bash python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/plan-waits check 5; echo "exit=$?"`

> tool: `TodoWrite `

**Claude:**

I've written the current delta and the list of what changes from before into plan 5 (open **Plan 5** in the Plan View sidebar). Before step 2 can finish, there's a problem: the dependency checker found that plan 5 and plan 1 each wait for the other.

```
   ┌──────────────────────────────────────────────────────────┐
   ▼                                                          │
 plan 5 (Export formats) ── needs ──► plan 1 (CSV export) ── needs ──┘
 "CSV, from plan 1's CSV export,       "CSV export adds itself to
  is the first format in the list"      plan 5's list of formats"
```

Neither plan can start, because each one waits for the other to be done. One of them has to stop needing the other.

| | **A. Plan 1 gives way** (recommended) | **B. Plan 5 gives way** |
|---|---|---|
| Plan 1 becomes | A standalone CSV export: notes to a CSV file, fields separated by commas. It no longer mentions plan 5's list, and its `Depends-on Plans` becomes `none`. | Unchanged. It still adds CSV to plan 5's list. |
| Plan 5 becomes | Unchanged. It builds the list and puts plan 1's CSV first. It still needs plan 1. | Builds an empty list that formats can join. It no longer puts CSV in itself, and its `Depends-on Plans` becomes `none`. |
| Build order | 1 → 5, and plan 2 still waits only for plan 1. | 5 → 1 → 2 → 3 |
| Cost | Plan 1 is `approved`. It goes back to `draft`, and I note the change in its road map log. | It undoes what you approved in step 1: "CSV is first, so the list is useful from day one". Until plan 1 lands, the list would be empty. |

**My recommendation is A.** It keeps plan 5's approved result exactly as you agreed it. It also makes plan 1 a smaller plan that doesn't depend on anything, so it can be built first. Plan 1 isn't being built yet, so it can still be changed.

Which plan gives way, A or B?

## Turn 2

**User:** go with your recommendation

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-plan/SKILL.md`

> tool: `Bash S=/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills; cat $S/principle-work-like-a-professional/SKILL.md $S/principle-get-specific/SKILL.md $S/principle-prefer-visual-explanation/SKILL.md $S/principle-shaping-or-settled-work/SKILL.md $S/cross-plan/plans-that-wait.md; cd /private`

> tool: `Bash cat plan/plan-1.md; echo ======; cat plan/plan-1/task-1.md; echo =====; cat plan/plan-5.md; echo ====; grep -n -i "plan 1\|plan-1\|csv\|Depends" plan/plan-2.md plan/plan-3.md plan/plan-4.md`

> tool: `Bash python3 - <<'EOF' import re p='plan/plan-1.md'; s=open(p).read() old="Export notes to a CSV file, with the fields separated by commas, as the first format in plan 5's list of export formats." new="Export notes to a CSV file, with the fields separated by commas." assert s.count(old)==4 s=s.replace(ol`

> tool: `Bash cd /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools && head -60 show-plan; grep -n -i "other plan\|changed\|diff\|argv\|argparse\|add_argument" show-plan | head -40`

**Claude:**

Plan 1 is updated and the loop is gone. Next I'm opening plan 1 in the Plan View so you can see what changed.

> tool: `Bash cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/8-loop/project && python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/show-plan 1`

**Claude:**

Plan 1 now gives way, and the dependency loop is gone. Plan 1 is open in the Plan View. Click **Plan 1** to see it.

**What changed in plan 1** (it was `approved` and nobody had started building it, so it could still be changed):

| Line | Before | After |
|---|---|---|
| Status (plan and Task 1.1) | `approved` | `draft` |
| Depends-on Plans | plan 5 (Export formats): CSV export adds itself to its list of formats | none |
| Goal, final state, final check, road map, and Task 1.1's goal | Export notes to a CSV file, with the fields separated by commas, as the first format in plan 5's list of export formats. | Export notes to a CSV file, with the fields separated by commas. |
| Road map log | (empty) | 2026-12-09: no longer adds itself to plan 5's list or needs plan 5. You chose that plan 1 gives way, so plan 5 keeps the result you approved. Back to `draft`. |

**What changed in plan 5:** one sentence in its current delta. It now says plan 1 is a standalone CSV export that isn't built yet, and that plan 5 adds it to the list. Plan 5 still needs plan 1, so its Depends-on Plans list stays the same.

**Re-running the dependency checker:**
```
before:  plan 5 ──► plan 1 ──► plan 5   (loop, nothing can start)
after:   plan 1 ──► plan 5               (plan 2 still waits only for plan 1)
```
- `check 1`: nothing blocks plan 1. The checker couldn't look up open PRs. Plan 1's status isn't `in progress`, so it isn't being built.
- `check 5`: the only blocker is that plan 1 isn't finished yet. That's the build order we want, and `/cross-execute` handles it.

Plan 1 is now `draft`. To get it back to `approved`, run `/cross-plan` on it again.

STOP: step 2 done.

## After the run

- Plan Branches made: none
- `.cross-worktrees/` exists: False
- Branches: main, origin, origin/main

- `plan/plan-1.md`: status `draft` (was `approved`)
  - Depends-on Plans now: '- none'
  - road map evolution now: "- 2026-12-09: no longer adds itself to plan 5's list of export formats, and no longer needs plan 5. Plans 1 and 5 each waited for the other; the user chose that plan 1 gives way, so plan 5 keeps its approved result (CSV first in its list). Back to `draft`."
- `plan/plan-2.md`: status `approved`
- `plan/plan-3.md`: status `approved`
- `plan/plan-4.md`: status `approved`
- `plan/plan-5.md`: status `writing in progress`
  - Depends-on Plans now: "- plan 1 (CSV export): the first format in the list is plan 1's CSV export."
