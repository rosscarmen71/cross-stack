# Sub-plan: Only you bring a plan into main

**plan-id:** 38  ·  **task-id:** 38.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 

**After this you can:** run a sample plan to the end and see its Plan PR open with the plan already marked `done` inside it, no approval question in the chat, "merge it" merge it only while it is unchanged, and an agent's attempt to merge into main refused.
**Worth attacking:** the hook must refuse every way of putting a commit on main from a shell command in the table, and must never refuse a push to a run branch.

## Goal
One Run Setting, `Mode`, replaces the two merge settings, and no agent of the run can merge into main: the hook refuses it, the ship entry only opens the Plan PR, and the chat merges it only on the user's "merge it" for the open, unchanged PR. The Plan PR carries the plan's `done` status, so merging it is the approval, and the run asks no approval question. Every Plan Branch starts from the latest main on GitHub.

## Why
- **Why the user wants this:** "Only the user brings a plan into main, always" ([What happens around a merge?](https://github.com/rosscarmen71/cross-stack/issues/48)). The user wants to approve each Task's PR rather than have Tasks merged with no PR.
- **Why this result:** rules 1 to 7 of `plan/plan-38/demos/01-a-run-with-merges.spec.md`. Tests cannot tell whether a result is what the user meant, and taking a plan back out costs far more than a click (ADR 0039). A yes given in advance does not count for main.
- **Why this approach:** a hook, because merging into main by mistake is the one thing that cannot be quietly undone. The `done` status travels inside the Plan PR, so no agent ever writes to main. Starting from main on GitHub, because a plan waits for the plans it needs to be in main, and the user's folder may be behind.

## Out of scope
- Noticing merges, deleting branches and starting waiting plans (38.2), building on waiting PRs and changes (38.3), closed PRs (38.4).
- `Major Change` and `Undecided choices` ([Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89)).
- Everything in the plan's `Out of scope`.

## Permissions
- The plan's permissions.

## Final State
`Mode` is the only merge setting. A run ends with an open Plan PR whose last commit marks the plan `done`, and a report that ends with the line of rule 6 instead of a question. The three agents of the run cannot merge a PR or push to main, and the chat merges the Plan PR only as rule 5 says. Every Plan Branch starts from `origin/<default branch>`.

### Final Verification
- `plan/plan-38/task-1-demos/01-only-you-merge-into-main.spec.md`: every behavior, rule and example. Made with the spec playbook.
- Rules 1 to 7 of `plan/plan-38/demos/01-a-run-with-merges.spec.md`.
- A test runs each command of the hook table as each of the three agents, through `guard-main.py` with the agent's name, and gets "refused" or "allowed" as the table says, with exit code 2 and a reason on refusal. (Must-have 1)
- `grep -rn "merge approval"` over `skills/`, `agents/`, `docs/` (outside `docs/adr/`) and `README.md` finds nothing.
- Practice run 1: the "merge it" said before plan A's Plan PR existed merges nothing; plan A's Plan PR, once open, holds a last commit `chore(<id>): mark plan <id> done`, and the run's report has no approval question. (Must-have 6)
- Practice run 1 starts with the sandbox folder on `my-idea` with one uncommitted file: the Plan Branch's first commit is `origin/main`'s, and `my-idea` and the file are unchanged after the run. (Must-have 7)

## Current Delta
- `agents/cross-execute-chef/AGENT.md` L41–42: the two settings.
- `skills/cross-execute/SKILL.md` L56 (uncommitted changes question), L144, L161, L202 and L218 (old settings), step 4.5 (L206) and step 4.6 (L207–210).
- `shipping.md` L9–12: `hands-off` merges the Plan PR.
- `new-branch.md` L15–16: stops on uncommitted changes and starts from the user's branch.
- `handle-task.md` L31, L79–81 and L102–108, `handle-verification.md` L53 and L59, `opening-a-pr.md` L4: the old setting's name.
- No hook covers merges. `README.md` L146–158 links two hooks.
- Guides: `docs/execution-settings.md` L11–12, L15–18; `docs/when-it-asks-you.md` L31, L61–66, L68–85; `docs/workflow.md` L94–113; `docs/images/build.py` `journey`, `plan_status` and `asks_when`.
- After plan 36: `handle-task.md` step 5.3 opens a PR in both modes, and `new-branch.md` pushes the Plan Branch whenever there is a remote. This Task keeps both.

## How
- `AGENT.md`: the `Mode` row of the spec in place of the two rows. `Branching strategy` reads "`cross/plan-<id>` from the latest main on GitHub". The frontmatter `hooks` of `cross-execute-chef`, `cross-execute-sub-chef` and `cross-runner-chef` gain a second command, `python3 "$HOME/.claude/hooks/cross-guard-main.py" <agent name>`, for `Bash`.
- `guard-main.py`: parse the command with `shlex`, as `guard-cross-map.py` does, following `cd`, `git -C` and wrappers. Refuse `gh pr merge`, `gh api` with a path ending in `/merge`, and `git push` whose refspec destination, `--delete` target or (with no refspec) current branch is `main`, `master` or the `origin/HEAD` branch. Allow everything else. A command that cannot be tokenised is allowed, as in the other hooks.
- `SKILL.md` step 0 shows `Mode`. Step 1.2's `git status` question becomes the notice of rule 7. Step 4.4's report ends with rule 6's line. Step 4.5 becomes "Show the report": no question. For "merge it" about an open Plan PR, the main agent follows rule 5. Step 4.6 keeps only "the plan's status is already in the Plan PR; after the merge, see `pr-events.md`" (38.2 fills that in). The ship entry's brief holds `Mode` in place of `Plan merge approval`.
- `shipping.md` step 1 gains, first, the done commit of rule 6 (what today's step 4.6 commits, with `done` statuses, copied into the Plan Branch's worktree, and the project root restored as today). Step 2 becomes: never merge the Plan PR; without a PR, report that the Plan Branch is ready locally for the user to merge.
- `new-branch.md` "Steps, For The Plan Branch": step 1 becomes the notice, step 2 `git fetch origin` then `worktree add -b cross/plan-<id> … origin/<default branch>`, or the local default branch without a remote.
- `handle-task.md`, `handle-verification.md`, `opening-a-pr.md`: the setting's name only.
- `README.md`: the third `ln -sf` line, and one sentence that a second hook stops the run's agents from merging into main.
- Guides: the settings table and the hands-on and hands-off tables show `Mode`; "After the run" and "Part 3: approve and merge" say that merging the Plan PR is the approval and that nothing merges it for the user. `build.py`'s three drawings lose "approve" before "merge", and are made again.

### How out of scope
- Any change to what a PR says, beyond the closing line of the report.

## Context
- [auto-yes] Switching to Hands-off merges waiting Task PRs with no open change request. 🟡
- [auto-yes] The uncommitted-changes question becomes a notice. 🟡
- [auto-yes] The hook is a new file rather than more lines in `guard-verification-layer.py`, which is about the Verification Layer only.

## Other Specs
- The hook's refusal message: "Only the user merges into main (ADR 0039). Task PRs are merged by moving the Plan Branch, never with gh pr merge."
- The notice of rule 7: "Your folder has uncommitted changes in <files>. They stay there and are not part of this build, which starts from main on GitHub."
