# Spec: What is cleared, and what stays

## Behaviors
- **Given** the built branch, **when** `git ls-files | grep -E '\.pyc$|__pycache__'` runs, **then** it prints nothing, and a test run followed by `git status --porcelain` shows no `__pycache__` path.
- **Given** the built branch, **when** the user looks for `TODO.md` and `bug-report.md`, **then** both are gone, and the Plan PR lists bugs B1 to B7 with, for each, the commit or line that fixed it or the `old problem` issue that now tracks it.
- **Given** the built branch, **when** `ls docs/adr | cut -c1-4 | sort | uniq -d` runs, **then** it prints nothing, and every link to the renumbered record points to its new file name.
- **Given** a `~/.claude/skills/` holding a broken link into this repo, a working link into this repo, a link to somewhere else and a real folder, **when** the README's install steps run, **then** only the broken link into this repo is gone.
- **Given** the built branch, **when** a reader reads `skills/third-party/pstack/claude-code.md`'s subagent table, **then** the `poteto-agent` row names `cross-mode-chef` instead of saying the stack has none.

## Rules
1. Cleared by this plan, and only these:

   | Leftover | What happens | Why |
   |---|---|---|
   | 49 tracked `.pyc` files | removed from git; `.gitignore` gains `__pycache__/` and `*.pyc` | cache files change on every run and fill diffs |
   | `TODO.md` | deleted; README L86 and L232 pointers removed | stale ("nothing committed yet"); its one open item is already in README's Status |
   | `bug-report.md` | each bug checked, open ones become `old problem` issues, then deleted | about a discarded plan's run; B1 and B7 already fixed |
   | duplicate `docs/adr/0013-*` | the newer takes the next free number | two records cannot share a number |
   | README install | gains a loop removing broken links into this repo | removed skills leave broken links behind |
   | `claude-code.md` L20 | names `cross-mode-chef` | plan 46 added it and left this line |
   | `improve-codebase-architecture` in the parts list | moved to "Reference only" (Task 48.2) | ticket 34 |
   | stale guide lines no plan fixes | rewritten (Task 48.3) | listed in the plan's `Current Delta` |

2. Kept, and why:

   | Not touched | Why |
   |---|---|
   | old worktrees, old branches, `.cross-worktrees/`, `test/evidence/` | `/cross-mode`'s "clean up old worktrees" (plan 47) does them, and asks before anything with unsaved work |
   | anything in `~/.claude/` (the `grill_me` folder, broken links) | the user's own setup; the Plan PR tells them what to run or delete |
   | old test fixtures and deprecated or superseded decision records | history that Checks and readers rely on |
   | `plan/plan-26/your-grill_me/` | the user's copy of their old skill |
   | the pstack plugin | the user handles it |

3. No file in `plan/` is deleted. If one has the status `discarded` when this plan is built, the build asks the user first.
4. A bug is "fixed" only when the builder names the line of today's code that prevents it; otherwise it gets an issue.

## Examples
| Input | Expected output |
|-------|-----------------|
| `git ls-files agents/hooks/__pycache__` | nothing |
| `cat .gitignore` | `__pycache__/` and `*.pyc`, nothing else |
| bug B1 (plan branch checked out in the shared folder) | fixed: `skills/cross-execute/playbooks/new-branch.md` uses `git worktree add` |
| bug B3 (wait loops that never end), if no line prevents it | an issue titled "Old problem: wait loops that never end (self-matching `pgrep`)", labelled `old problem` |
| `ls ~/.claude/skills/sharpen` after the install, where it was a broken link into this repo | no such file |
| `ls ~/.claude/skills/im_not_following` after the install (a real folder) | still there |

## Not shown in the demo
n/a
