# Spec: Clearing the leftovers

## Behaviors
- **Given** the branch before this Task, **when** the Task is done, **then** `git ls-files | grep -E '\.pyc$|__pycache__'` prints nothing and `.gitignore` is exactly two lines, `__pycache__/` and `*.pyc`.
- **Given** `bug-report.md` with bugs B1 to B7, **when** the Task is done, **then** the Task PR has a table with one row per bug: its name, `fixed` with a file and line, or `open` with an issue link; and every `open` issue exists, is labelled `old problem`, and quotes the bug's section.
- **Given** the two 0013 records, **when** the Task is done, **then** the newer one has the next free number, and `grep -rn "<old file name>"` over the repo, `.git` and `plan/plan-*/evidence/` aside, prints nothing.
- **Given** the fixture folder `test/fixtures/plan-48/home/.claude/skills/` with a broken link into the repo, a working link into the repo, a broken link to `/tmp/elsewhere` and a real folder, **when** the README's prune loop runs with `HOME` set to the fixture, **then** only the broken link into the repo is gone.
- **Given** the README after this Task, **when** a reader searches it for `TODO.md`, **then** there is no match, and the Status still asks for the review of `merge.md` as it does today.

## Rules
1. Only the two `.gitignore` lines are added; no other ignore rule.
2. No bug is called fixed without a named line of today's code.
3. The renumbered record's text is unchanged apart from its number.
4. The prune loop never removes a real folder, a working link, or a link whose target is outside this repo.
5. `claude-code.md` L20 becomes "`poteto-agent` | `cross-mode-chef`, installed from this stack's `agents/`." and no other line of the file changes.
6. No file in `plan/` is deleted; one with the status `discarded` is asked about first.

## Examples
| Input | Expected output |
|-------|-----------------|
| `git ls-files plan/plan-22/run/__pycache__` | nothing |
| bug B1 | `fixed`, `skills/cross-execute/playbooks/new-branch.md` L19 (or its line at build time) |
| bug B7 | `fixed`, `agents/hooks/guard-verification-layer.py` L247 (or its line at build time) |
| prune loop on the fixture | 3 of 4 entries left |

## Not shown in the demo
n/a
