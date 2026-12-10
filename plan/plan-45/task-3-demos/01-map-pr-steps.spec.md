# Spec: One PR for each map, file by file

What Task 45.3 builds. The behavior is `../demos/01-the-map-pr.html` (moments 1 and 2) with its spec, and `../demos/02-what-a-chat-does-with-its-words.html` with its spec. Made with the spec playbook, because these are skill files and a hook with nothing beyond those demos to look at.

## Behaviors

- **Given** a map chat in `cross-pr-sandbox` with no Map PR for "Map: Recipe sharing", **when** the user answers "all" to one new record and one new word, **then** the chat makes `cross/job-map-<date>-recipe-sharing` from `origin/main` in `.cross-worktrees/cross-job-map-<date>-recipe-sharing`, writes the two entries there, commits `docs(map): <ticket name>`, gets `ok` from the PR Review, pushes, opens the PR, removes the worktree, and only then posts the ticket's answer, whose `**Files:**` line links the PR.
- **Given** that PR is open, **when** a second chat on the same map ends with "only some", **then** the chat adds one commit to the same branch, rewrites the description from the branch's full contents, gets `ok`, pushes, and edits the PR; `gh pr list` still shows one open PR with the map's marker.
- **Given** the user's folder holds an uncommitted `docs/adr/0099-draft.md`, an edited `GLOSSARY.md` and an unpushed commit, **when** a chat adds to the Map PR, **then** none of them is in the branch, and the folder's branch, status and log are unchanged.
- **Given** a map chat, **when** it writes `app/recipes.py`, in the folder or in the worktree, **then** the hook refuses it.

## Rules

1. **`skills/cross-map/SKILL.md`** changes only: L28 becomes "**Commit only to the map's PR and to prototype branches.** Glossary entries and decision records the user says yes to go into the map's one open PR ([Its Job PR](#its-job-pr)), which only the user merges. `/cross-prototype` saves its own files on a branch of its own that is never merged. Never commit anything else. Plans stay uncommitted for the user."; and a new section `## Its Job PR`, after "When A Decision Was Wrong", of at most 8 lines: every chat that ends with words or records the user said yes to adds them to the map's one open Map PR, a Job PR titled `docs(map): <map short title>`; plan tickets excepted; read `../job-pr/SKILL.md`, then follow `playbooks/map-pr.md`.
2. **`skills/cross-map/playbooks/map-pr.md`** is new, in the playbooks' shape (`When To Use`, `Steps`, `Leaves Behind`, `Never`). Its steps: (1) after `domain-modeling`'s "all, none or some", stop if nothing was said yes to; (2) not a git repository → write to the folder as today and stop; (3) `git fetch origin` and find the map's PR (demo 01 rule 1); (4) make or reuse the branch and its worktree (demo 02 rule 4), from `origin/<default branch>` for a new one, adding `.cross-worktrees/` to `.git/info/exclude` if missing; (5) write the entries there, record numbers as demo 01 rule 7 says; (6) one commit `docs(map): <ticket name>`; (7) write `pr.md` in `.cross-worktrees/scratch-<branch with / → ->/` with demo 01 rule 5's parts, from the branch's full contents; (8) the PR Review, a fresh `cross-judge-chef`, with the map, the tickets and the user's yes in place of a plan, until it says `ok` (`principle-maker-never-has-the-last-word`); (9) push, then `gh pr create … --head <branch>` for a new one or `gh pr edit --body-file` for an open one; (10) remove the worktree; (11) say in one line what was added, with the link. Without GitHub: job-pr rule 14. "After It Opens" is one line pointing to job-pr's (45.4 fills it). At most 60 lines.
3. **`skills/cross-map/playbooks/grill.md`** changes only: step 4 gains "…, then follow `map-pr.md` with what the user said yes to"; "Never" "Commit the ADR or glossary entry." becomes "Commit the ADR or glossary entry anywhere but the map's PR."
4. **`skills/cross-map/templates/ticket.md`** "The answer" changes only its `**Files:**` line: `<links to the files it made, or "none". When it added to the map's PR: [<PR title>](<PR link>), and each file at the commit>`.
5. **The hook** (`agents/hooks/guard-cross-map.py`): commits allowed on `cross/job-map-…` as well as `prototype/…`; pushes of explicit `cross/job-map-…` refspecs (including `HEAD:refs/heads/cross/job-map-…`); `gh pr create`/`new` only with `--head cross/job-map-…`; writes also allowed to `.git/info/exclude` and `.cross-worktrees/scratch-cross-job-map-*/…`; `GIT_RULE` becomes "cross-map commits only to its map's PR (cross/job-map-…) and to prototype/… branches."; the module docstring says so. Every other rule stays.
6. **`README.md`** L26: the third column gains ", and one PR for each map with its decisions and new words, which only you merge". No other line.
7. **`docs/skill-catalogue.md`** L8: after "Never writes product code." add "Its decisions and new words go into one PR for each map, which only you merge." No other line.
8. **`docs/picking-a-skill.md`** L13: the third column gains ", and one PR for each map with its decisions and new words". No other line.
9. **Lines no rule here touches stay word for word** in every changed file.

## Examples

| Input | Expected output |
|---|---|
| `grep -n "^## Its Job PR" skills/cross-map/SKILL.md` | one heading, followed by at most 8 lines before the next heading |
| `wc -l skills/cross-map/playbooks/map-pr.md` | 60 or fewer |
| `git diff --name-only origin/main...cross/job-map-<date>-recipe-sharing` after run 1 | `GLOSSARY.md` and `docs/adr/…` files only |
| `gh pr list --state open --search "cross-map:"` after run 1's second chat | one PR |
| Hook: `gh pr create --fill` | exit 2 |
| Hook: `echo x > .cross-worktrees/scratch-cross-job-map-2026-12-09-recipe-sharing/pr.md` | exit 0 |
| Hook: `echo x > .cross-worktrees/cross-job-map-2026-12-09-recipe-sharing/app/recipes.py` | exit 2 |

## Not shown in the demo

- The PR Review's verdict file and the scratch folder, which GitHub never shows.
