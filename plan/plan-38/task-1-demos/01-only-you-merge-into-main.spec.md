# Spec: Only you bring a plan into main

What Task 38.1 delivers: one `Mode` setting, a guard that stops every agent of the run from merging into main, the Plan PR that carries `done`, no approval question in the chat, and every plan starting from the latest main on GitHub. Rules 1 to 7 of `../demos/01-a-run-with-merges.spec.md`. Made with the spec playbook: the visible part is the chat and the PR, which the global slides draw (slides 3, 5 and 11).

## Behaviors
- **Given** `/cross-execute` step 0, **when** it shows the Run Settings, **then** the table has one row `Mode` with the default `Hands-on`, and no `Task merge approval` or `Plan merge approval` row.
- **Given** a run in either mode, **when** its final verification passes, **then** the ship entry makes one last commit on the Plan Branch that sets the plan and every merged Task to `done`, opens the Plan PR, and never merges it.
- **Given** the run's report, **when** the chat shows it, **then** it asks no approval question, and ends with "Merge the Plan PR when you are happy with it. Merging it is your yes, and marks plan `<id>` done."
- **Given** an open Plan PR, **when** the user says "merge it" in the chat and its last commit is the one it had when they said it, **then** the chat merges it with `gh pr merge <n> --merge`.
- **Given** a "merge it" said before the Plan PR existed, or a Plan PR whose last commit changed after it was said, **when** the chat would merge, **then** it merges nothing, says why, and asks again.
- **Given** an agent of the run (`cross-execute-chef`, `cross-execute-sub-chef` or `cross-runner-chef`), **when** it runs a command that would merge a PR or push to main, **then** the hook refuses it with a reason.
- **Given** the user's folder is on `my-idea` with uncommitted changes, **when** a run starts, **then** the Plan Branch is made from `origin/main` after `git fetch origin`, the folder is not switched, pulled or reset, and one line says the changes stay in the folder and are not part of this build.
- **Given** the user says "go hands-off" in the middle of a run, **when** the chat passes it on, **then** the Execution Agent holds `Hands-off` from then on, and merges for them every waiting Task PR with no open change request.

## Rules
- The `Mode` row in `agents/cross-execute-chef/AGENT.md`: "`Hands-on` | Who merges each Task PR. `Hands-on`: the user merges each Task PR; the run keeps building meanwhile. Other value: `Hands-off` (each Task PR, fix PR and small PR into the Plan Branch is merged for the user once the PR Review says `ok`). In both modes only the user merges the Plan PR, and no setting changes that (ADR 0039)."
- The hook is a new file, `agents/hooks/guard-main.py`, linked as `~/.claude/hooks/cross-guard-main.py`, named in the `hooks` of the three agents above next to their existing hook. Python 3 standard library only, like `guard-verification-layer.py`. Shell commands are checked on a best-effort basis, as that hook's header says.
- "Main" for the hook is `main`, `master`, and the branch `git symbolic-ref refs/remotes/origin/HEAD` names in the command's folder.
- The chat itself (the main agent of `/cross-execute`) has no such hook. It is the only one that merges a Plan PR, and only as rule 5 says.
- A "merge it" for the Plan PR is recorded with the PR's `headRefOid` at that moment. The chat compares it with `gh pr view <n> --json state,headRefOid` just before merging.
- The last commit before the Plan PR is `chore(<plan id>): mark plan <plan id> done`. It holds the statuses, the plan and Sub-plan files, `verdicts/` and `prs/`. It never holds the queue file or `file-scopes/`.
- Without a remote, nothing is pushed or opened: the report says the Plan Branch is ready locally and that the user merges it themselves.

## Examples
| Command run by an agent of the run | Hook |
|---|---|
| `gh pr merge 44 --merge` | refused: "Only the user merges into main (ADR 0039). Task PRs are merged by moving the Plan Branch, never with gh pr merge." |
| `gh api -X PUT repos/o/r/pulls/44/merge` | refused |
| `git push origin main` | refused |
| `git push origin HEAD:main` or `git push origin cross/plan-7:refs/heads/main` | refused |
| `git push --delete origin main` | refused |
| `git push` with no destination while the branch checked out is `main` | refused |
| `git push -u origin cross/plan-7-task-2` | allowed |
| `git -C .cross-worktrees/cross-plan-7 push origin cross/plan-7` | allowed |
| `git push origin --delete cross/plan-7-task-2` | allowed |
| `gh pr create --base main --head cross/plan-7 …` | allowed: opening is not merging |
| `gh pr ready 43 --undo`, `gh pr edit 43 --base cross/plan-7` | allowed |

| Situation | What the chat does |
|---|---|
| "merge it" about the open Plan PR #44, unchanged | merges #44 with a merge commit |
| "merge it when it's ready", said while Tasks are still building | nothing now. When #44 opens: "The Plan PR is open: #44. Merge it when you are happy with it." |
| "merge it", then main moves and the build pushes a catch-up | "#44 changed after you said merge it: it took in 2 new commits from main, and every Check passed again. Merge it now?" |
| `Plan merge approval: hands-off` asked for at step 0 | "That setting is gone: only you merge into main. Want `Mode: Hands-off`, so each Task PR is merged for you?" |

## Not shown in the demo
- Noticing merges, deleting branches and waiting plans: Task 38.2.
