# Spec: A Job PR, and a project's first tests

The full text behind `01-first-tests-pr.html`. Part A is the shared rules every PR without a plan follows (the `job-pr` part). Part B is what `/cross-verification` adds for a project's first tests. Every rule and every example is a requirement. Words in capitals (`Task PR`, `Plan PR`, `PR Review`, `Hands-on`, `Layer Snapshot`, `Run Record`, `Area`, `Coverage Map`, `Layer File`) mean what `GLOSSARY.md` and plans 32, 36, 38 and 39 say.

🟡 The look of these PRs was not approved by the user (ticket 94: "none is approved"). It was picked by the agent on the user's yes in advance, from the three options in `sketch-01-the-look.html`, and stays 🟡 until the user has looked at it.

## Behaviors

- **Given** a cross skill finished a job that changes the project, with no plan, **when** the job's fresh checker and the PR Review both said `ok`, **then** one Job PR is opened from a Job Branch into the default branch, and the chat gives its link.
- **Given** the job is unfinished, stuck or failed its checker, **when** the skill stops, **then** no PR is opened; the chat says what is wrong, what was tried and where it is stuck, with a small picture of it.
- **Given** the job changed nothing (for example every test was already at par), **when** the skill ends, **then** no branch and no PR are made, and the chat says so.
- **Given** the project has no GitHub remote or `gh` is missing or logged out, **when** the job is done, **then** the Job Branch is committed locally, the description is saved in the job's scratch folder, and the chat says the branch is ready locally and why there is no PR.
- **Given** a Job PR is open, **when** the user says "merge it" in the chat about it, **then** the chat merges it with a merge commit only if the PR is open and its last commit is the one it had when the user said it; otherwise it merges nothing, says what changed, and asks again.
- **Given** an agent started by a skill that makes Job PRs, **when** it tries to merge any PR or push to the default branch, **then** the `guard-main.py` hook refuses it.
- **Given** a project with no Checks and no tests, **when** the user runs `/cross-verification` with no plan or Sub-plan path, **then** it says in one line that it will write the project's first tests and open one PR, and starts straight away.
- **Given** the first-tests job, **when** the Behavior List is ready, **then** the chat shows it once, part by part, with each thing marked tested or not and why, says it is carrying on, and keeps going without waiting.
- **Given** the user answers that list while the job runs (such as "also test the dark mode" or "skip sharing"), **when** the chat gets it, **then** the list and the job follow it before the PR is opened.
- **Given** a thing on the Behavior List, **when** its Check is written, **then** the Check passes on the project as it is, and a throwaway copy with that thing broken on purpose makes it fail.
- **Given** a thing that is clearly broken today (a crash, an error message, lost or doubled data, or a promise the README makes that the app does not keep), **when** its Check is written, **then** the Check asserts what should happen and stays red, and the bug is the first line of `## Bad news`. The bug is not fixed.
- **Given** a thing that only looks odd (it may be on purpose), **when** its Check is written, **then** the Check asserts how it works today, and a line in `## Choices made for you` says so.
- **Given** the first tests are merged, **when** the user says "show me my tests", **then** the Layer View (plan 39) opens with every part of the PR's table.

## Rules

### Part A · Every Job PR (the `job-pr` part)

