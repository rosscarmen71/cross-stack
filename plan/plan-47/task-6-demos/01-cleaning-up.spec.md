# Spec: Cleaning up old working copies

What Task 47.6 writes, and what a live run must show. Every behavior, rule and example is a requirement. "pstack" means pstack 0.15.36's poteto-mode.

## Behaviors

- **Given** this Task is built, **when** the scripted user types `/cross-mode clean up old worktrees` in the throwaway copy, **then** the chat records `df -h /`, runs `scripts/worktree-audit.sh`, and asks which chats are still in use before removing anything.
- **Given** the audit, **when** a worktree is merged or abandoned, clean, with no open PR, no unfinished plan and no chat in the last 4 days, **then** it is removed with `git worktree remove`, and its branch still exists.
- **Given** a worktree with unsaved changes, **when** the chat reaches it, **then** it shows the changes and asks, and on "keep" it stays with every file unchanged.
- **Given** the run ends, **when** the chat writes its last message, **then** it shows free space before and after, the removed list, and one reason for each worktree kept.

## Rules

1. **`skills/cross-mode/SKILL.md`** gains one row: "Clean up old worktrees, or free up disk space" → `playbooks/worktree-cleanup.md`.
2. **`playbooks/worktree-cleanup.md`** is pstack's with these changes only:
   - step 1: "since a hand-typed `myrepo-worktrees/x` misses one that lives at `.cursor/worktrees/myrepo/x`" → "since a hand-typed `myrepo-worktrees/x` misses one that lives at `.claude/worktrees/x` or `.cross-worktrees/x`".
   - step 2: "The pinned and active chats are the real artifact (principle-prove-it-works). Get that set from the user or sidebar and cross-check every candidate. The lever has marked `safe` a worktree the user had pinned, so the pinned set wins." → "The chats in use are the real artifact (principle-prove-it-works). Claude Code has no pinned chats, so ask the user which chats are in use and cross-check every candidate. The lever can mark `safe` a worktree a chat still uses, so the user's set wins."
   - step 3: "fan subagents out to read the transcripts" gains "(principle-use-helpers-on-purpose)"; "A pinned chat spawns arena and repro trees" → "A chat in use spawns arena and repro trees"; the subagent sentence → the adapter sentence of Task 47.1's rule 2.
   - step 4: after "Show the diff and get a decision first": "A `hold-plan` worktree is kept unless the user says the plan is dropped."
   - step 6: "`~/Library/Application Support/Cursor` (`state.vscdb.backup`, and `snapshots/roots/<root>` where a `<root>` named for a folder you opened as a workspace balloons)," is removed; "Clear only caches the user has not said to keep." → "List every cache with its size and clear them on one yes. Never clear Claude Code's own folders."
3. **`scripts/worktree-audit.sh`** is pstack's with these changes only:
   - the Origin branch of the PR lookup is removed, so it uses `gh` only;
   - the transcripts folder is `~/.claude/projects/<slug>/`, where the slug is the main worktree's path with each `/` and `.` changed to `-`, as `../../third-party/pstack/claude-code.md` Paths says, and it searches the `.jsonl` files there and in their `subagents/` folders;
   - a new bucket, `hold-plan`, comes after `hold-open-pr`: a branch named `cross/plan-<id>` or `cross/plan-<id>-…` whose `plan/plan-<id>.md` in the main worktree has a status other than `done` or `discarded`;
   - the comment at the top names `.claude/worktrees/` and `.cross-worktrees/` as where this stack's worktrees live.
   It still never deletes or writes anything.
4. **`README.md`** L230 becomes "`/cross-mode` also does long jobs: working alone until done, pausing and picking up, looking after a PR, improving one number, finding a cause, matching a picture, testing and writing skills, running a big project, working through a list of jobs, and cleaning up old working copies. Every job that changes your project still ends in PRs that only you merge."
5. **`docs/skill-catalogue.md`**'s `cross-mode` row gains, before "Never writes plans.": "Also does long jobs, such as working alone overnight, looking after a PR, improving one number, running a big project or a list of jobs, and cleaning up old worktrees."
6. **`ADAPTED.md`** gains rows for `worktree-cleanup.md` and `scripts/worktree-audit.sh`, with rules 2 and 3 summarised.
7. **Lines no rule here touches stay word for word.**

## Examples

| Input | Expected output |
|---|---|
| `worktree-audit.sh` on the fixture | one row per worktree, buckets `safe`, `hold-wip`, `hold-open-pr`, `hold-plan`, `verify-recent-chat` and `review` each once |
| `git branch --list` after the run | every branch that existed before |
| `grep -n "origin pr\|\.cursor\|Cursor" skills/cross-mode/scripts/worktree-audit.sh skills/cross-mode/playbooks/worktree-cleanup.md` | nothing |

## Not shown in the demo

- Simulators: the fixture has none, so step 6 is shown only as its text.
