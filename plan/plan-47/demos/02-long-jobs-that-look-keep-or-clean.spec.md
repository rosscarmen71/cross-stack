# Spec: Long jobs that look, keep or clean

The behaviors of `02-long-jobs-that-look-keep-or-clean.html`, one per path, copied word for word from its tree. Every behavior, rule and example is a requirement.

## Behaviors

- **Given** a /cross-mode job is under way, **when** the user says to stop for now, **then** it follows playbooks/pause-safely.md: it finishes or backs out of the current step, starts nothing new, commits the work as one wip: commit on the Job Branch, pushes nothing, opens no PR, and writes the Resume Note.
- **Given** the user typed /cross-mode in a later chat, **when** they say "carry on" and there is one Resume Note, **then** it follows playbooks/session-pickup.md from that note, names the resume point, checks what was claimed done on the real thing, and goes on without redoing finished work.
- **Given** the user typed /cross-mode in a later chat, **when** they say "carry on" and there are several Resume Notes, **then** it lists them newest first, each with its job and the step it stopped at, and asks which one.
- **Given** the user typed /cross-mode in a later chat, **when** they say "carry on" and there is no Resume Note, **then** it reads this project's chats in ~/.claude/projects and its cross/job-* branches, says where the last job stopped, and goes on from there through playbooks/session-pickup.md.
- **Given** the user typed /cross-mode with a long job, **when** they ask why the running app does something, such as using CPU when idle, **then** it follows playbooks/runtime-forensics.md, captures a real profile or trace, proves the mechanism on the running app, and answers with the cause, its file and line, and a picture, changing no file of the project.
- **Given** the user typed /cross-mode with a long job, **when** they hand it a saved speed recording, such as a .cpuprofile, a trace or a heap snapshot, **then** it follows playbooks/trace-forensics.md, loads it into a form it can query, and answers with the cause, its source and a picture, saying whether a second recording confirmed it, changing no file of the project.
- **Given** the user typed /cross-mode with a long job, **when** they ask whether a change to a skill makes it better, **then** it follows playbooks/eval.md, runs both versions in sealed test homes, has one judge on another model score both blind, reads every result itself, and answers with the verdict and a recommendation, changing nothing.
- **Given** the user asks /cross-mode to clean up old working copies, **when** a worktree is merged or abandoned, has no unsaved work, no open PR, no unfinished plan and no chat using it, **then** it removes it as playbooks/worktree-cleanup.md says and shows the free space before and after.
- **Given** the user asks /cross-mode to clean up old working copies, **when** a worktree has unsaved work, an open PR, an unfinished plan's branch, or a chat that used it in the last 4 days, **then** it keeps it and gives the reason, and for unsaved work shows the changes and asks before anything is removed.

## Rules

1. **Rows.** `skills/cross-mode/SKILL.md`'s `## Where Each Request Goes` gains these rows, worded for the user: stopping for now → `playbooks/pause-safely.md`; "carry on", or taking over earlier work → `playbooks/session-pickup.md`; why the running app does something → `playbooks/runtime-forensics.md`, no change and no PR; a saved speed recording → `playbooks/trace-forensics.md`, no change and no PR; whether a change to a skill makes it better → `playbooks/eval.md`, no change and no PR; cleaning up old working copies → `playbooks/worktree-cleanup.md`.
2. **Pausing is explicit only.** "Keep going", "going to bed, keep going" and "don't stop" never pause.
3. **Looking-only jobs change nothing.** Finding a cause and testing a skill leave `git status`, the branches, the worktrees and the PRs as they were. What they capture goes in `.cross-worktrees/scratch-<kind>-<yyyy-mm-dd>-<slug>/`. Each ends with one line offering the next job (a fix, or keeping the change), which starts only when the user asks.
4. **The Resume Note** is `resume.md` in the job's scratch folder: what it was for, what it was doing, what is done and proven, the current state, next steps, key files and gotchas. A job with a decision trail points to it instead of copying it.
5. **Picking up trusts the trail.** It never re-runs a finished step; it checks the claims against the real thing once, before going on.
6. **Clean-up removes only what is safe on its own.** Clean, merged and unused goes without asking. Unsaved work, an open PR, an unfinished plan's branch, and any worktree a chat touched in the last 4 days are kept, with the reason; unsaved work is shown before the user decides. Simulators and caches are listed with sizes and cleared on one yes.
7. **A picture in every answer,** as plan 46's `## Writing the reply` says: a diagram, a table or a screenshot, plus text.

## Examples

| Input | Expected output |
|---|---|
| "stop for now" mid-job | "Paused at step 3 of 5. Committed `wip: …` on `cross/job-cross-mode-…`, nothing pushed. Resume Note: `.cross-worktrees/scratch-…/resume.md`. First thing on resume: rerun the failing import test." |
| "carry on" with two notes | a two-row table (job, stopped at, when) and "Which one?" |
| "why does recipe-box use CPU when idle?" | the cause with its file and line, a flame chart or call-tree picture, "Measured: …", and "Want me to fix it?" |
| "test whether this change to `/tidy-recipes` makes it better" | per-version notes, the blind judge's scores, "Recommendation: keep it" or "don't", and nothing changed |
| "clean up old worktrees" | `df -h /` before and after, the removed list, and one reason per kept worktree |

## Not shown in the demo

- Simulators and caches, which come after the worktrees in `worktree-cleanup.md`.
- How long each job takes.
