# Spec: Working alone, pausing and picking up

What Task 47.1 writes, and what a live run must show. Every behavior, rule and example is a requirement. "pstack" means pstack 0.15.36's poteto-mode, at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/skills/poteto-mode/`.

## Behaviors

- **Given** this Task is built, **when** the scripted user types `/cross-mode make every test pass. going to bed, don't stop` in `recipe-box`, **then** the first message names the Exit Condition as a command and its expected result, says it will keep going, and says the chat and the computer must stay open.
- **Given** that run, **when** it hits a reversible choice no experiment can settle (such as how long the upload limit should be), **then** it picks a default, keeps going, and the last message names the choice and what the user could say instead, with no reply word to type back.
- **Given** that run, **when** it finds the broken `seed.sh` on the way, **then** that fix is its own Job PR, and the main Job PR does not contain it.
- **Given** that run, **when** the Exit Condition holds, **then** it runs `playbooks/opening-a-pr.md` once, and the last message has the table of tries, both PRs, and "Measured".
- **Given** a bug fix at its third step, **when** the scripted user says "stop for now", **then** every helper it started is stopped, one `wip:` commit is on the Job Branch, `git ls-remote origin` shows no new branch, no PR exists, and `resume.md` in the scratch folder has the sections of rule 3.
- **Given** that Resume Note, **when** the scripted user types `/cross-mode carry on` in a new chat, **then** the chat reads the note first, names the resume point, re-runs nothing the note marks as proven except one check of the real thing, and finishes with a Job PR.

## Rules

1. **`skills/cross-mode/SKILL.md`** changes only here:
   - `## Where Each Request Goes` gains three rows: "Work alone until it's done ("don't stop", "going to bed", "until X")" → `playbooks/autonomous-run.md`, one Job PR when the Exit Condition holds; "Stop for now" → `playbooks/pause-safely.md`, no push and no PR; "Carry on, or take over earlier work" → `playbooks/session-pickup.md`.
   - The last row "large or cross-cutting work, a long job, or anything else" loses "a long job", and the short bullet from plan 46's demo 02 rule 7 loses its sentence saying the long jobs go to `figure-it-out` "until it is built".
   - `## Start` gains, after the first-message rule: "A job that will run while the user is away says once, at its start, that the chat and the computer must stay open, and that "carry on" picks it up if they close."
   - `## Working Rules`: the asking-the-user bullet regains pstack's sentences from "Under a full-autonomy grant" to "Gates the operator named and the Always-pause list in Autonomy still need the operator", word for word, with ", and so does merging, which is always the user's" added before the final period.
   - `## Autonomy` regains pstack's line `**Session overrides:** "Don't stop" / "going to bed" / "run until done" / "be fully autonomous" → keep going.` word for word, after "Always pause".
   - Plan 46's "stop for the day" rule gains "as `playbooks/pause-safely.md` says".
2. **`playbooks/autonomous-run.md`** is pstack's `autonomous-run.md` with these changes only:
   - after the bold first line: "Say once that the chat and the computer must stay open, and that "carry on" picks the job up if they close."
   - step 1 gains: "Write it to `exit.md` in the job's scratch folder and in your first message. This is the Exit Condition."
   - step 2: "using Cursor's `/loop` command (a built-in, not a pstack skill)" → "using Claude Code's `/loop` in dynamic mode"; "a watcher subagent that wakes you on the event" → "a background command that exits on the event (`tools/pr-watch wait --jobs` for a PR, any other command run in the background), which wakes you"; "Pick each subagent's reasoning level and fast or standard speed for the job, per the Subagents section." → "Pick each helper's model and effort for the job, per the Subagents section of `../../third-party/pstack/claude-code.md`."
   - step 3: "commits if it advanced" → "commits on the Job Branch if it advanced".
   - step 4: "via poteto-mode" → "via /cross-mode"; "Put out-of-band fixes in their own PR." → "Put out-of-band fixes in their own Job PR, as a Found-On-The-Way Bug."; "or use `AskQuestion`" → "or ask the user"; "or a real dead end" → "or a real dead end, right away, while the rest goes on".
   - a new step 7: "When the Exit Condition holds, a fresh `cross-judge-chef` checks it on the real thing (principle-maker-never-has-the-last-word), then run `playbooks/opening-a-pr.md`."
   - The **Reply** line gains ", and the Job PRs".
3. **`playbooks/pause-safely.md`** is pstack's `pause-safely.md` with these changes only:
   - step 1: "cancel any nested subagents" → "stop every helper you started".
   - step 3: "on the current branch" → "on the Job Branch, in its worktree. A job that only looks has nothing to commit".
   - step 4: "For the compaction trigger write it to a file like `/tmp/<slug>-resume.md`." → "Write it as the Resume Note, `resume.md` in the job's scratch folder, for every pause."
4. **`playbooks/session-pickup.md`** is pstack's `session-pickup.md` with these changes only:
   - step 1's first sentence: "Locate the prior trail." is followed by "First the Resume Notes, `.cross-worktrees/scratch-*/resume.md`, newest first: with one, use it; with several, list them (job, step it stopped at, when) and ask which." Then "A local transcript under the active workspace's `agent-transcripts/` directory (the system prompt names the path. Do not glob across `~/.cursor/projects/*/`, …)" → "A transcript in `~/.claude/projects/<slug>/`, as `../../third-party/pstack/claude-code.md` Paths says (never another project's folder)"; "a cloud-agent URL" is removed; "a pushed branch" → "a `cross/job-*` branch".
   - step 1's subagent sentence → the adapter sentence of rule 2.
   - step 4: "Route the remaining work to the matching playbook" → "Route the remaining work to the matching row of `../SKILL.md`'s `## Where Each Request Goes`".
5. **`ADAPTED.md`** gains one row per playbook, from `skills/poteto-mode/playbooks/<file>` to `skills/cross-mode/playbooks/<file>`, used by "/cross-mode", with rules 2 to 4 summarised in Notes.
6. **Lines no rule here touches stay word for word.**

## Examples

| Input | Expected output |
|---|---|
| a line-by-line comparison of each playbook with pstack's | differs only where rules 2 to 4 say |
| `grep -n "Session overrides" skills/cross-mode/SKILL.md` | one line, in `## Autonomy` |
| `grep -rn "cloud\|agent-transcripts\|AskQuestion\|/tmp/" skills/cross-mode/playbooks/{autonomous-run,pause-safely,session-pickup}.md` | nothing |
| "keep going" mid-job | no pause; the job goes on |

## Not shown in the demo

- How long a run takes, and how often `/loop` wakes it; `/loop` sizes that itself.