1. **Who.** Only a cross skill opens a Job PR (ADR 0042), and only at a step of its own `SKILL.md` that says so. Each skill's `SKILL.md` has a short section "Its Job PR" with only: when it opens one, its title's `type` and `scope`, and what its parts hold that is special. Everything else is in `skills/job-pr/SKILL.md`, which every such step reads.
2. **Only finished work.** Unfinished, stuck or failed work gets no PR (ticket 70, "The same for all of these PRs").
3. **Only what was asked.** A Job Branch starts from the latest default branch on GitHub (`git fetch origin`, then `origin/<default branch>`, found with `git symbolic-ref refs/remotes/origin/HEAD`), in its own worktree `.cross-worktrees/<branch with every "/" replaced by "-">`. Without a remote it starts from the local default branch, and the chat says so. The user's folder is never switched, pulled, reset or committed in, and nothing from it reaches the branch unless the job made it.
4. **The Job Branch name** is `cross/job-<skill>-<yyyy-mm-dd>-<slug>`: `<skill>` is the skill's name without `cross-` (`verification`, `mode`, `map`), `<slug>` 1 to 4 plain words joined by `-`, and `-2`, `-3` added if the name is taken. Example: `cross/job-verification-2026-12-09-first-tests`.
5. **Title.** `<type>(<scope>): <subject>`, as plan 36's rule 8 but with no plan or Task id: `type` is `feat`, `fix`, `refactor`, `docs`, `test` or `chore`; `scope` is the part of the project; `subject` is plain words with no file or function names; at most 72 characters.
6. **Description.** Plan 36's nine Task PR parts, in the same order and with the same rules (every part open, never inside `<details>`, a part with nothing to say left out): `## Bad news`, `## Why`, `## What you'll see`, `## What changed`, `## Try it`, `## Risk`, `## Tests`, `## Not included`, `## Choices made for you`. Only three things differ:
   - `## Why` quotes the user's request in their own words, as `You asked: "<words>".` (shortened with `…` if over one line), since there is no Sub-plan.
   - `## Tests` holds the job's checker's findings in plain words (rule 9) and, when the project's layer leaves a Run Record, the `Layer Snapshot` that plan 39's `show-layer --snapshot` prints, compared with the default branch. It never repeats a line of `## What changed`.
   - The last line is `<sub>Opened by /<skill>, with no plan. Only you can merge it.</sub>`.
   Plan 38's first lines (`> **Merge … first.**`, `> **Being updated** …`) and its `## Changed since it was opened` part apply as they do to a Task PR.
7. **Before and after** follow plan 36's rule 13: screenshots when there is a screen, two quoted blocks of a real run's output for a skill or a command, and one line saying nothing changes for the user plus what got simpler when nothing does.
8. **The PR Review.** Before the PR is opened, and after every change to its description or code, a fresh `cross-judge-chef` reviews it as plan 36's "Reviewing A PR" says, with the user's request (word for word) and the Behavior List or job notes in place of the Sub-plan and demos. It replies `ok` or `send back` with each never-OK rule broken (plan 36's rule 10). The verdict is saved in the job's scratch folder `.cross-worktrees/scratch-<branch>/pr-review.md`, never committed. Each send-back is fixed and reviewed again, with no limit on tries (ADR 0033); the chat tells the user only at a real dead end.
9. **The job's checker.** Before the PR Review, a fresh agent that did not do the job checks it, as `principle-maker-never-has-the-last-word` says, and writes the plain-words findings that go into `## Tests`. A change to only wording, such as a typo, gets no checker (ticket 66).
10. **Opening.** `gh pr create --base <default branch> --head <Job Branch> --title … --body-file .cross-worktrees/scratch-<branch>/pr.md`. Never as a draft, except while plan 38's "Being updated" line is on it. Updated with `gh pr edit --body-file …`.
11. **The user's yes.** Only the user merges a Job PR: on GitHub, with any button, or by saying "merge it" in the chat, under the condition in the Behaviors. A yes given before the PR exists never counts. No setting lets an agent merge one.
12. **The guard.** Plan 38's `agents/hooks/guard-main.py` is also listed in `cross-verification-chef`'s hooks, so the Verification Handler that does a job cannot merge a PR or push to the default branch. The chat pushes the Job Branch itself.
13. **Folding test code.** When a job adds the project's first Checks, it adds `<verification home>/** linguist-generated` to `.gitattributes` at the project root if missing, never changing another line, as plan 36's rule 20 does. The PR still says in words what every test checks.
14. **Without a remote or `gh`:** as in the Behaviors. Nothing is pushed.
15. **What happens after it opens** (merges, comments, closing, cleaning up) is `03-after-a-job-pr-opens.spec.md`.

### Part B · A project's first tests (`/cross-verification`, its Job PR)

16. **When.** `/cross-verification` given no plan or Sub-plan path works without a plan (`playbooks/without-a-plan.md`). In a project with no Verification Layer and no tests, the job is **first tests**. In a project with tests, it is **better tests** (`02-better-tests-pr.spec.md`). One broken test is not its job: it says so in one line, changes nothing, and offers `/cross-mode` (yes/no).
17. **Who does the work.** The chat starts one `cross-verification-chef` in the Job Branch's worktree with the brief "without a plan: first tests", so its hook keeps it to the Verification Layer and it never changes the app. The chat shows the Behavior List, starts the checker and the PR Review, pushes and opens the PR.
18. **The Behavior List.** Everything a person can do or see with the project, found from its README, its screens or commands, and its code's entry points, grouped by `Area` (following the project's Design if there is one), one plain line each, each marked `tested` or `not tested` with a reason. Not tested only for: a paid or outside service a test would really use, a thing only a person can judge (such as how a page looks), or something that cannot run on this computer. Kept in the scratch folder, never committed. It stands in for a plan's approved items.
19. **The Checks** follow plans 32 and 34: one Check that uses the app as a person would per thing on the list, the detailed cases through a piece's outside, strict (a crash, a skip or a Check that could not run is never a pass), in the project's own test framework or, if it has none, the one most used for its language, with one line in `## Choices made for you`. They are filed as one set: one Coverage Map per Area and one Layer File, each Check labelled `cross-verification · <yyyy-mm-dd>`, and each Area's history gets an `added` row whose `Why` is `first tests · <Job Branch>`. The layer leaves a Run Record on every run (plan 39).
20. **Proof by breaking.** Every Check passes on the project as it is, except a Check of a clear bug (Behaviors). For every thing on the list, the handler breaks that thing on purpose in a throwaway copy outside the worktree and runs its Checks; at least one must fail and say what it expected. A Check that misses its break is made stronger until it catches it. The count goes in `## Tests`: "All 24 noticed".
21. **Its parts.** Title `test(<scope>): first tests for <the parts, in plain words>`. `## Bad news`: every clear bug found, each with the name of its red test. `## What you'll see`: a before and after table of the number of tests, what happens when something breaks, and what "show me my tests" shows. `## What changed`: one table row per Area, listing each thing tested with ✓ or ✗, plus the count of walk-through Checks. `## Try it`: the command that runs every test, with the result to expect, and "show me my tests". `## Risk`: which files it adds, and that no app code changed. `## Tests`: the proof by breaking, the checker's findings, and the Layer Snapshot. `## Not included`: every `not tested` thing with its reason, and the bugs it did not fix. `## Choices made for you`: the framework, odd behaviors tested as they work today, and any number picked (such as a time limit) with what it measured.

