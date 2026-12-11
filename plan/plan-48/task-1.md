# Sub-plan: Clearing the leftovers

**plan-id:** 48  ·  **task-id:** 48.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 


## Goal
The repo no longer tracks Python cache files and ignores them from now on; `TODO.md` and `bug-report.md` are gone, with every bug still open moved to an `old problem` issue first; no two decision records share a number; the README install removes broken links into this repo; and `claude-code.md` names `cross-mode-chef`. The guide Check is started here with the rules this Task needs.

## Why
- **Why the user wants this:** inherited from the plan: "Leftovers that no other plan removed" (ticket 100).
- **Why this result:** each leftover misleads a reader or fills diffs: `TODO.md` says nothing is committed, `bug-report.md` describes a plan that no longer exists, two records share 0013, and removed skills leave broken links on every computer that installed the stack.
- **Why this approach:** checking each bug before deleting its file keeps anything still open (the map's rule that an old problem gets a ticket, plan 44). Going first means Tasks 48.2 and 48.3 edit the README with the `TODO.md` lines already gone.

## Out of scope
- Old worktrees, branches, `.cross-worktrees/` and `test/evidence/` (plan 47's clean-up job).
- Anything in `~/.claude/`.
- Old fixtures and the content of decision records.

## Permissions
- The plan's Permissions.


## Final State
`git ls-files` has no `.pyc`; `.gitignore` holds `__pycache__/` and `*.pyc`; `TODO.md` and `bug-report.md` are gone and the README no longer points at `TODO.md`; every bug of `bug-report.md` is named fixed (with a line) or tracked (with an issue) in the Task PR; the duplicate 0013 is renumbered with every link updated; the README install has the prune loop; `claude-code.md` L20 names `cross-mode-chef`.

### Final Verification
- `plan/plan-48/task-1-demos/01-leftovers.spec.md`: every file this Task writes or removes, and its rules 1 to 6. Made with the spec playbook.
- `plan/plan-48/demos/03-what-is-cleared.spec.md`, every behavior and rule apart from the two rows marked Task 48.2 and Task 48.3.
- Done-when 4, 5 and 6 of the plan, and the ADR rule of Done-when 1.
- Must-haves 3, 4 and 5 of the plan.


## Current Delta
- 49 tracked `.pyc` files in `agents/hooks/__pycache__/`, `plan/plan-22/run/__pycache__/`, `test/__pycache__/`, `test/helpers/__pycache__/`, `test/hooks/__pycache__/` and `test/plan_*/__pycache__/` (the last go with plan 33's move). `.gitignore` is empty.
- `TODO.md`; README L86 and L232 point to it.
- `bug-report.md`, bugs B1 to B7 (B7 "predicted"). B1 is fixed by `skills/cross-execute/playbooks/new-branch.md` L19, B7 by `agents/hooks/guard-verification-layer.py` L247; B2 to B6 are not checked.
- `docs/adr/0013-smallest-change-inside-a-module-deep-at-the-seams.md` and `docs/adr/0013-the-run-record-is-the-seam-between-a-layer-and-its-view.md`.
- README L140–143 only adds links.
- `skills/third-party/pstack/claude-code.md` L20: "`poteto-agent` | `general-purpose`. This stack has no `poteto-agent`."


## How 
- Remove the cache files with `git rm -r --cached` and write `.gitignore` with exactly the two lines.
- For each bug, read today's code for the line that prevents it; open an `old problem` issue for each that has none, with the bug's text and a link to `bug-report.md` at its last commit.
- Find the newer 0013 by `git log --diff-filter=A`, rename it to the next free number, change its own heading number if it has one, and update every link with `grep -rl`.
- The prune loop: for each link in `~/.claude/skills/` whose target starts with this repo's path and does not exist, remove the link. Written in POSIX `sh`, before the link loop, with one sentence saying what it removes and that it never touches anything else.
- Start `test/guides/test_guides.py` with the ADR, `.pyc` and `.gitignore` rules, and the prune loop's rule run against a fixture folder in `test/fixtures/plan-48/` (never against the real `~/.claude/`).
- Must-have 5 of the plan.

### How out of scope
- Running the install on the user's computer.
- Fixing any bug of `bug-report.md`: open ones only get an issue.



## Context
- [map] Plan: Old bugs and tests that can't be trusted: https://github.com/rosscarmen71/cross-stack/issues/91
- [auto-yes] 🟡 `bug-report.md` checked bug by bug, open ones to `old problem` issues, then deleted.
- [auto-yes] The prune loop removes only broken links into this repo.



## Other Specs
- `plan/plan-48/task-1-demos/01-leftovers.spec.md`
- `plan/plan-48/demos/03-what-is-cleared.spec.md`
