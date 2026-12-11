# Map PR

Read `../../job-pr/SKILL.md` first. This playbook says only what is special to a map's Job PR, the **Map PR**.

## When To Use

A `/cross-map` chat (charting, grill, prototype or errand) ends, and the user has said yes to new glossary entries or decision records at `domain-modeling`'s "all, none or some". A plan ticket's words wait in its plan instead, and never come here. Do this before the ticket's answer is posted, so the answer can link the PR.

## Catching Up

Run `python3 <skill-dir>/../../tools/pr-watch check --jobs` from the project root. Handle every event of a `cross/job-map-…` PR as job-pr "After It Opens" says, with [After It Opens](#after-it-opens) below. Name every other Job PR's event in one line, leave it for its own skill, and never log it as handled.

## Steps

1. **Stop if nothing was said yes to.** A no to everything makes no branch, commit, push or PR, and leaves an open Map PR unchanged.
2. **Not a git repository:** write the entries to the folder as `domain-modeling` says, on the user's yes, and stop.
3. **Find the map's PR.** Run `git fetch origin`, then `gh pr list --state open --json number,headRefName,body` and take the PR whose head starts with `cross/job-map-` and whose body holds `<!-- cross-map: <map link or path> -->`. If none is open, look in `<git common dir>/cross/job-pr-events.md` at the map's last closed one: not yet answered, ask job-pr's keep-or-drop question first and delete nothing before the answer; kept for later, run `gh pr reopen <n>`, say so in one line, and add to it. Otherwise: a new one.
4. **Make the worktree.** For a new PR, the branch is `cross/job-map-<yyyy-mm-dd>-<map slug>`, the slug being the map's short title in 1 to 4 words, made from `origin/<default branch>` as job-pr "The Job Branch" says, adding `.cross-worktrees/` to `.git/info/exclude` if missing. For an open PR, first move the local branch to GitHub's tip with `git branch -f <branch> origin/<branch>`, only when it has no commit GitHub lacks; otherwise name those commits and add nothing until the user says what to do. Then `git worktree add .cross-worktrees/<branch with every "/" replaced by "-"> <branch>`. If that fails because another chat has the branch checked out, wait 10 seconds and try again until it is free.
5. **Write the entries** in the worktree exactly as `domain-modeling` and its formats say, word for word as the user said yes to them. Never write in the user's folder, and never switch, pull or reset it. A new record takes the next number free in `docs/adr/` on `origin/<default branch>`, on every remote `cross/plan-*` branch and on every other open `cross/job-map-*` branch.
6. **Commit** once: `git -C <worktree> commit -m 'docs(map): <ticket name>'`.
7. **Write the description** to `pr.md` in `.cross-worktrees/scratch-<branch with "/" replaced by "-">/`, from the branch's full contents, as job-pr "Writing It" says, with [Its parts](#its-parts).
8. **The PR Review.** A fresh `cross-judge-chef` reviews the description as job-pr "Checking It" says, with the map, the tickets that settled each entry and the user's yes in place of a plan, until it says `ok`. There is no job checker: the user approved every entry word for word, so they have the last word on it (`principle-maker-never-has-the-last-word`).
9. **Push** with `git -C <worktree> push origin <branch>`. A new PR: `gh pr create --base <default branch> --head <branch> --title "docs(map): <map short title>" --body-file <scratch>/pr.md`. An open one: `gh pr edit <n> --body-file <scratch>/pr.md`.
10. **Remove the worktree** with `git worktree remove <worktree>`, so another chat on this map can add to the branch.
11. **Say in one line** how many records and words were added, with the PR's link. The ticket's answer then links the PR and each file at the commit, as `../templates/ticket.md` says. Then run `pr-watch wait --jobs` in the background as job-pr "After It Opens" says.

**Without GitHub** (no GitHub remote, or `gh` missing or logged out): job-pr "When" says it. Commit on a local Job Branch made from the local default branch, push nothing, open no PR, and say `<branch> is ready locally: <why there is no PR>`. The user merges it themselves.

## Its Parts

Title `docs(map): <map short title>`, the map's name without `Map: `, the same for the PR's whole life. The parts, in job-pr's order, empty ones left out, `## Try it` and `## Tests` always left out:

* `## Bad news`: only a renumbered record, or a changed word whose meaning now differs from what other records say.
* `## Why`: `You asked: "<the map's starting message, shortened with … to one line>"` and a link to the map.
* `## What you'll see`: "Nothing works differently: these are records. Once merged, every skill reads them from main."
* `## What changed`: a **Decisions** table (record number and title linking the file, the ticket that settled it, one line) and a **Words** table (word, `new` or `changed`, the ticket, what it means in one line). One row per entry, in the order added; a word changed again keeps one row with its newest text.
* `## Risk`: "Only `GLOSSARY.md` and `docs/adr/` change. No skill, code or test changes."
* `## Not included`: decisions with no record stay only in their tickets (link the map's Decisions so far), and plans stay in the user's folder until built.
* `## Choices made for you`: every record number picked and how, and every chat where the user said "only some", naming what was left out.
* `## Changed since it was opened`: one line per later chat, `<date> · [<ticket name>](<link>) · <n> records, <n> words`.
* The last line `<sub>Opened by /cross-map, with no plan. Only you can merge it.</sub>`, then `<!-- cross-map: <map link or path> -->`.

## After It Opens

As job-pr "After It Opens" says, plus these map rules:

* **Kept for later.** A Map PR closed and kept is reopened by the next chat with entries, as step 3 says.
* **A comment asks to reword or remove an entry.** Make the change in the same PR, in its worktree, with no job checker; the PR Review runs again, the reply shows before and after, and the ticket that settled the entry gets one comment saying what changed.
* **A comment changes what was decided.** Reply on the PR "This reopens [<ticket name>](<link>)", change nothing, and ask the user in the chat whether to reopen it. Only on yes, follow `SKILL.md` "When A Decision Was Wrong".
* **"merge it".** As job-pr "Your Yes" says: `gh pr merge <n> --merge`, only if the PR is open and its last commit is the one it had when the user said it.
* **Main moves.** Take in `origin/<default branch>` with `git -C <worktree> merge origin/<default branch> --no-edit`. If a record of the PR now has a number main already has, move it to the next free number (step 5) in one commit `renumber: <old> → <new>`, update every link to it in the branch and the description, and say so first under `## Bad news`.

## Leaves Behind

* One commit `docs(map): <ticket name>` on the map's one open Map PR, and a description the PR Review said `ok` to.

## Never

* Add an entry the user did not say yes to, or anything from the user's folder.
* Change any file but `GLOSSARY.md`, `GLOSSARY-MAP.md`, a context's `GLOSSARY.md` and files under `docs/adr/`.
* Merge the PR, or open a second one for the same map.
