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
* **A bug found during a job** whose fix needs that job's change starts from that job's Job Branch, and its PR says `> **Merge #<n> first.**` as plan 38's first lines do.
* **The user's folder** is never switched, pulled, reset or committed in, and nothing from it reaches the branch unless the job made it.
* **Scratch folder:** `.cross-worktrees/scratch-<branch with "/" replaced by "-">/` holds `pr.md`, `pr-review.md`, `broken-lines.md` and the job's own notes. It is never committed.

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
2. **The PR Review.** Before the PR opens, and after every change to its description or code, a fresh `cross-judge-chef`, on Opus (PR Review stays there behind its Catch Proof, `plan/plan-58/catch-proof.md`), reviews the description as "Reviewing A PR" in `../../agents/cross-judge-chef/AGENT.md` says, with the user's request word for word and the job's notes (for example a Behavior List) in place of the Sub-plan and demos. Its verdict goes to `pr-review.md` in the scratch folder. On a send-back, add its `Broken:` lines to `broken-lines.md` beside it, delete each disputed line rather than rewording it, fix the rest, and review again with a fresh reviewer, whose brief also holds `broken-lines.md`. After the first send-back, at most 3 more fresh reviewers review it; when the last still sends back, ask the user, with the disputed lines, as an open dispute. Fixing a failing Check keeps no limit (ADR 0033).

## Opening It

The chat pushes the Job Branch itself, never the agent that did the job, then runs `gh pr create --base <default branch> --head <Job Branch> --title "<title>" --body-file <scratch folder>/pr.md`. Never as a draft, except while a "Being updated" line is on it. Update it with `gh pr edit --body-file …`. Then give the user the link and start the watcher (After It Opens).

## Your Yes

* **Only the user merges a Job PR:** on GitHub with any button, or by saying "merge it" in the chat about the open PR. The chat then merges it with a merge commit, only if its last commit is the one it had when the user said it. Otherwise it merges nothing, says what changed, and asks again.
* **A yes given before the PR exists never counts.** No setting lets an agent merge one.
* **The guard:** `agents/hooks/guard-main.py` is in the hooks of every agent a skill starts for a job, so none can run `gh pr merge` or push to the default branch.

## After It Opens

Handled as a Task PR is in `../cross-execute/playbooks/pr-events.md` (read the section named below; copy none of it), with these differences: the base is the default branch, a PR closed without merging has two choices, and there is no plan status to change. The `<id>` of a log line is the event id `pr-watch` prints. Plan 38's rules and the sections of that file that hold them are named here.

* **Noticing.** After opening a Job PR, run `python3 <stack>/tools/pr-watch wait --jobs` from the project root with `run_in_background`, handle what it prints, and start it again, until it prints `nothing left to watch` (exit 3). On exit 2 say once per chat that you cannot check GitHub and will not notice merges until that works. The first step of every skill that opens Job PRs runs `pr-watch check --jobs` and handles what it prints before anything else. `/cross-execute`'s `check --all` covers Job PRs too and hands them here. Every reply and comment the build writes ends with `<!-- cross-execute -->`.
* **The log.** `<git common dir>/cross/job-pr-events.md` (`git rev-parse --git-common-dir`), inside `.git`, never committed, shared by every worktree. Only the chat that handles events writes it, one line per handled event: `- <event id> · <date> · <what was done>`, plus `- pushed:<pr>:<sha>` for every commit the build pushes to a Job Branch and `- base:<pr>:<sha>` for every commit of the base it took in. `pr-watch` only reads it.
* **Merged** (any button, or "merge it"). As "A Task PR Is Merged". Delete the Job Branch as "Deleting A Branch" says: only a `cross/job-` branch a skill made, on GitHub and locally, only when the local tip is exactly the PR's last commit and nothing is unpushed; first move every open PR that goes into it onto the default branch with `gh pr edit <n> --base <default branch>`. Otherwise keep it and name the commits the PR lacks. Remove its worktree. Say one line: it is merged, how far behind the user's folder is (`git rev-list --count HEAD..origin/<default branch>` after `git fetch origin`), and that nothing in it changed. Never switch, pull or reset the user's folder.
* **A change is asked for** (a chat message about the PR, a single comment, or a review with a comment or `changes requested`; an approving review with no comment asks for nothing). As "A Change Is Asked For": make the change by following the `SKILL.md` of the skill the branch names, for that change only, in the PR's worktree, by the same kind of agent as the job (for `/cross-verification`, one `cross-verification-chef` with the brief "one change"). Then the checker and the PR Review run again, push, update the description with `## Changed since it was opened`, and reply below the comment with before and after. An unclear comment gets a reply with what you would do and a question, and nothing changes until they answer. A comment whose change would break something gets a reply with what would break and why, and nothing changes until they decide. A "merge it" said before a push does not count after it.
* **Closed without merging.** Delete nothing. Ask: "You closed #<n> (<what it is>). Keep it for later, or drop it?" and log `closed:<pr> · <date> · waiting for the user`, so the question is asked again at the next catch-up. Keep: branch and worktree stay and the PR stays closed. Drop: delete the branch on GitHub and locally and remove its worktree, as for Merged. Reopened before an answer: withdraw the question and watch the PR again.
* **Main moves** (`main moved`). As "Main Moves While The Plan PR Waits": make the PR a draft with the first line `> **Being updated** with the latest main. Wait for this line to go before you merge.`, take in the default branch in its worktree, push, check again, mark it ready, and list what came in under `## Changed since it was opened`. Log `base:<pr>:<sha>` and `pushed:<pr>:<sha>`.
* **Someone else pushes** (`push`). As "A Change Is Asked For", item 6: keep the commits, never overwrite them, check again and list them in the description.
* **The PR below is merged.** As "Building On A Waiting PR", item 4, with the default branch as the new base: move the PR onto it with `gh pr edit <n> --base <default branch>`, take it in once, check again, remove the `Merge … first` line and list what came in.
