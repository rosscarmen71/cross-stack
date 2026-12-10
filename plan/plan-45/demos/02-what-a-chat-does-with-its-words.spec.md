# Spec: What a /cross-map chat does with its words at the end

The full text behind `02-what-a-chat-does-with-its-words.html`: every path a map chat's new glossary words and decision records can take when the chat ends, 9 paths, one behavior each, copied word for word from the tree. Made with the decision-tree playbook. What the Map PR then looks like is `01-the-map-pr.spec.md`; what happens after it opens is plan 43's `03-after-a-job-pr-opens.spec.md` plus the rules below.

🟡 Picked by the agent on the user's yes in advance.

## Behaviors

- **Given** a /cross-map chat with new words or records, **when** the user says no to all of them, **then** nothing is written, and no branch, commit, push or PR is made.
- **Given** a plan ticket's chat, **when** the user says yes to new words or records, **then** they wait in the plan's New Words And Decisions, and the Map PR is untouched.
- **Given** a map chat in a folder that is not a git repository, **when** the user says yes to new words or records, **then** they are written to the folder, as today, and nothing is committed.
- **Given** a git project with no GitHub remote, or gh missing or logged out, **when** the user says yes to new words or records, **then** they are committed on a local Job Branch made from the local main, nothing is pushed, no PR is opened, and the chat names the branch and why.
- **Given** the map has an open Map PR whose worktree is free, **when** the user says yes to new words or records, **then** they are added as one commit, the description gains their rows and one Changed since it was opened line, the PR Review says ok, and the branch is pushed.
- **Given** the map has an open Map PR whose worktree another chat is using, **when** the user says yes to new words or records, **then** the chat waits 10 seconds and tries again until the worktree is free, then adds them as when it is free.
- **Given** the map's last Map PR was closed without merging and the user has not said keep or drop, **when** the user says yes to new words or records, **then** the chat first asks keep it for later or drop it, deletes nothing before the answer, and then goes on as for a kept PR or for none.
- **Given** the map's last Map PR was closed and kept for later, **when** the user says yes to new words or records, **then** the chat reopens it, says so in one line, and adds them to it as one commit.
- **Given** the map has no open or kept Map PR, because there never was one or the last was merged, **when** the user says yes to new words or records, **then** a new Job Branch is made from GitHub's main, they are committed on it, the PR Review says ok, and a new Map PR is opened.

## Rules

1. **Where the yes comes from.** The question is `domain-modeling`'s end-of-session "all, none or some", unchanged. Every `/cross-map` chat asks it: charting, grill, prototype and errand chats. A plan ticket's chat follows `/cross-plan`, whose words wait in the plan.
2. **When.** After the yes and before the ticket's answer is posted, so the answer's `**Files:**` line can link the PR and each file at the commit.
3. **Finding the map's PR** is `01-the-map-pr.spec.md` rule 1, after `git fetch origin`. "Kept for later" and "not answered" come from `<git common dir>/cross/job-pr-events.md` (plan 43's log), where the answer to job-pr's keep-or-drop question is recorded.
4. **The worktree** is `.cross-worktrees/<branch with every "/" replaced by "-">`. It is made right before the entries are written and removed right after the push. Before it is made, the local branch is moved to GitHub's tip with `git branch -f <branch> origin/<branch>`, only when the local branch has no commit GitHub lacks; otherwise the chat names those commits and adds nothing until the user says what to do. "In use" means `git worktree add` fails because the branch is checked out elsewhere.
5. **Writing.** Entries are written in the worktree exactly as `domain-modeling` and its formats say, with record numbers as `01-the-map-pr.spec.md` rule 7 says. The user's folder is never switched, pulled, reset or written in.
6. **After the push**, the chat says in one line how many records and words it added, with the PR's link, and runs `tools/pr-watch wait --jobs` in the background as job-pr says.
7. **Without GitHub**, nothing is pushed and nothing waits for a merge: the user merges the local branch themselves.

## Examples

| Situation | Path |
|---|---|
| A grill chat on "Map: Recipe sharing" settles one record; the user says "all"; the map has no Map PR | 9: PR #7 opens |
| The next chat settles two words; the user says "only some: Copy" | 5: one commit on #7 |
| Two chats on the same map end within the same 10 seconds | 5 for the first, 6 then 5 for the second |
| The user closed #7 without merging and never answered | 7: "You closed #7 (Recipe sharing). Keep it for later, or drop it?" |
| A plan ticket's chat settles "Share Link" | 2: it waits in the plan |
| The sandbox copy has no remote | 4: `cross/job-map-2026-12-09-recipe-sharing is ready locally: this project has no GitHub remote` |

## Not shown in the demo

- How the PR Review's `send back` is handled: job-pr rule 8, fixed and reviewed again with no limit on tries.
- Timing: the 10-second wait is a pick, not measured.
