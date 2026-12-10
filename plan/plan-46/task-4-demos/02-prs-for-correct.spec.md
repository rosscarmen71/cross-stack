# Spec: PRs for what /correct left in the folder

What Task 46.4 builds for "make PRs for what /correct did". The behavior is `../demos/01-a-day-with-cross-mode.html` (request "Make PRs for what /correct did") and the "/correct's fix" kind of `../demos/04-its-prs.html`. Made with the spec playbook, because the steps are linear and the chat and the PR are already drawn there.

## Behaviors

- **Given** the user's branch has commits GitHub doesn't have, **when** the user asks `/cross-mode` for PRs for what `/correct` did, **then** the chat lists each of those commits in one message, marked "`/correct` · PR" or "left out" with why, and starts without waiting.
- **Given** a commit that adds a guard (a structure change, a type, a lint rule, a check or a test, as `/correct` orders them) together with a row in the agent instruction file's rule table, **when** the chat sorts the commits, **then** it counts as `/correct`'s.
- **Given** a commit the chat isn't sure about, **when** it sorts them, **then** that commit is left out and named, and no PR holds it.
- **Given** two `/correct` commits, **when** the job ends, **then** there are two Job PRs, one per mistake, each from its own Job Branch started from GitHub's main.
- **Given** a `/correct` commit that doesn't apply cleanly on GitHub's main, **when** the chat moves it, **then** it makes the same guard on the new base with the smallest change, and says so under `## Choices made for you`.
- **Given** two `/correct` commits that both add a row to the same rule table, **when** their PRs are made, **then** each PR adds only its own row.
- **Given** each PR, **when** it is checked, **then** a fresh `cross-judge-chef` shows the guard failing on the code before one of the fixes `/correct` cited and passing now, and that goes in `## Tests`.
- **Given** the job is done, **when** the user looks at their folder, **then** its branch, `git status` and `git log` are unchanged: `/correct`'s commits are still there, and the report says that once the PRs are merged, main already holds them.

## Rules

1. **`skills/cross-mode/playbooks/correct-prs.md`** is new, with numbered steps: 1. list the commits on the current branch that are not on GitHub's default branch (`git fetch origin`, `git log origin/<default>..HEAD`), and sort them as the Behaviors say; 2. show the list and start; 3. for each `/correct` commit, a Job Branch from GitHub's main (`job-pr`), `git cherry-pick` of that commit, or the same guard made again with the smallest change; 4. the job's checker proves the guard again [principle-maker-never-has-the-last-word]; 5. `opening-a-pr.md`, as the "/correct's fix" kind of `## Its Job PR`; 6. the report: the PR links, what was left out and why, and that the folder is unchanged.
2. **Only what was asked.** No PR holds a commit that is not `/correct`'s, or a file from the user's folder that no `/correct` commit made (ticket 70).
3. **One PR per mistake,** so the user can refuse one and keep another (ticket 70). Each `## Why` says "This is one of <n>. **You can refuse this one and keep the others.**", and links each time the mistake happened, from `/correct`'s commit message or the rule-table row.
4. **`/correct` itself does not change.** It still makes local commits and pushes nothing (plan 22).
5. **`skills/cross-mode/SKILL.md`**'s `## Where Each Request Goes` gains a row: PRs for what `/correct` left in the folder, when the user asks → `playbooks/correct-prs.md`, one Job PR per mistake. Nothing else changes.

## Examples

| The user's branch | PRs |
|---|---|
| `a1b2c3d guard: units only through convert()`, `d4e5f6a guard: no raw SQL outside db/`, `9f8e7d6 wip: new header` | two: `chore(units): stop converting units outside convert()`, `chore(db): stop writing raw SQL outside db/`; `wip: new header` left out |
| one `/correct` commit whose test guard is under `tests/` | one: `test(...)`, its type by `../../demos/04-its-prs.spec.md` rule 1 |
| no commits GitHub doesn't have | no branch, no PR; one line saying there is nothing of `/correct`'s to turn into a PR |
| no GitHub remote | each Job Branch ready locally, and the chat says why there is no PR |

## Not shown in the demo

- The commits, hashes and mistakes are made up.
- `git cherry-pick` conflicts are described, not drawn.
