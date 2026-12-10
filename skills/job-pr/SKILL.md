---
name: job-pr
description: "The rules every cross skill follows when it finishes a job without a plan and opens one PR for it, a Job PR: its branch, its look, the checks before the user sees it, and who may merge it. Used only by the steps of cross skills that open a PR without a plan, never typed."
disable-model-invocation: true
---

# Job PR

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

Bundled skills live at `../<name>/SKILL.md` from this file, so put this file's absolute path in every prompt to an agent that you want to use this stack.

## Goal

Every cross skill that changes a project without a plan ends in one kind of PR, the **Job PR**, written once here. A skill reads this at its step and keeps only an "Its Job PR" section of its own: when it opens one, its title's `type` and `scope`, and what its parts hold that is special. ADR 0042 says which skills may open one. No other skill ever pushes or opens a PR.

## When

* **Only finished work.** Unfinished, stuck or failed work gets no PR. The chat says what is wrong, what was tried and where it is stuck, with a small picture of it.
* **Only a change.** A job that changed nothing makes no branch and no PR, and the chat says so.
* **Only what was asked.** A Job PR never holds a change the user did not ask for.
* **Without a remote, or with `gh` missing or logged out,** the Job Branch is committed locally, the description is saved in the scratch folder, nothing is pushed, and the chat says `<branch> is ready locally: <why there is no PR>`.

## The Job Branch

* **Name:** `cross/job-<skill>-<yyyy-mm-dd>-<slug>`. `<skill>` is the skill's name without `cross-` (`verification`, `mode`, `map`), `<slug>` is 1 to 4 plain words joined by `-`, and `-2`, `-3` are added if the name is taken. Example: `cross/job-verification-2026-12-09-first-tests`.
* **Start:** `git fetch origin`, then `git worktree add -b <branch> .cross-worktrees/<branch with every "/" replaced by "-"> origin/<default branch>`. Find the default branch with `git symbolic-ref refs/remotes/origin/HEAD`. Add `.cross-worktrees/` to `.git/info/exclude` if missing, as `../cross-execute/playbooks/new-branch.md` does. Without a remote, start from the local default branch and say so.
* **The user's folder** is never switched, pulled, reset or committed in, and nothing from it reaches the branch unless the job made it.
* **Scratch folder:** `.cross-worktrees/scratch-<branch with "/" replaced by "-">/` holds `pr.md`, `pr-review.md` and the job's own notes. It is never committed.

## Writing It

* **Title:** `<type>(<scope>): <subject>`, as `../cross-execute/templates/pr.md` says for a Task PR but with no plan or Task id. At most 72 characters, plain words, no file or function names.
* **Description:** the nine parts of a Task PR, in the order, with the rules and the five never-OK rules of `../cross-execute/templates/pr.md` (every part open, none inside `<details>`, a part with nothing to say left out). Read that file; copy none of it. Three things differ, shown in `./templates/job-pr.md`:
  * `## Why` quotes the user's request in their own words as `You asked: "<words>".`, shortened with `…` if over one line.
  * `## Tests` holds the checker's findings in plain words, and, when the project's layer leaves a Run Record, the Layer Snapshot that `show-layer --snapshot` prints compared with the default branch. It never repeats a line of `## What changed`.
  * The last line is `<sub>Opened by /<skill>, with no plan. Only you can merge it.</sub>`.
* **First lines and `## Changed since it was opened`** apply as they do to a Task PR.
* **Before and after** as `../cross-execute/templates/pr.md` says: screenshots when there is a screen, two quoted blocks of a real run's output otherwise, and one line saying nothing changes for the user plus what got simpler when nothing does.
* **Folding test code.** A job that adds a project's first Checks adds `<verification home>/** linguist-generated` to `.gitattributes` at the project root if missing, and never changes another line of it. The PR still says in words what every test checks.

## Checking It

1. **The job's checker.** A fresh agent that did not do the job checks it (`principle-maker-never-has-the-last-word`) and writes the plain-words findings for `## Tests`. A change to only wording, such as a typo, gets no checker.
2. **The PR Review.** Before the PR opens, and after every change to its description or code, a fresh `cross-judge-chef` reviews the description as "Reviewing A PR" in `../../agents/cross-judge-chef/AGENT.md` says, with the user's request word for word and the job's notes (for example a Behavior List) in place of the Sub-plan and demos. Its verdict goes to `pr-review.md` in the scratch folder. Fix each send-back and review again, with no limit on tries (ADR 0033). Tell the user only at a real dead end.

## Opening It

The chat pushes the Job Branch itself, never the agent that did the job, then runs `gh pr create --base <default branch> --head <Job Branch> --title "<title>" --body-file <scratch folder>/pr.md`. Never as a draft, except while a "Being updated" line is on it. Update it with `gh pr edit --body-file …`. Then give the user the link and start the watcher (After It Opens).

## Your Yes

* **Only the user merges a Job PR:** on GitHub with any button, or by saying "merge it" in the chat about the open PR. The chat then merges it with a merge commit, only if its last commit is the one it had when the user said it. Otherwise it merges nothing, says what changed, and asks again.
* **A yes given before the PR exists never counts.** No setting lets an agent merge one.
* **The guard:** `agents/hooks/guard-main.py` is in the hooks of every agent a skill starts for a job, so none can run `gh pr merge` or push to the default branch.

## After It Opens

Merges, comments, a PR closed without merging, main moving and cleaning up: the section "After A Job PR Opens" of `../cross-execute/playbooks/pr-events.md` says what the build does for each.
