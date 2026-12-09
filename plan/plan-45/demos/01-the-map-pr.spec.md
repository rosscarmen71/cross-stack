# Spec: The Map PR

The full text behind `01-the-map-pr.html`: the one PR a map keeps open, after the first chat, after a second chat adds to it, and after the user merges it and the next chat starts a new one. Made with the interactive-prototype playbook. Every rule and every example is a requirement. Words in capitals (`Job PR`, `Job Branch`, `PR Review`, `Plan Branch`, `Words Entry`) mean what `GLOSSARY.md` and plans 36, 38 and 43 say. Everything a Job PR shares is plan 43's `01-first-tests-pr.spec.md` Part A and `03-after-a-job-pr-opens.spec.md`; this spec says only what is special to a map.

🟡 The look was picked by the agent on the user's yes in advance (option A of `sketch-01-the-look.html`), and stays 🟡 until the user has looked at it.

## Behaviors

- **Given** a `/cross-map` chat in a project with a GitHub remote and `gh` logged in, and no open Map PR for this map, **when** the user says yes to one or more of the chat's new words or records ("all" or "only some"), **then** a Job Branch `cross/job-map-<yyyy-mm-dd>-<map slug>` is made from GitHub's main, the entries are committed on it as one commit `docs(map): <ticket name>`, the PR Review says `ok`, and one Map PR titled `docs(map): <map short title>` is opened, before the ticket's answer is posted.
- **Given** an open Map PR for this map, **when** another chat on the same map ends with entries the user said yes to, **then** they are added to that PR as one more commit, its description is rewritten with the new rows and one line under `## Changed since it was opened`, the PR Review runs again, and no second PR is opened.
- **Given** a chat in which the user says no to every new word and record, **when** it ends, **then** no branch, commit, push or PR is made, and the open Map PR, if any, is unchanged.
- **Given** a plan ticket's chat, **when** `/cross-plan` settles new words or records, **then** they wait in the plan's `## New Words And Decisions` and never go into the Map PR.
- **Given** entries were added to a Map PR, **when** the ticket's answer is posted, **then** its `**Files:**` line links the PR and each file at the commit (a permalink with the commit's sha).
- **Given** the user merged the Map PR while no chat was open, **when** the next `/cross-map` chat in that project starts, **then** it says so first, deletes the branch on GitHub and locally, says how far behind the user's folder is, and the first chat with new entries after that opens a new Map PR.
- **Given** an open Map PR, **when** main moves on GitHub and one of its records now has a number main already has, **then** the PR takes in main, moves that record to the next free number in one commit named `renumber: <old> → <new>`, updates every link to it, and says so first under `## Bad news`.
- **Given** an open Map PR, **when** the user says "merge it" in a map chat, **then** the chat merges it with a merge commit only if it is open and its last commit is the one it had when the user said it; otherwise it merges nothing, says what changed, and asks again.

## Rules

1. **One per map.** A map has at most one open Map PR at any time. It is found as the open PR whose head starts with `cross/job-map-` and whose body holds the hidden line `<!-- cross-map: <map link or path> -->`.
2. **Only the user's yes.** Only entries the user said yes to at `domain-modeling`'s "all, none or some" go in, word for word. Nothing is written before that yes, and nothing from the user's folder gets in.
3. **Only words and records.** A Map PR changes only `GLOSSARY.md`, `GLOSSARY-MAP.md`, a context's `GLOSSARY.md` and files under `docs/adr/`. Plans, research and prototypes never go in.
4. **Title.** `docs(map): <map short title>`, the map's name without `Map: `, at most 72 characters, the same for the PR's whole life.
5. **Parts, in order, empty ones left out** (plan 36's order, as job-pr says):
   - `## Bad news`: only a renumbered record, or a changed word whose meaning now differs from what other records say; ⚠ first.
   - `## Why`: `You asked: "<the map's starting message, shortened with … to one line>"` and a link to the map.
   - `## What you'll see`: exactly "Nothing works differently: these are records. Once merged, every skill reads them from main."
   - `## What changed`: a **Decisions** table (record number and title linking the file, the ticket that settled it, one line) and a **Words** table (word, `new` or `changed`, the ticket, what it means in one line). One row per entry, in the order they were added; a word changed again later keeps one row with its newest text.
   - `## Try it` and `## Tests`: always left out.
   - `## Risk`: "Only `GLOSSARY.md` and `docs/adr/` change. No skill, code or test changes."
   - `## Not included`: that decisions with no record stay only in their tickets, with a link to the map's Decisions so far, and that plans stay in the user's folder until built.
   - `## Choices made for you`: every record number picked and how, and every chat where the user said "only some", naming what was left out.
   - `## Changed since it was opened`: one line per later chat, `<date> · [<ticket name>](<link>) · <n> records, <n> words`, and one per main moving.
   - The last line `<sub>Opened by /cross-map, with no plan. Only you can merge it.</sub>`, then the hidden marker of rule 1.
6. **Commits.** One commit per chat, `docs(map): <ticket name>`; one per renumber, `renumber: <old> → <new>`; one per main taken in.
7. **Numbers.** A new record takes the next number that is free in `docs/adr/` on `origin/<default branch>`, on every remote `cross/plan-*` branch and on every other open `cross/job-map-*` branch.
8. **Checking.** No job checker, because the user approved every entry word for word. The PR Review (a fresh `cross-judge-chef`) checks the description before the PR opens and after every addition, with the map and the tickets in place of a plan.
9. **Only the user merges it**, on GitHub with any button, or with "merge it" as in the Behaviors. A map chat never merges anything else.

## Examples

| Situation | What happens |
|---|---|
| First chat on "Map: Recipe sharing" settles record 0012 and the word Share Link; the user says "all" | PR #7 `docs(map): Recipe sharing` opens with 1 commit, 1 Decisions row, 1 Words row, as moment 1 of the demo |
| Second chat settles record 0013 and words Copy, Recipe (changed), Friend; the user says "only some: Copy and Recipe" | One more commit on #7; 2 Decisions rows, 3 Words rows; Choices made for you names "Friend" as left out; one line under Changed since it was opened (moment 2) |
| Third chat ends with "none" | #7 is unchanged: same head commit, same description |
| The user merges #7 with "Squash and merge" on GitHub, no chat open | The next chat says "Merged while you were away…", the branch is gone on GitHub and locally (moment 3) |
| Plan 3's build gives its own record 0014 after a chat put 0014 in #9, and plan 3 is merged first | #9 takes in main, `renumber: 0014 → 0015`, and Bad news says so (moment 3) |
| The user says "merge it" while #9 is open and unchanged | The chat merges #9 with a merge commit |
| A plan ticket on the map settles a word | It waits in the plan; #9 is unchanged |

## Not shown in the demo

- The map, the app, the issue numbers, PR numbers and commit hashes are made up.
- The PR Review happens before GitHub shows anything; its verdict stays in `.cross-worktrees/scratch-<branch>/pr-review.md`.
- GitHub's own look (tabs, merge box) is drawn to help judge the description, and is not part of this plan.
- The hidden marker is shown greyed in the demo; in the real PR it is an HTML comment no one sees.
