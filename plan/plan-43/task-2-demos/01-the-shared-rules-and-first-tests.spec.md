# Spec: The shared rules, and a project's first tests

What Task 43.2 builds, file by file. The behavior is `../demos/01-first-tests-pr.html` and its spec (rules 1 to 14 and 16 to 21). Made with the spec playbook, because these are skill and agent files with nothing to look at beyond demo 01.

## Behaviors

- **Given** this Task is built, **when** a cross skill reaches a step that opens a PR without a plan, **then** it reads `skills/job-pr/SKILL.md` and follows it, and its own `SKILL.md` holds only its "Its Job PR" section.
- **Given** a sample web app with no tests in the practice repo, **when** the scripted user runs `/cross-verification` with no path, **then** within the run the chat says one line, shows the Behavior List, carries on, and ends with one Job PR whose title, parts and last line follow demo 01's spec, opened only after a PR Review verdict `ok` that is older than the PR.
- **Given** the same run, **when** the Job PR is inspected, **then** its branch has exactly one commit on top of `origin/main`, every changed file is under the verification home, `.gitattributes`, or the project's test-dependency file, and no app file changed.
- **Given** a broken copy of each thing on the Behavior List, **when** the layer runs on it, **then** at least one Check fails, and the PR's `## Tests` count matches.
- **Given** a project with no remote, **when** the job ends, **then** no push and no PR, and the chat names the local branch.
- **Given** `cross-verification-chef` runs `gh pr merge` or `git push origin main`, **when** the hook sees it, **then** it is refused.

## Rules

1. **`skills/job-pr/SKILL.md`** is a new part, locked (`disable-model-invocation: true`), with the work-like-a-professional line in its first 15 lines (plan 23), listed among the parts in `rules/cross-doors.md`. Its description says it is used only by the steps of cross skills that open a PR without a plan. Its sections, in order: **Goal** (one paragraph), **When** (rules 1, 2, 14 of demo 01's spec), **The Job Branch** (rules 3, 4), **Writing It** (rules 5, 6, 7, 13, pointing to plan 36's `skills/cross-execute/templates/pr.md` for the parts and the five never-OK rules, never copying them), **Checking It** (rules 8, 9), **Opening It** (rule 10), **Your Yes** (rules 11, 12), and **After It Opens**, which this Task leaves as one line pointing to Task 43.4's section. It is at most 120 lines.
2. **`skills/job-pr/templates/job-pr.md`** holds the Job PR's title form and one fenced Markdown block of the description, with the three differences of demo 01's rule 6, and one filled example: demo 01's PR.
3. **`skills/cross-verification/SKILL.md`** changes only: the `description` gains "Without a plan, it writes a project's first tests or brings its tests up to par, each as one PR."; the Input's "Required:" line becomes "Optional:", followed by one line: "With no plan or Sub-plan path, follow `./playbooks/without-a-plan.md` instead of steps 2 to 7."; and a new last section before Principles, `## Its Job PR`, of at most 8 lines: when it opens one (first tests, better tests, a move), the title forms of demo 01's rule 21 and demo 02's rule 5, and where each part's content comes from.
4. **`skills/cross-verification/playbooks/without-a-plan.md`** is new. Its sections: **Which Job** (rule 16 of demo 01: first tests, better tests, or one broken test), **First Tests** (rules 17 to 21 of demo 01, as numbered steps: one-line start; branch and worktree; start the handler for the Behavior List; show it and resume the handler; write the Checks; prove by breaking; the judge of step 6.3 with the Behavior List and the break results in place of the plan; the plain-words findings; write the description; PR Review; push; open), and **Better Tests**, which this Task leaves as one line pointing to Task 43.3.
5. **The judge** (`/cross-verification` step 6.3) gets, without a plan, the Behavior List, the break results and the layer, and returns for each thing `covered` or `uncovered`, for each Check `passes and caught its break`, `passes but missed its break`, or `fails` (expected only for a clear bug named in the list), any Check that passes without really looking, and the plain-words findings for `## Tests`. This is written in `without-a-plan.md`, not in steps 6 of the plan path.
6. **`agents/cross-verification-chef/AGENT.md`** gains one bullet, **Without a plan**: run `/cross-verification` as `without-a-plan.md` says for the job in the brief, in the Job Branch's worktree; return the Behavior List after its first step and wait to be resumed; commit everything the job made, except the Evidence, as one commit with the PR's title; never push. Its `hooks` gain plan 38's `guard-main.py`, after the existing hook.
7. **`agents/hooks/guard-main.py`** (plan 38) accepts `cross-verification-chef` as a fourth agent name, with the same table of refused commands.
8. **`agents/cross-judge-chef/AGENT.md`**'s "Reviewing A PR" (plan 36) gains one line: for a Job PR, the brief holds the user's request word for word and the Behavior List or job notes in place of the Sub-plan, plan and demos.
9. **Guides.** `docs/skill-catalogue.md`: the `cross-verification` row says it also works without a plan, and a row for `job-pr` among the parts. `docs/picking-a-skill.md`: the `/cross-verification` row gains "You want first tests for a project, or better ones, as a PR". `README.md`: the `/cross-verification` row's "Nothing; `/cross-execute` runs it" gains "or type it in a project for its first or better tests", and the skills tree gains `job-pr/`. No other line of these files changes.
10. **Lines no rule here touches stay word for word** in every changed file.

## Examples

| Input | Expected output |
|---|---|
| `grep -n "Its Job PR" skills/cross-verification/SKILL.md` | one heading, followed by at most 8 lines |
| `wc -l skills/job-pr/SKILL.md` | 120 or fewer |
| `grep -c "job-pr" rules/cross-doors.md` | at least 1, in the parts list |
| The practice run's PR on GitHub | matches demo 01's parts, in order, with no part inside `<details>` and the last line `<sub>Opened by /cross-verification, with no plan. Only you can merge it.</sub>` |
| `git diff --name-only origin/main...cross/job-verification-<date>-first-tests` in the practice repo | only files under `tests/`, `.gitattributes` and `requirements-dev.txt` |

## Not shown in the demo

n/a
