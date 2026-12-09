# Live run 7-contradiction: /cross-plan writing a plan that contradicts an unfinished one

Skill: `/cross-plan`. Demo path expected: demo 02: it contradicts another unfinished plan that is not being built, and the user picks this plan's side: the other plan is corrected before this one is approved, with a dated line in its road map evolution

## Turn 1

**User:** Go on with /cross-plan for plan 5.

> tool: `Bash cat /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-plan/SKILL.md`

> tool: `Read /Users/carmenross/.claude/projects/-private-tmp-claude-501-s-665454501704-scratchpad-plan31-live-7-contradiction-project/c0558bfc-a59f-420d-9a6f-82e9aa2a9989/tool-results/bvl1c9rnd.txt`

> tool: `Bash cd /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31; ls skills tools skills/cross-plan; cat skills/principle-work-like-a-professional/SKILL.md`

**Claude:**

📖 Applying principle-work-like-a-professional

> tool: `Bash P=/private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project; S=/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31; cd $P && python3 $S/tools/plan-waits reminders; echo "---"; cat $S/skills/cross-plan/plans-that-wait.md; echo ---; ls -R $P | grep -v node_modu`

> tool: `ToolSearch `

> tool: `TodoWrite `

**Claude:**

`plan-waits reminders` came back empty, so no dropped plans need questions. Next is step 2.

> tool: `Bash cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project; for f in plan/plan-*.md plan/plan-*/task-1.md; do echo "=== $f"; cat "$f"; done`

> tool: `Bash cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project; for f in README.md app/*.py docs/guide.md; do echo "=== $f"; cat -n "$f"; done; S=/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills; for p in get-specific prefer-visual-explanation shaping`

**Claude:**

📖 Applying principle-get-specific
📖 Applying principle-prefer-visual-explanation
📖 Applying principle-shaping-or-settled-work

> tool: `Bash cat /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/how/SKILL.md; ls /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-plan/templates; cat /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-plan/templates/plan.md`

> tool: `Bash cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project; git branch -a; git remote -v`

**Claude:**

Plan 1 is `approved` but nobody is building it: there's no `cross/plan-1` branch. Next I'll write the delta into plan 5.

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project/plan/plan-5.md`

**Claude:**

I wrote the delta and filled in `What Changes From Before`. Click **plan-5** in the Plan View sidebar to see them.

**Plan 5 contradicts plan 1.** I read every unfinished plan (1–4). Plans 2, 3 and 4 fit with this plan. Plan 1, which is approved but not being built yet, says the opposite:

```
            plan 1 (CSV export)             plan 5 (Semicolon export)
            ─────────────────────           ─────────────────────────
 Goal       "fields separated by commas"    "fields separated by semicolons"
 Final ver. "...separated by commas"        "...separated by semicolons"
 How        "Fields are separated by        (empty for now)
             commas."
                     ▼                                ▼
       a,b,c in export.py          vs       a;b;c in export.py
                  ──► Both can't be true once both are built ◄──
```

**Which one wins?**

| | Option | What changes |
|---|---|---|
| **1** | **Semicolons win** (recommended) | I correct plan 1 to stop requiring commas: its goal, final state, final verification and `how` leave the separator to plan 5. Plan 5 lists plan 1 as a plan it depends on. I show you plan 1's changed lines in the Plan View and add a dated line to its `road map evolution`. |
| 2 | Commas win | Plan 1 stays as it is. Plan 5's goal can't stand, so we go back to step 1 to change it or drop it. |
| 3 | Both: you choose the separator | This changes the `what` (adds a setting or an option), so we go back to step 1 for both plans. |

**Why I recommend 1:** you asked for semicolons most recently and gave a concrete reason (European spreadsheets). Plan 1 isn't built yet, so correcting it costs nothing. If plan 1 stopped naming a separator, each decision would live in one plan: plan 1 owns "there is a CSV export" and plan 5 owns "it uses `;`".

Which one wins?

## Turn 2

**User:** plan 5's side: semicolons

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-plan/SKILL.md`

> tool: `Bash ls -R plan && git status --short && git branch -a && cat plan/plan-1.md && echo ======= && cat plan/plan-5.md`

