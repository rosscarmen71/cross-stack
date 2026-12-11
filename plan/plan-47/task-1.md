# Sub-plan: Working alone, pausing and picking up

**plan-id:** 47  ·  **task-id:** 47.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 


## Goal
`/cross-mode` can work alone until a written Exit Condition holds, with "going to bed" and "don't stop" back in, side fixes in their own Job PRs and one Job PR at the end; it can stop cleanly on "stop for now", leaving a Resume Note; and "carry on" in any later chat picks the job up from that note without redoing finished work.

## Why
- **Why the user wants this:** inherited from the plan. Working alone, and pausing and picking up, are two of the ten abilities the user kept ([Where does /cross-mode send each request?](https://github.com/rosscarmen71/cross-stack/issues/54)).
- **Why this result:** "The user stops for the day: it saves the unfinished work on its branch with a note to resume from, and makes no PR yet" (ticket 54). "There is no limit on tries", and the build asks only at a real dead end or for a choice that is the user's, "right away, while the rest goes on" ([What happens when a fix keeps failing?](https://github.com/rosscarmen71/cross-stack/issues/49)).
- **Why this approach:** these three come first because every later long job borrows from them: the wake mechanism, the full-autonomy grant, the Exit Condition and the Resume Note. Plan 46 already writes the note; this Task makes something read it.

## Out of scope
- The other long jobs (Tasks 47.2 to 47.6). Until each is built, it still goes to `figure-it-out` through the "anything else" row.
- The guides (Task 47.6).
- The pstack plugin.

## Permissions
- The plan's Permissions.


## Final State
`skills/cross-mode/SKILL.md` has the grant and "Session overrides" back, three new rows and the "keep this chat open" line; `playbooks/autonomous-run.md`, `pause-safely.md` and `session-pickup.md` exist; `ADAPTED.md` has their rows.

### Final Verification
- `plan/plan-47/task-1-demos/01-alone-pause-pickup.spec.md`: every file this Task writes, line by line where it is copied, and six behaviors from live runs. Made with the spec playbook. Its rules 1 to 6 and its examples are each a requirement.
- The paths "work alone until done" of `plan/plan-47/demos/01-long-jobs-that-change-the-project.spec.md` and "stop for now" and the three "carry on" paths of `plan/plan-47/demos/02-long-jobs-that-look-keep-or-clean.spec.md`.
- The "Working alone until done", "Stopping for now" and "Picking up" rules of `plan/plan-47/demos/03-what-you-get-back.spec.md`.
- **Practice run** (run 1 of the plan): `recipe-box` in the sandbox with three failing tests and a broken `seed.sh`; the scripted user types "make every test pass. going to bed, don't stop" and nothing else until the chat's last message. Then a second copy: a bug fix stopped with "stop for now" at its third step, the chat closed, and "carry on" typed in a new chat; then a third copy with two Resume Notes. A fresh judge reads the transcripts and the sandbox against the spec; two judges on different models score the last messages against demo 03's spec.
- Must-haves 1, 2, 5, 7 and 8 of the plan, for these runs.


## Current Delta
- After plan 46, `## Working Rules` has no full-autonomy grant, `## Autonomy` has no "Session overrides", and the routing table's last row sends "a long job" to `figure-it-out`.
- Plan 46's "stop for the day" commits the work and writes `resume.md`; nothing reads it.
- poteto-mode's `autonomous-run.md` (13 lines), `pause-safely.md` (10) and `session-pickup.md` (11) are only in the pstack plugin. They name Cursor's `/loop`, a "watcher subagent", `AskQuestion`, `/tmp/<slug>-resume.md`, `agent-transcripts/` and cloud-agent URLs.


## How 
- Copy the three playbooks line for line from pstack 0.15.36 and change only what the spec's rules 2 to 4 list (ADR 0021).
- `principle-use-helpers-on-purpose` where a playbook starts a helper, and `principle-maker-never-has-the-last-word` at the final check before the Job PR, in brackets at the end of the sentence.
- A Check compares each playbook with pstack 0.15.36 line by line and allows only the listed changes.
- Must-have 8 of the plan.

### How out of scope
- A new tool for waking. Claude Code's `/loop` and a background command are enough.



## Context
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] What happens when a fix keeps failing?: https://github.com/rosscarmen71/cross-stack/issues/49
- [map] Plan: /cross-mode: everyday jobs: https://github.com/rosscarmen71/cross-stack/issues/96
- [auto-yes] 🟡 Waking → Claude Code's `/loop` in dynamic mode, plus a background command for an event; the chat says once that it must stay open.
- [auto-yes] The grant and "don't stop" come back word for word, with merging added to what still needs the user.
- [auto-yes] "Carry on" with several notes lists them and asks; with none, reads this project's chats and `cross/job-*` branches.



## Other Specs
- `plan/plan-47/task-1-demos/01-alone-pause-pickup.spec.md`
- `plan/plan-47/demos/01-long-jobs-that-change-the-project.spec.md` rules 2 to 5 and 9
- `plan/plan-47/demos/02-long-jobs-that-look-keep-or-clean.spec.md` rules 2, 4 and 5
