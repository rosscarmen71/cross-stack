# Spec: /cross-map, today and after

The full text behind `03-today-and-after.slides.html`: each change to `/cross-map`, today next to after, and the hook's full table. Made with the slides playbook. Every behavior, rule and table row is a requirement.

## Behaviors

- **Given** a `/cross-map` research ticket, once research is switched on, **when** `/cross-research` returns its report, **then** the report text, unchanged, is posted in the ticket under `## Research findings` (split into `Part 1 of N` comments when it is over 65,536 characters, cut only between words), then the answer comment with the facts and a link to the first part; no file is saved and no branch is made.
- **Given** a local map, **when** research returns, **then** the same text is appended to the ticket file.
- **Given** an errand whose fact the agent found itself and a decision waits on, **when** the agent has done the work, **then** a fresh read-only `Explore` agent re-checks the fact, given only the fact and where to see it, before the errand is done.
- **Given** the re-check finds something different, **when** it returns, **then** the errand is not done, the user is shown both results, and the agent looks again.
- **Given** an errand fact the user brought back from their checklist, **when** they say it is done, **then** it is not re-checked.
- **Given** any chat, with or without a plan, **when** `domain-modeling` is about to save a word or record, **then** it first reads the words and records waiting in every open Map PR of the project, and asks the user when one defines the term differently or clashes.
- **Given** a plan ticket on a map that has an open Map PR, **when** the plan is written, **then** its `context` gets `- [order] The map's decisions wait in [<PR title>](<link>); merge it before building this plan.`
- **Given** the user typed `/wayfinder`, **when** the plan is built, **then** no skill starts.

## Rules

1. **Hook table.** `agents/hooks/guard-cross-map.py` gives exactly these answers (exit 0 allowed, exit 2 refused). Paths are relative to the project root; `<map branch>` is any branch matching `cross/job-map-[^\s*?\[]+`.

   | Command or write | Answer |
   |---|---|
   | Write `GLOSSARY.md`, `GLOSSARY-MAP.md`, `docs/adr/…`, `maps/…`, `plan/…`, `research/…`, `prototypes/…`, in the folder or in a worktree under `.cross-worktrees/` | allowed |
   | Write `.git/info/exclude` | allowed |
   | Write `<git common dir>/cross/job-pr-events.md` | allowed |
   | Write `.cross-worktrees/scratch-<map branch with / → ->/…` | allowed |
   | `git commit` (any form, with `-C` or `cd`) on a `<map branch>` or `prototype/…` | allowed |
   | `git push origin <map branch>`, `git push origin prototype/x`, `git push origin HEAD:refs/heads/<map branch>` | allowed |
   | `git push origin --delete <map branch>` | allowed |
   | `git merge origin/<default>` (with `--no-edit` or `-m <msg>`) while on a `<map branch>`, `<default>` read from `git symbolic-ref refs/remotes/origin/HEAD` | allowed |
   | `gh pr create … --head <map branch> …` | allowed |
   | `gh pr merge <n> --merge` when `gh pr view <n> --json headRefName` starts with `cross/job-map-` | allowed |
   | `git fetch`, `git worktree add/remove`, `git branch -f/-d`, `gh pr edit/reopen/ready/comment/view/list` | allowed (not checked, as today) |
   | Write any other path in the project, such as `app/recipes.py`, `skills/x/SKILL.md`, `.cross-worktrees/cross-job-map-x/app/recipes.py`, `.git/config` | refused |
   | `git commit` on `main`, `research/…`, `cross/plan-…`, `cross/job-verification-…`, a detached HEAD or an unknown folder | refused |
   | `git push` with no refspec, to `main`, `research/…`, `cross/plan-…`, with `-f`, `--force*`, `--all`, `--mirror`, `--tags`, or a refspec starting `+` or `:` | refused |
   | `git push origin --delete` of anything but a `<map branch>` | refused |
   | `git merge` of anything but `origin/<default>`, or on a branch that is not a `<map branch>`; `rebase`, `cherry-pick`, `revert`, `am`, `pull`, `apply`, `restore`, `reset` | refused |
   | `gh pr create`/`new` without `--head <map branch>` | refused |
   | `gh pr merge` with no number, of a PR whose head is not a `<map branch>`, when `gh` cannot answer, or with `--squash`, `--rebase`, `--admin` or `--auto` | refused |

2. **Messages.** A refused git or `gh` command names the rule: "cross-map commits only to its map's PR (cross/job-map-…) and to prototype/… branches." A refused write keeps today's message, with the new allowed paths added to its list.
3. **`wayfinder`.** After the build, `skills/third-party/matt_pocock/wayfinder/` and `~/.claude/skills/wayfinder` do not exist, `rules/cross-doors.md` does not name it, and `skills/third-party/matt_pocock/THIRD_PARTY_LICENSE.md` is unchanged. `docs/skill-catalogue.md`'s `cross-map` row ends "Adapted from [Matt Pocock's Wayfinder](https://github.com/mattpocock/skills)."
4. **Principle names.** `playbooks/errand.md` step 4 and `playbooks/map-pr.md`'s checking step end with `(principle-maker-never-has-the-last-word)`.

## Examples

| Input | Expected output |
|-------|-----------------|
| `echo x > app/recipes.py` | exit 2 |
| `git -C .cross-worktrees/cross-job-map-2026-12-09-recipe-sharing commit -m 'docs(map): Grill: Who can see a shared recipe?'` | exit 0 |
| `git commit -m x` on `research/recipe-sharing-share-links` | exit 2, the message names `cross/job-map-…` |
| `git push origin research/x` | exit 2 |
| `git push origin --delete cross/job-map-2026-12-09-recipe-sharing` | exit 0 |
| `git push origin --delete prototype/x` | exit 2 |
| `gh pr create --base main --head cross/job-map-2026-12-09-recipe-sharing --title t --body-file f` | exit 0 |
| `gh pr create --fill` | exit 2 |
| `gh pr merge 7 --merge` (#7 is a Map PR) | exit 0 |
| `gh pr merge 12 --merge` (#12 is `cross/job-verification-…`) | exit 2 |
| `git merge origin/main --no-edit` on `cross/job-map-…` | exit 0 |
| `git merge origin/main` on `main` | exit 2 |
| `ls ~/.claude/skills/wayfinder` | "No such file or directory" |

## Not shown in the demo

- The hook is best effort, as today: a determined command can get past it, and it does not reach agents the chat starts.
- The recipe count, map and branch names are made up.
