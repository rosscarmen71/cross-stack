# PR Template

Every PR made while building a plan follows this file: a Task PR, a fix PR and the Plan PR. `../playbooks/opening-a-pr.md` says how a PR is pushed, reviewed and opened. Other skills that make PRs may reuse this file.

The user decides from the description and the pictures, and opens the code only if something seems off. So for every PR:

* **Every part is open.** Never put a part, or anything in it, inside `<details>`. A part with nothing to say is left out.
* **Plain words.** Write for someone who has never read the code: no file, function or class names in the title, and no word the user would have to look up. A glossary term gets its meaning in plain words the first time it appears.
* **Before and after.** With a screen, two screenshots of the same view, taken by the builder from the running app before and after its work. For a skill or anything without a screen, what the user gets from it before and after, as two quoted blocks of a real run's output. When nothing changes for the user, `## What you'll see` says so in one line and shows what got simpler instead.
* **Pictures.** A diagram is a Mermaid block or a table in the description itself. An image, such as a screenshot, is committed to `cross/plan-<id>-pictures`, a branch that holds nothing else, and linked by its commit, as `https://github.com/<owner>/<repo>/blob/<commit>/<path>?raw=true`. That branch is never merged and is kept after the plan, so old PRs still show their pictures.
* **The Tests part comes from the judge.** The judge of a Task's own verification adds a `Tests in plain words` block to its verdict (`../playbooks/handle-verification.md`, "Verdict Format"). The builder never sees a Check, so it copies that block into `## Tests` word for word.
* **The PR review comes first.** A fresh judge reviews every description against `## Never OK` before the PR is opened, and again after every change (`agents/cross-judge-chef/AGENT.md`, "Reviewing A PR").

The examples below are plan 7 of a small calendar app, with three Tasks.

## Title

A Task PR is `<task id> <type>(<scope>): <subject>`:

* `type` is `feat`, `fix`, `refactor`, `docs`, `test` or `chore`, from the Task's main change.
* `scope` is the part of the project.
* `subject` is plain words a non-programmer could read, with no file or function names.
* The whole title is at most 72 characters.

The Plan PR is `<plan id> <type>(<scope>): <the plan's title in plain words>`. A fix PR is `<task id> fix(<scope>): <subject>` (`## Fix PR`). An old bug's PR is `<plan id> fix(<scope>): <subject>` (`## Old Bug PR`).

| Title | |
|---|---|
| `7.2 feat(calendar): give events a time and a color` | OK |
| `7 feat(calendar): events with times, colors and repeats` | OK, the Plan PR |
| `7.2 fix(calendar): show midnight events on the right day` | OK, a fix PR |
| `feat(calendar): add EventColorProvider to event.ts` | Not OK: no task id, a code name and a file name |

For the calendar example, the titles of its Task PR, its Plan PR and its fix PR:

```md
7.2 feat(calendar): give events a time and a color
7 feat(calendar): events with times, colors and repeats
7.2 fix(calendar): show midnight events on the right day
```

## Task PR

One per Task, from `cross/plan-<id>-task-<n>` into the Plan Branch. These `##` parts, in this order. Every part is open, never inside `<details>`, and a part with nothing to say is left out:

| Part | What it holds |
|---|---|
| `## Bad news` | Only if there is any, such as "hard to undo" or "slower than before". Each line of the last verdict's `Suspicions`, as `Not proven: <the line, word for word>`, one bullet each, never a ticket (`principle-maker-never-has-the-last-word`). When the last verdict was `pass with old problems`, one `Not checked: <what it checks, in plain words> · <why> · <the ticket link, or what you could do>` line per old problem, after any `Major change made without you:` line (`../playbooks/old-problems.md`, "Finishing"). Always first |
| `## Why` | One line: what the user wanted, from the Sub-plan's `Why` |
| `## What you'll see` | Before and after |
| `## What changed` | A picture of the change itself, such as the steps with the new one marked |
| `## Try it` | The exact steps to see it working, from the Sub-plan's `After this you can` |
| `## Risk` | Whether it is easy to undo, and what could break |
| `## Tests` | The judge's `Tests in plain words` block, word for word, and under it the judge's `Layer Snapshot` block, word for word |
| `## Not included` | What was left out, such as the part a split moved to `<task id>b` |
| `## Choices made for you` | Each undecided choice from the builder's report, and why |
| `## Changed since it was opened` | Each push after the PR was opened, such as a fix asked for in a comment or the catch-up after the PR below was merged, with what changed. Left out when there is none |