> tool: `Read /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/skills/cross-plan/plans-that-wait.md`

> tool: `Bash cat plan/plan-1/task-1.md; echo ====; cat app/export.py; ls /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/`

> tool: `Bash cd /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools && head -80 show-plan; grep -n "argv\|argparse\|add_argument\|changed\|diff\|other plan" show-plan | head -60`

> tool: `Grep `

**Claude:**

Semicolons win. Next I'll correct plan 1 and add plan 1 to plan 5's `Depends-on Plans`. First I'll open plan 1 in the Plan View, so its changed lines are highlighted when I save them.

> tool: `Bash cd /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project && python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/show-plan 1`

> tool: `Read /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project/plan/plan-1.md`

> tool: `Read /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project/plan/plan-1/task-1.md`

> tool: `Read /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project/plan/plan-5.md`

**Claude:**

Now I'll correct plan 1 and its Sub-plan.

> tool: `Write /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project/plan/plan-1.md`

> tool: `Write /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project/plan/plan-1/task-1.md`

**Claude:**

Next is plan 5: its `Depends-on Plans` list (step 2.5), plus its delta lines that still describe plan 1's commas.

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project/plan/plan-5.md`

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project/plan/plan-5.md`

> tool: `Edit /private/tmp/claude-501/s/665454501704/scratchpad/plan31-live/7-contradiction/project/plan/plan-5.md`

> tool: `Bash python3 /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31/tools/plan-waits check 5; echo "exit=$?"`

**Claude:**

Plan 1 is corrected so that plan 5 decides the separator. Plan 5 now lists plan 1 as a plan it depends on, and the dependency check finds no loop.

**Plan 1 changes.** Click **plan-1** in the second Plan View tab. The lines I changed are highlighted. I didn't change its status, which is still `approved`.

```
 plan 1 (CSV export)  before                      →  after
 ─────────────────────────────────────────────────────────────────────────────
 Goal         "...fields separated by commas."     →  "Export notes to a CSV file. The field
                                                       separator is left to plan 5 (Semicolon export)."
 Final state  (same as goal)                       →  (same as goal)
 Final ver.   "...fields separated by commas."     →  "Export notes to a CSV file. This plan does not
                                                       check which separator the fields use: plan 5 does."
 How          "Fields are separated by commas."    →  "This plan sets no field separator: plan 5 sets it."
 Road map 1.1 "...fields separated by commas."     →  "Export notes to a CSV file."
 Sub-plan 1.1 goal (same change as plan 1's goal)
 Road map evolution  (empty)                       →  "2026-12-09: no longer requires commas between
                                                       fields. The separator is left to plan 5 ..."
```

**Plan 5 changes.** Click **plan-5** in the Plan View sidebar to see them.
- **New `Depends-on Plans`:** `plan 1 (CSV export): it adds the CSV export in app/export.py, and this plan sets that export's field separator to ;`
- **`Current Delta` and `What Changes From Before`:** these now say plan 1 sets no separator. It used to require commas.

**Dependency check:** `plan-waits check 5` finds no loop. It reports that plan 1 isn't in main yet and that it couldn't check open PRs. That only matters when the plan is run with `/cross-execute`, so nothing changes here.

**Still open for step 3:** what happens to a note that contains `;`, such as `buy milk; eggs`.

STOP: step 2 done.

## After the run

- Plan Branches made: none
- `.cross-worktrees/` exists: False
- Branches: main, origin, origin/main

- `plan/plan-1.md`: status `approved`
  - road map evolution now: '- 2026-12-09: no longer requires commas between fields. The separator is left to plan 5 (Semicolon export), which uses `;` so spreadsheets set to European number formats open the file. The user chose this while planning plan 5.'
- `plan/plan-2.md`: status `approved`
- `plan/plan-3.md`: status `approved`
- `plan/plan-4.md`: status `approved`
- `plan/plan-5.md`: status `writing in progress`
  - Depends-on Plans now: "- plan 1 (CSV export): it adds the CSV export in `app/export.py`, and this plan sets that export's field separator to `;`."
