# Old Problems

## When To Use
Run by the Execution Agent whenever a verdict or a builder's report names an old problem, and at `SKILL.md` step 2.5. Another skill, such as `/cross-mode`, may follow the same rules.

## Description
An Old Problem is a Check failure the run did not cause, proven by the judge on the Baseline commit (`agents/cross-judge-chef/AGENT.md`, `## Old problems`). The Baseline commit is the first line of `plan/plan-<id>/verdicts/baseline.md`.

One question decides what happens to it: **does the plan need that part?** A part is a Needed Part when something the plan approved cannot be shown working while it is broken, or when a Task changes files in it. The judge answers, with one line why. When it is unclear, the answer is yes.

| What went wrong | The plan needs that part | It doesn't |
|---|---|---|
| The project already had a bug (`old bug`) | Fixed now, without asking, in its own entry and its own PR, before the Tasks that need it | Not fixed. One ticket, and the user is told when it is made |
| The Check itself is bad (`bad Check`) | The plan waits for it | Not checked |
| Something outside stops the Check (`can't run`) | The plan waits for it | Not checked |
| Still not passing at the end | The plan isn't finished. No Plan PR | It doesn't hold the plan up. The Plan PR says first what wasn't checked, and why |

## Steps

### At The Start

`SKILL.md` step 2.5, after `baseline.md` is saved and before the queue is made.

