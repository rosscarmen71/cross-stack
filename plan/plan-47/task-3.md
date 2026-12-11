# Sub-plan: One number, one picture, and finding a cause

**plan-id:** 47  ·  **task-id:** 47.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 47.2


## Goal
`/cross-mode` can improve one number against a target with one measured change at a time and a decision log, ending in one Job PR; make something match a picture to an image diff of zero, one component at a time, never touching the baseline; and find the cause of a live symptom or of a saved speed recording, answering with a picture and changing nothing.

## Why
- **Why the user wants this:** inherited from the plan. Improving one number, finding a cause without fixing it and matching a picture are three of the ten abilities the user kept (ticket 54); reading speed recordings is in on the user's yes in advance.
- **Why this result:** "It never says 'done' without trying the real thing", and "It says whether something was measured, worked out or guessed" (ticket 54's rules). Agents must avoid cheating tests "in every single way possible at all costs" (ticket 40), which is why the gate and the baseline are frozen.
- **Why this approach:** the four playbooks share one discipline, a frozen measurement that the job never edits, so they are built and proven together.

## Out of scope
- One-off speed fixes, which plan 46's Perf issue playbook covers.
- Fixing a cause that was found; that starts only when the user asks, as a bug fix or a speed job.
- The pstack plugin.

## Permissions
- The plan's Permissions.


## Final State
`playbooks/hillclimb.md`, `visual-parity.md`, `runtime-forensics.md` and `trace-forensics.md` exist; `SKILL.md` has their rows; `ADAPTED.md` has their rows.

### Final Verification
- `plan/plan-47/task-3-demos/01-numbers-pictures-causes.spec.md`: every file this Task writes, line by line where it is copied, and seven behaviors from live runs. Made with the spec playbook. Its rules 1 to 7 and its examples are each a requirement.
- The paths "improve one number" and "match a picture" of `plan/plan-47/demos/01-long-jobs-that-change-the-project.spec.md`, and "why is it doing this, live" and "read this recording" of `plan/plan-47/demos/02-long-jobs-that-look-keep-or-clean.spec.md`.
- The matching rules of `plan/plan-47/demos/03-what-you-get-back.spec.md`.
- **Practice run** (run 3 of the plan): `habit-cli` with a 5,000-habit fixture and "make `habit-cli list` with 5,000 habits at least 50% faster"; `recipe-box` with a rebuilt recipe card and `card-old.png`; `recipe-box` with a planted animation loop and "why does it keep using CPU when idle?"; a saved `.cpuprofile` of a slow save and "read this profile". A fresh judge reads the transcripts and the sandbox, reruns each measurement, and checks the baseline files are unchanged; two judges on different models score the last messages.
- Must-haves 2, 3, 5, 6, 7 and 8 of the plan, for these runs.


## Current Delta
- pstack's `hillclimb.md` (21 lines), `visual-parity.md` (11), `runtime-forensics.md` (11) and `trace-forensics.md` (14) are only in the plugin. They name `grok-4.7-xhigh-fast`, a "control skill", `/loop`, "Opening a PR" with stacked commits, CDP without saying how, and "Hand back to Bug fix or Perf".
- After plan 46, these jobs go to `figure-it-out`.


## How 
- Copy the four playbooks line for line from pstack 0.15.36, changing only what the spec's rules 2 to 5 list (ADR 0021).
- `principle-use-helpers-on-purpose` at Hillclimb's step 5 and Visual Parity's step 3; `principle-maker-never-has-the-last-word` where a result is accepted, in brackets.
- A Check compares each playbook with pstack 0.15.36 line by line, allowing only the listed changes.
- Must-have 8 of the plan.

### How out of scope
- A new measuring or image-diff tool. Each job builds the lever it needs inside the project's own tests, as pstack's `build-the-lever` says.



## Context
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [auto-yes] 🟡 Reading speed recordings is in.
- [auto-yes] Finding a cause changes no file of the project, answers with a picture, and ends with a one-line offer to fix.
- [auto-yes] Hillclimb's log goes in the job's scratch folder, never committed; its tries are made by `cross-mode-chef` helpers in their own worktrees.



## Other Specs
- `plan/plan-47/task-3-demos/01-numbers-pictures-causes.spec.md`
- `plan/plan-47/demos/02-long-jobs-that-look-keep-or-clean.spec.md` rule 3