## Examples

| Situation | What happens |
|---|---|
| `recipe-box`, a small web app with no tests; two recipes that both need eggs show eggs twice on the shopping list | PR #12 as in the demo: 24 tests in 4 parts, 23 pass, 1 stays red for the egg bug, which is first under `## Bad news` |
| The same app, but the user says "skip sharing" while the job runs | Sharing is `not tested` with "you asked to skip it", and the PR has 3 parts |
| A command-line tool with no screen | `## What you'll see` uses two quoted blocks of `pytest` output instead of screenshots, and the walk-throughs run the commands as a person would |
| The project's GitHub remote is missing | No push and no PR; the chat says `cross/job-verification-2026-12-09-first-tests is ready locally: this project has no GitHub remote` |
| The handler's first description says "fully tested" | The PR Review sends it back: rule 3, no proof. It is reworded with the break count and reviewed again before the PR opens |
| The user says "merge it" while the PR is open and unchanged | The chat merges it with a merge commit |
| The user says "merge it when it's ready" before the PR exists | Nothing is merged; when the PR opens, the chat waits for a yes |
| The user asks `/cross-verification` to fix the one failing test in `test_search.py` | One line: fixing one test is `/cross-mode`'s job, and an offer to open it (yes/no). Nothing changes |
| The handler tries `gh pr merge 12` | The hook refuses it |

## Not shown in the demo

- The project, its numbers, commit hashes and its bug are made up.
- The chat messages during the job (the one-line start, the Behavior List, the offer for one broken test) are described above, not drawn.
- The PR Review and the job's checker happen before GitHub shows anything, so the page cannot show them; their verdicts stay in the scratch folder.
- GitHub's own look (the merge box, the folded-file message) is drawn to help judge the description, and is not part of this plan.