1. **Pick the Checks.** Take every Check whose `Kind` is `existing` and whose `Result` is `fail` in `baseline.md`. Leave out `guard` and `new` Checks, and every Check of a plan that is not finished yet (its plan label in the Coverage Map, or its folder `test/plan_<n>/`, and that plan's status). With none left, start no judge and write no `old-problems.md`.
2. **Start a fresh judge** (`cross-judge-chef`), on the judge model in the Run Settings, briefed `old problems at the start`, with the goal, the project root, the Baseline commit, the plan paths, the Coverage Map and the list of Checks. (`principle-fix-root-causes`)
3. **Save its verdict** as `plan/plan-<id>/verdicts/old-problems-start.md`.
4. **Write the log**, one line per old problem in its `Old problems` line, as "The Log" says, before you write the queue file. A failure the judge marked `old: no` at the start is a Check that also fails on the Baseline commit for a reason it could not prove: treat it as `needed: yes`.
5. **Act on each** as "What Happens To Each" says.

### The Log

`plan/plan-<id>/old-problems.md` lists every old problem of the run. Only the Execution Agent writes it, and it is committed with `verdicts/` at wrap-up (`./shipping.md` step 1.0). One line each, numbered `O1`, `O2`, … in the order written, only ever added to, except its last field, which is updated:

```md
- O<n> · <date> · <kind> · needed: <yes | no> · <the Checks> · <the cause or the outside reason> · <fix E<n> | repair E<n> | ticket <link> | asked Q<k> | told Q<k> | not checked> · <open | fixed | repaired | ticket made | answered | not checked>
```

For example:

```md
- O1 · 2026-12-09 · old bug · needed: no · a profile photo uploads · src/upload.js:31 · not checked · not checked
```

Failures with the same cause are one line, with every Check they break. A cause already in the log is never added twice: add only the Checks it did not list yet.

### Later

An old problem found at a Task's own verification, at a verification point inside a Task, or at the final verification is added the same way, from the builder's `**Old problems:**` report line or from the verdict, then acted on as "What Happens To Each" says. A cause already in the log is not added again.

* **Not needed, inside a Task.** The builder treats it as passed for its item and lists it under `**Old problems:**` in its report. Add it to the log and act as "What Happens To Each" says.
* **Needed, inside a Task: the report `old problem`.** The builder stops that item and reports `old problem` with the verdict's block, as it reports `needs-files`. Add it to the log, add the entry or record "What Happens To Each" names, and put that entry or record in this entry's `waits-for`; this entry stays `running`. Once the new entry is `done`, or the record is answered, resume the same builder with SendMessage. It takes in the Plan Branch and runs a new verification of the item. The builder never fixes an old bug or repairs a Check inside its own Task. (`principle-maker-never-has-the-last-word`)

### What Happens To Each

#### Old bug, needed: fixed now, without asking, apart from the Tasks

1. **Its own entry.** Add one unlabeled code entry `E<n>` to the queue, covering `old bug O<n>: <the bug in plain words>`, with `files` from the cause's files, its own `with` verification, and `run by` `sub-agent`. Its branch is `cross/plan-<id>-e<n>`, made from the Plan Branch, named as every unlabeled entry's branch is. Put its id in the `waits-for` of every `task` entry that needs that part, and of the ship entry. Every other entry starts as usual. In the log its last two fields are `fix E<n> · open`. (`principle-fix-root-causes`)
2. **Its builder.** A fresh builder runs `./handle-task.md` with the verdict's old-problem block as its instructions and `./bug-fix.md` as its playbook (`SKILL.md`, "Handle An Unlabeled Entry"). Its file list grows through `needs-files`. The fix rules of `./handle-task.md` apply: no limit, the Tried List, a fresh builder after a failed fix, and a `dead end` record at a Dead End. A fix entry that needs a file another running entry holds waits, as for any repair.
3. **Its own PR.** Once its own verification passed, the fix opens as one PR from its branch into the Plan Branch, in the fix-PR layout of `../templates/pr.md` (`## Old Bug PR`), titled `<plan id> fix(<scope>): <subject>`, with the `## Why` `Already broken before plan <id>. The plan needs it because <why>.` It goes through the PR Review like any PR (`./opening-a-pr.md`). `Mode` decides who merges it, as for a Task PR: in `Hands-on` the user merges it, and in `Hands-off` it is merged for them. Its commits never go into a Task's branch or Task PR. As soon as it is open, write a `news` record with its link ("Telling The User"). Once it is merged, the entry is `done`, the log says `fixed`, and the Tasks that waited for it start.
4. **Refused.** When the user closes that PR without merging, or says no to the fix (`./pr-events.md` notices it), write a `needs-human` record of kind `your choice`: `Plan <id> needs <the part>, which was already broken before it. What do you want instead?`, with a recommendation. The log says `asked Q<k> · open`, then `answered` once the user answers. Every entry that does not wait for the fix keeps building. (`principle-never-block-on-the-human`)

#### Old bug, not needed: a ticket, not a fix

It is not fixed in this run. It gets one ticket ("Tickets"), the user is told with a `news` record, and it is listed as Not checked ("Finishing"). In the log its last two fields are `ticket <link> · ticket made`.

#### Until a kind has its own way

* **`needed: no`:** nothing is fixed or repaired in this run. Its last two fields are `not checked · not checked`, and it is listed as Not checked ("Finishing").
* **`needed: yes`:** write a `needs-human` record of kind `your choice` under `## Needs human` in the queue file (`SKILL.md` step 3.2), with the next `Q<k>`: what is broken, the judge's proof, that the plan needs it and why, and a recommendation. Its last two fields are `asked Q<k> · open`, and `answered` once the user answers. Put the record in the ship entry's `waits-for`, so no Plan PR opens before the answer. Every entry that does not need that part keeps building. (`principle-never-block-on-the-human`)

### Tickets

(`principle-work-like-a-professional`)

1. **No second ticket.** Before making one, read the open issues labelled `old problem` (`gh issue list --label "old problem" --state open`). If one already describes the same cause, judged by reading it, with no fixed key, make none: link that one in `old-problems.md` as `ticket <link> (already open)`, and still write the `news` record with its link.
2. **Make it** with `gh issue create --label "old problem" --title "<title>" --body-file <file>`, from `../templates/old-problem-ticket.md`, in the project's GitHub repo. When the label is missing, create it first with the command in that template. The title is `Old bug: <what is broken, in plain words>`, `Bad test: <what it checks, in plain words>` or `Test can't run: <what it checks, in plain words>`. Its body has the six parts of the template, in order, written in plain words from the verdict.
3. **Without a remote, or without `gh`,** save the ticket as `plan/plan-<id>/tickets/O<n>.md`, with the same title and body. It is committed with `verdicts/` at wrap-up (`./shipping.md` step 1.0), and every place that would link it names that file.
4. **One cause, one ticket,** however many Checks it breaks.

### Telling The User

The user hears right away, through the records under `## Needs human` in the queue file, which the main agent shows as soon as `tools/run-questions` prints them, while everything else keeps building (`SKILL.md` step 1.4). (`principle-never-block-on-the-human`)

* A `needs-human` record of kind `your choice` (a refused fix) or `dead end` waits for an answer.
* A `news` record needs no answer and stops nothing. Write one as soon as an old bug's fix PR is open, and as soon as a ticket is made or found already open.

Both share the `Q<k>` numbering, so each is shown once. A `news` record never gets an `Answer` line, and nothing waits for it. It has this form:

```md
### Q<k> · O<n> · news
- **What happened:** <one line, in plain words>
- **Link:** <the PR, the ticket, or the local ticket file>
- **What you could do:** <one line, or "nothing">
- **What it needs from the user:** nothing
```

In the log, a `news` record about a ticket leaves the ticket in the last-but-one field; one about a fix PR leaves `fix E<n>` there.

### Finishing

1. **Not finished while a needed part is broken.** The ship entry waits for every old problem with `needed: yes` to be `fixed`, `repaired` or `answered`. Until then there is no Plan PR, as a stuck Task gets no PR.
2. **Never held up by what it doesn't need.** A Task's own verification, or the final verification, whose only failures are old problems with `needed: no` is `pass with old problems`. The Task is merged or opens its PR, and the plan goes on to ship. (`principle-never-block-on-the-human`)
3. **Not checked, first.** Every old problem with `needed: no` that is still not fixed or repaired at the end is one line:

   ```md
   Not checked: <what it checks, in plain words> · <why> · <the ticket link, or what you could do>
   ```

   For an old bug without a remote, the ticket link is the local file `plan/plan-<id>/tickets/O<n>.md`. These lines, in the order of `old-problems.md`, are the first lines of the Plan PR's `## Bad news` (`./shipping.md`), the first thing after the goal in the run's report (`SKILL.md` step 4.4), followed there by every line of `old-problems.md`, and, when a Task's own verification passed with one, lines of that Task PR's `## Bad news`, after any `Major change made without you:` line.
4. **An old bug fixed:** one line in the Plan PR's `## The tour`, after the Tasks: `Fixed on the way: <the bug, in plain words>, because <the Task> needed it · <PR link>`.
5. **Tickets:** one line each in the Plan PR's `## Not included`: `Old <bug | test problem>, not fixed because the plan doesn't need it: <ticket link>`.
