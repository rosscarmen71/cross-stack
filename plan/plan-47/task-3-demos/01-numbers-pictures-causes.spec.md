# Spec: One number, one picture, and finding a cause

What Task 47.3 writes, and what a live run must show. Every behavior, rule and example is a requirement. "pstack" means pstack 0.15.36's poteto-mode.

## Behaviors

- **Given** this Task is built, **when** the scripted user asks to make `habit-cli list` with 5,000 habits at least 50% faster, **then** before any change the chat names the metric, the direction, a stop condition that pairs the target with at least 10 tries, the frozen command, the baseline median, and a green run of the regression gate.
- **Given** that run, **when** a try does not move the number past noise or breaks the gate, **then** it is reverted in full, and `decision.tsv` in the scratch folder still gets its row.
- **Given** that run, **when** the stop condition holds, **then** one Job PR holds one commit per kept change in the order they were kept, and its Tests part shows the median before and after with the percent change.
- **Given** "make the new recipe card match `card-old.png` exactly", **when** the chat starts, **then** it records baseline screenshots of every state before any change, never edits them afterwards, and opens a Job PR only when each state's image diff is zero.
- **Given** a baseline that looks wrong, **when** the chat sees it, **then** it stops and asks, and changes neither the baseline nor the harness.
- **Given** "why does recipe-box keep using CPU when idle?", **when** the chat answers, **then** the answer gives the cause with its file and line, a call-tree or flame-chart picture, how the mechanism was proven on the running page, and the capture's path, and ends "Want me to fix it?"; no file of the project changed.
- **Given** a saved `.cpuprofile`, **when** the scripted user says "read this profile", **then** the chat loads it into a queryable form in the scratch folder, answers with a table of the heaviest functions and their source, says whether a second recording confirmed it, and changes nothing in the project.

## Rules

1. **`skills/cross-mode/SKILL.md`** gains four rows: "Improve one number against a target ("at least 50% faster", "under 100 KB")" → `playbooks/hillclimb.md`, one Job PR; "Make it look exactly like a picture or another version" → `playbooks/visual-parity.md`, a Job PR per component or batch; "Why does the running app do this? (a leak, a spin, a glitch)" → `playbooks/runtime-forensics.md`, no change and no PR; "Read this speed recording (a profile, a trace, a heap snapshot)" → `playbooks/trace-forensics.md`, no change and no PR.
2. **`playbooks/hillclimb.md`** is pstack's with these changes only:
   - step 3: "Keep it out of the tree (gitignored)." → "Keep it in the job's scratch folder, never committed."
   - step 5: "Hand the change to a subagent using your configured hillclimb model (default `grok-4.7-xhigh-fast`) with a tight scope." → "Hand the change to a `cross-mode-chef` using the `hillclimb` line of `~/.claude/rules/pstack-models.md` (default `sonnet xhigh`) with a tight scope (principle-use-helpers-on-purpose)."; "Pick each subagent's reasoning level and fast or standard speed for the job, per the Subagents section." → the adapter sentence of Task 47.1's rule 2; "each in its own worktree" → "each in its own worktree branched from the Job Branch"; "One commit per accepted fix" → "One commit per accepted fix on the Job Branch"; "Accept only when the metric moves past noise and the gate stays green." gains "(principle-maker-never-has-the-last-word: you measure the helper's change yourself)".
   - step 8: "Run **Opening a PR** with the accepted commits stacked in the order they landed." → "Run `playbooks/opening-a-pr.md`: one Job PR, its commits in the order they were kept."
3. **`playbooks/visual-parity.md`** is pstack's with these changes only:
   - step 3: "Parallelize across worktrees, one owner per component" → "Parallelize with one `cross-mode-chef` per component, each in its own worktree (principle-use-helpers-on-purpose)".
   - step 4: "on the matching surface via the control skill" → "on the project's `verify-<app>` skill, or a page in headless Chrome when it has none"; "`/loop` per component until the diff is zero" → "Repeat per component until the diff is zero".
   - step 5: "Run **Opening a PR** per component or per safe batch." → "Run `playbooks/opening-a-pr.md` per component or per safe batch, each its own Job PR, starting from the one it needs as `job-pr`'s "The Job Branch" says."
4. **`playbooks/runtime-forensics.md`** is pstack's with these changes only:
   - after the bold first line: "Change no file of the project. Captures and notes go in `.cross-worktrees/scratch-forensics-<yyyy-mm-dd>-<slug>/`."
   - step 1: "via the control skill" → "with the project's `verify-<app>` skill, or yourself: the Chrome DevTools Protocol for a page, the platform's profiler for a process".
   - step 2: the subagent sentence → the adapter sentence of Task 47.1's rule 2.
   - step 3: "or hotfix the live code without reloading" gains ", in the running process only".
   - **Reply**: "the signal captured" → "the signal captured, with a picture"; "No fix unless asked. Hand back to Bug fix or Perf once the cause is known." → "No fix unless asked. End with one line offering a bug-fix or speed PR."
5. **`playbooks/trace-forensics.md`** is pstack's with these changes only: the same first-line addition as rule 4 with `scratch-forensics-…`; step 1's subagent sentence → the adapter sentence; step 2 "into sqlite" gains "in the scratch folder"; step 6 "Route to Bug fix or Perf issue once the cause is known." → "End with one line offering a bug-fix or speed PR."; **Reply** gains ", with a picture" after "the reduced finding".
6. **`ADAPTED.md`** gains one row per playbook, with rules 2 to 5 summarised in Notes.
7. **Lines no rule here touches stay word for word.**

## Examples

| Input | Expected output |
|---|---|
| a line-by-line comparison of each playbook with pstack's | differs only where rules 2 to 5 say |
| `git status --porcelain` after a forensics answer | the same as before it |
| `git diff <base>... -- test/visual/` after visual parity's first baseline commit | no change to any baseline file |
| `grep -rn "grok\|control skill\|Opening a PR\*\*" skills/cross-mode/playbooks/{hillclimb,visual-parity,runtime-forensics,trace-forensics}.md` | nothing |

## Not shown in the demo

- Which profiler a non-web project uses; the chat picks the platform's own and says which.
