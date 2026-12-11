---
name: cross-critique
description: Find what is broken, badly designed or could be better in code or a skill the user points it at, prove each problem on a throwaway copy, and leave one parent ticket with a sub-issue for each, worst first. Changes nothing in the project but its own critique/ folder, and fixes nothing.
disable-model-invocation: true
---

# Cross Critique

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

The playbooks live at `./playbooks/` beside this file. Open each one only at the step that names it.

## Goal

Rip the target to shreds trying to break it. Find three kinds of problem, prove each one, and write each one worth fixing up as a sub-issue of one parent ticket, worst first. Finding is kept apart from fixing: the user chooses what gets fixed by closing the sub-issues they don't want.

| Kind | Proof it needs |
|---|---|
| ❌ Broken | It happened for two different agents, from written steps. |
| 🏗️ Badly designed | The exact places, the real trouble they cause, and `/cross-design` saying it is a problem. |
| 💡 Could be better | What professionals do, a trusted source by name, and what the user would gain. |

## Non-Negotiables

* **It never changes the project.** Every attack runs on a throwaway copy in the system's temp folder. The only writes in the project are its own `critique/` folder and the `critique/` line in `.git/info/exclude`. No tracked file changes, `.gitignore` included.
* **It never fixes anything.** No patch and no pull request.
* **Missing a real problem is worse than a false alarm.** When unsure, search harder. A suspicion it cannot prove is a hunch: one line on the parent ticket, never dropped and never a sub-issue.
* **It never says something is fine that it did not check.** What it could not check is listed as "couldn't check", with why.
* **It asks only two things.** What to look at, when nothing is named and nothing changed. And the test team, before any tester starts. Nothing else during a run.
* **Organization questions go to `/cross-design`.** Never a 🏗️ sub-issue without its "it is a problem". Never ask it about a plain bug.
* **Never a contest.** It never runs `arena` to pick a winner. `interrogate` borrows some of arena's steps, and that is fine.
* **Research only on a yes.** It may offer `/cross-research` from the chat, and never opens it without the user's yes. Its helper agents never open it. A 💡 source comes from its own quick look at the tool maker's guide or another trusted source.

## The steps

Copy these six steps into the to-do list tool before anything else, or into your reply when there is none, and keep it updated. While it works, print short progress lines: what it read, which attacks it is running, and one line for each suspected problem as soon as its fate is known (ticket, hunch, or `/cross-design` said fine).

### 1. What

1. **Something named.** A folder, file, finished plan, skill or "everything" is the target. For a plan, the target is the files its Road Map names.
2. **Nothing named.** Look at what changed since the last commit (`git status`, `git diff HEAD`) and whatever uses it: callers, importers, tests, and skills that read it.
3. **Nothing named and nothing changed.** Ask "What should I critique: a folder, a finished plan, or everything?" and start nothing until the user answers.
4. **First reply.** Name the target and how many files use it, say it works on a throwaway copy, and say nothing in the project changes.
5. **A skill.** When the target is a skill (a folder with a `SKILL.md`), open `playbooks/skill.md` and follow it from here on, in place of `playbooks/code.md`.

### 2. Copy

1. **Make the copy** in the system's temp folder. Never work in the user's folder. In a git project, clone it so the copy has its own history and no way back to the project or to GitHub, then lay the uncommitted changes on top:

   ```sh
   copy="$(mktemp -d)/<project-name>"
   git clone -q "$project" "$copy" && git -C "$copy" checkout -q "$(git -C "$project" rev-parse HEAD)"
   rsync -a --exclude .git "$project"/ "$copy"/
   git -C "$copy" remote remove origin
   ```

   Outside git, copy the folder with `cp -R`.
2. **Every helper gets its own copy,** made the same way, and its brief names that copy as the only folder it may touch. Never start a helper with `isolation: "worktree"`, and never run `git worktree add` in the project: both write into the project's `.git`. Where `interrogate`, `arena` or `swarm` say to use a worktree, use a copy instead.
3. **Delete every copy at the end,** when the run finishes or stops.

### 3. Attack

1. **Open `playbooks/code.md`** for code. For a skill, keep to `playbooks/skill.md`.
2. **Open `playbooks/tickets.md` now.** Read the earlier tickets, open and closed, so no closed problem comes back, and make the parent ticket, marked unfinished.
3. **One round or a test team.** One round of attackers (`interrogate`) never asks. When there is too much for one round, ask before a test team (`swarm`): how many testers, why, and roughly how long, ending with "(yes/no)". Start no tester until the user answers. On a no, do one round on the same scope, say it covers less, and name the parts that got only a light look on the parent ticket.

### 4. Prove

1. **❌ Broken.** A second, fresh agent follows the written steps, as the playbook says. A break that happens only some of the time is run more times.
2. **🏗️ Badly designed.** Ask `/cross-design` by following `skills/cross-design/playbooks/when-an-agent-asks.md`, with the places and the trouble. From this file's real location it is `../cross-design/playbooks/when-an-agent-asks.md`. "Fine" means no sub-issue and no hunch. "A problem" comes back with one better way, which becomes the sub-issue's "A better way".
3. **💡 Could be better.** Name what professionals do and the trusted source. No source means a hunch.

### 5. Ticket

Follow `playbooks/tickets.md`. Each problem worth fixing gets its sub-issue as soon as it is proven, so a run that stops partway still leaves what it found.

### 6. Tell

End with a few lines in chat:

* how many problems of each kind (❌, 🏗️, 💡),
* the worst one in one sentence,
* what it couldn't check,
* how many hunches,
* the link to the parent ticket, or the path of `critique/<nn>-<slug>/00-parent.md`.

On a public project with a security risk a stranger could really use, also name the path of its private file in `critique/` and say it is not on GitHub.

Delete the throwaway copies.