**First lines.** Above `## Bad news`, a Task PR or the Plan PR starts with one of these lines, only while it is true, and loses it once it is not:

* `Merge the move first: #<n>` Every PR of a plan built on top of an open Move PR, such as `Merge the move first: #12`. It is the very first line, before every line below, and goes once the Move PR is merged.
* `> **Merge <task id> first.** This PR is built on the PR for <task id>.` A Task PR that goes into the branch of a Task PR still waiting, such as `> **Merge 7.2 first.** This PR is built on the PR for 7.2.`
* `> **Waiting:** <task id> is being changed.` A PR on top while the PR below gets a change, such as `> **Waiting:** 7.2 is being changed.` The PR is a draft meanwhile.
* `> **Being updated** with the latest main. Wait for this line to go before you merge.` The Plan PR while it takes in main. The PR is a draft meanwhile.

Example of `## Changed since it was opened`:

````md
## Changed since it was opened
- The color is darker, as you asked in your comment. Before: `#9ec5fe`. After: `#3d8bfd`.
- Took in the Plan Branch once 7.2 was merged. Checked again: every test still passes.
````

Title: `7.2 feat(calendar): give events a time and a color`. Body:

````md
## Why
Events all looked the same, so you could not tell a meeting from a birthday.

## What you'll see
Before: the week view, every event grey with no time.
![before](https://github.com/<owner>/<repo>/blob/<commit>/7.2/before.png?raw=true)

After: the same week, each event colored, with "10:00–11:00".
![after](https://github.com/<owner>/<repo>/blob/<commit>/7.2/after.png?raw=true)

## What changed
```mermaid
flowchart LR
  A[add event] --> B[pick a time] --> C["new: pick a color"] --> D[save]
```

## Try it
Open the calendar, add an event, pick 10:00 and green. It shows green at 10:00.

## Risk
Easy to undo. Events saved before this get grey.

## Tests
- **Tested:** an event saved at 10:00 shows at 10:00; a color shows on the week view.
- **Older tests changed:** none.
- **Not tested:** colors on a printed page, which no demo asks for.
- **Broken on purpose:** saving with no time was broken on purpose, and its test caught it.
- **Builder Tests:** 4 small tests, all fail without the work.

## Not included
Repeating events. That is 7.3.

## Choices made for you
Eight colors, not a free color picker, because the demo shows eight.
````

This example has no `## Bad news`, so the part is left out.

When the last verdict has one `Suspicions` line, the part is:

```md
## Bad news
- Not proven: an event saved during the switch to summer time may show an hour early, which no run could trigger.
```

## Fix PR

A fix to something already approved gets the same parts as a Task PR. If that Task's PR is still open, the fix goes into it: its branch is pushed, its description is updated, and the review runs again. Otherwise it gets a small PR of its own, from `cross/plan-<id>-task-<n>-fix-<m>`, titled `<task id> fix(<scope>): <subject>`, whose `## Why` says which approved Task it repairs and what was wrong. A fix branch of the final verification (`cross/plan-<id>-fix-<attempt>`) is such a PR too, titled with the plan id.

Title: `7.2 fix(calendar): show midnight events on the right day`. Body:

````md
## Why
Repairs 7.2, already approved: an event at midnight showed on the day before.

## What you'll see
Before: a birthday at 00:00 on Tuesday shows on Monday.
After: the same birthday shows on Tuesday.

## What changed
| Event time | Shown on, before | Shown on, after |
|---|---|---|
| Tuesday 00:00 | Monday | Tuesday |
| Tuesday 10:00 | Tuesday | Tuesday |

## Try it
Add an event on Tuesday at 00:00 and open the week view. It shows on Tuesday.

## Risk
Easy to undo. Only events at exactly midnight move.

## Tests
- **Tested:** an event at midnight shows on its own day.
- **Older tests changed:** none.
- **Not tested:** nothing.
- **Broken on purpose:** none.
- **Builder Tests:** 1 small test, which fails without the fix.
````

## Old Bug PR

An old bug the plan needs, which was already broken before the plan, is fixed in an entry of its own (`../playbooks/old-problems.md`, "Old bug, needed"). Its PR goes from `cross/plan-<id>-e<n>` into the Plan Branch, never inside a Task PR. It has the parts of a fix PR, titled `<plan id> fix(<scope>): <subject>`, and its `## Why` says `Already broken before plan <id>. The plan needs it because <why>.` `Mode` decides who merges it, as for a Task PR.

Title: `7 fix(bookings): cancelling frees the spot again`. Body:

````md
## Why
Already broken before plan 7. The plan needs it because Task 7.2 gives the freed spot to the first person waiting.

## What you'll see
Before: cancel a booking, and the spot still shows as taken.
After: cancel the same booking, and the spot shows as free.

## Try it
Book a spot, cancel it, and open the day. The spot is free.

## Risk
Easy to undo. Only cancelling changes.

## Tests
- **Tested:** a cancelled booking frees its spot.
- **Older tests changed:** none.
- **Not tested:** nothing.
- **Broken on purpose:** none.
- **Builder Tests:** 1 small test, which fails without the fix.
````

## Plan PR

One last PR, from the Plan Branch `cross/plan-<id>` into the branch the run started from. It is a tour of the whole plan, with the same rules as the Task PR, and it goes through the PR review too. These `##` parts, in this order:

| Part | What it holds |
|---|---|
| `## Bad news` | Only if there is any. First, one `Not checked: <what it checks, in plain words> · <why> · <the ticket link, or what you could do>` line per old problem the plan doesn't need that is still open, in the order of `old-problems.md` (`../playbooks/old-problems.md`, "Finishing"). Also every `Not proven` line of the run, each with its Task PR link, or "final check" (`principle-maker-never-has-the-last-word`). Always first |
| `## Why` | The plan's goal in one line |
| `## The tour` | One picture per Task, each with its Task PR link and one line of what it gave. After the Tasks, one `Fixed on the way: <the bug, in plain words>, because <the Task> needed it · <PR link>` line per old bug fixed (`../playbooks/old-problems.md`, "Finishing") |
| `## Try all of it` | The exact steps to see the whole plan working |
| `## Checked together` | The final verification's result and its `Tests in plain words`, then one `Repaired: <what it checks, in plain words>. It was unreliable because <why>; a second agent confirmed it still checks the same thing.` line per Check repaired in the run (`../playbooks/old-problems.md`, "Finishing"), and under it the final verdict's `Layer Snapshot` block, word for word |
| `## Changed since you approved` | Every fix, renumbering or change after a Task PR was approved, left out when there is none |
| `## New words and decisions` | Each glossary entry with its meaning, and each decision record with its number and one line |
| `## Risk` | Whether it is easy to undo, and what could break |
| `## Not included` | What was left out. Also one `Old <bug \| test problem>, not fixed because the plan doesn't need it: <ticket link>` line per ticket of the run |
| `## Choices made for you` | Each undecided choice, and why |
| `## Cost of this run` | Always last. What the run cost, as `tools/meter` prints it. Only the Execution Agent's last step adds it, after the PR is open (`../SKILL.md` step 4.4); the tour is written without it. The PR review skips it |

Title: `7 feat(calendar): events with times, colors and repeats`. Body:

````md
## Why
You wanted to see at a glance what each day holds.

## The tour
| Task | Picture | What it gave you |
|---|---|---|
| [7.1](https://github.com/<owner>/<repo>/pull/11) | ![week view, before and after](https://github.com/<owner>/<repo>/blob/<commit>/7.1/after.png?raw=true) | a week view |
| [7.2](https://github.com/<owner>/<repo>/pull/12) | ![colored events](https://github.com/<owner>/<repo>/blob/<commit>/7.2/after.png?raw=true) | times and colors |
| [7.3](https://github.com/<owner>/<repo>/pull/13) | ![a weekly repeat](https://github.com/<owner>/<repo>/blob/<commit>/7.3/after.png?raw=true) | repeating events |

## Try all of it
Add a green meeting at 10:00 that repeats weekly, and look at next week.

## Checked together
Every test passed on the whole plan together.
- **Tested:** an event saved at 10:00 shows at 10:00; a color shows on the week view; a weekly event shows again next week.
- **Older tests changed:** none.
- **Not tested:** colors on a printed page, which no demo asks for.
- **Broken on purpose:** saving with no time was broken on purpose, and its test caught it.
- **Builder Tests:** 9 small tests, all fail without the work.

## Changed since you approved
7.2 got a fix: an event at midnight showed on the wrong day ([7.2 fix](https://github.com/<owner>/<repo>/pull/14)).

## New words and decisions
- **Repeat Rule:** how often an event comes back.
- **Decision record 0045:** events keep their color when they repeat.

## Risk
Easy to undo. Events saved before this plan get grey and no time.

## Not included
Reminders before an event.

## Choices made for you
Repeats are daily, weekly or monthly only, because the demo shows those three.
````

When 7.2's last verdict and the final verification each left one `Suspicions` line, and a test of profile photos was already broken before the plan, which doesn't use photos, the Plan PR's part is:

```md
## Bad news
- Not checked: a profile photo uploads, and shows in the header · already broken, and this plan doesn't use photos · <ticket link>
- Not proven: an event saved during the switch to summer time may show an hour early, which no run could trigger. ([7.2](https://github.com/<owner>/<repo>/pull/12))
- Not proven: a repeat set to end on 31 February is saved without a warning, which no run could reach. (final check)
```

## Never OK

The PR review sends a PR back if:

1. the user can't tell what changed within a minute of reading;
   * A line that breaks it: `## What changed` is three screens of notes on each file, and the change itself is never said.
2. it holds something the Sub-plan or plan did not ask for;
   * A line that breaks it: `## What changed` says "also added a dark mode", which the Sub-plan does not ask for.
3. it says something works but shows no proof;
   * A line that breaks it: `## What you'll see` says "colors now work", with no screenshot or output.
4. it has no before and after;
   * A line that breaks it: `## What you'll see` shows only the new week view, with nothing from before.
5. it uses a word the user would have to look up: code names, jargon, or a glossary term without its meaning in plain words the first time.
   * A line that breaks it: `## What changed` says "added EventColorProvider to the DI container".
   * A line that does not break it: `## Try it` says "Run `npm start` and open the calendar.", the exact command the user types.

Each line is named under the one rule it breaks. Rule 2 is work in the diff, or described as done, that the Sub-plan or plan does not ask for. Vague or empty wording, such as "and some other improvements" or "Probably fine.", is rule 1. Rule 3 is a claim that something works or was checked, shown with no proof. Rule 5 is a word the user meets while reading what the PR says. An exact command the user is told to run to see the result, written in a code span or block, in `## Try it`, `## Try all of it` or as the run behind a before and after, is a step to copy like "add an event", not a word to look up, so it never breaks rule 5, whether or not its output is shown. A missing output is rule 3 or 4. The same file, function or setting named in a sentence about the change, such as "`agenda.py` now sorts by time", breaks rule 5. The Plan PR's `## Cost of this run` is never reviewed, and adding it starts no new review.
