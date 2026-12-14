# Old Problems

## When To Use
Run by the Execution Agent whenever a verdict or a builder's report names an old problem, and at `SKILL.md` step 2.5. Another skill, such as `/cross-mode`, may follow the same rules.

## Description
An Old Problem is a Check failure the run did not cause, proven by the judge on the Baseline commit (`agents/cross-judge-chef/AGENT.md`, `## Old problems`). The Baseline commit is the first line of `plan/plan-<id>/verdicts/baseline.md`.

One question decides what happens to it: **does the plan need that part?** A part is a Needed Part when something the plan approved cannot be shown working while it is broken, or when a Task changes files in it. The judge answers, with one line why. When it is unclear, the answer is yes.

| What went wrong | The plan needs that part | It doesn't |
|---|---|---|
| The project already had a bug (`old bug`) | Fixed now, without asking, in its own entry and its own PR, before the Tasks that need it | Not fixed. One ticket, and the user is told when it is made |
| The Check itself is bad (`bad Check`) | Repaired by a Verification Handler and confirmed by a Check Review, with no limit. No message | One repair and one redo. If neither is approved: a ticket, and Not checked |
| Something outside stops the Check (`can't run`) | The user is asked right away (`only you`). The plan waits; the rest keeps building | Not checked. When only the user can sort it out, they are told right away what they could do |
| A finished plan's approved change made the Check wrong (`overtaken Check`) | One question for the whole run, which the plan does not wait for. The Check is Not checked until answered | The same |
| Still not passing at the end | The plan isn't finished. No Plan PR | It doesn't hold the plan up. The Plan PR says first what wasn't checked, and why |

An `overtaken Check` is proven another way, on the commit that changed what the Check demands and not only on the Baseline commit (`agents/cross-judge-chef/AGENT.md`, `## Old problems`, step 9). A failing old Check without that proof keeps one of the three other kinds.

## Steps

### At The Start

`SKILL.md` step 2.5, after `baseline.md` is saved and before the queue is made.

1. **Pick the Checks.** Take every Check whose `Kind` is `existing` and whose `Result` is `fail` in `baseline.md`. Leave out `guard` and `new` Checks, and every Check of a plan that is not finished yet (its plan label in the Coverage Map, or its folder `test/plan_<n>/`, and that plan's status). With none left, start no judge and write no `old-problems.md`.
2. **Start a fresh judge** (`cross-judge-chef`), on the model and effort `python3 <skill-dir>/../../tools/judge-model old-problems` prints (a `Model: judges` the user changed wins), described `judge · old-problems`, briefed `old problems at the start`, with the goal, the project root, the Baseline commit, the plan paths, the Coverage Map and the list of Checks. (`principle-fix-root-causes`)
3. **Check its verdict's file**, `plan/plan-<id>/verdicts/old-problems-start-<n>.md`, which the judge writes, as `./handle-verification.md`, "Verdict Files", says.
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

**Never switched off.** No Check is deleted, skipped, marked as expected to fail, loosened or left out of a run to get a build through. A Check changes only through a repair that a Check Review approved, and the builder never repairs one. The one exception is the user's answer to the question of "An overtaken Check": it may re-anchor or remove that Check, and nothing else may. (`principle-never-weaken-a-check`)

#### Old bug, needed: fixed now, without asking, apart from the Tasks

**One fix per cause.** Before step 1, take the `old-problems` Claim (`SKILL.md`, "Shared Jobs") and read `fixes.md`, the file `old-problems.fixes.md` in the folder `<git common dir>/cross/claims/`, one line per old bug being fixed on this computer: `<cause> · plan <id> · <entry branch>`. If a line of another plan names the same cause, judged by reading, release the Claim and make no entry of the step 1 kind. Wait for that entry's fix commit: its fix PR is open (`gh pr list --head <entry branch> --state open`), or, without a remote, its branch holds the commit. Then add one unlabeled code entry `E<n>` that takes the commit in with `git cherry-pick -x` from that branch, runs its own `with` verification on its own branch, opens no PR of its own, and is merged into the Plan Branch as any unlabeled code entry is. Name the other plan's PR in the Plan PR ("Finishing") and write the `news` record of step 3 with its link. If no fix commit is there 2 hours after you started waiting, write your own fix as step 1 says and replace that line. When no line names the cause, add the line for this entry, release the Claim, and go on with step 1.

1. **Its own entry.** Add one unlabeled code entry `E<n>` to the queue, covering `old bug O<n>: <the bug in plain words>`, with `files` from the cause's files, its own `with` verification, and `run by` `sub-agent`. Its branch is `cross/plan-<id>-e<n>`, made from the Plan Branch, named as every unlabeled entry's branch is. Put its id in the `waits-for` of every `task` entry that needs that part, and of the ship entry. Every other entry starts as usual. In the log its last two fields are `fix E<n> · open`. (`principle-fix-root-causes`)
2. **Its builder.** A fresh builder runs `./handle-task.md` with the verdict's old-problem block as its instructions and `./bug-fix.md` as its playbook (`SKILL.md`, "Handle An Unlabeled Entry"). Its file list grows through `needs-files`. The fix rules of `./handle-task.md` apply: no limit, the Tried List, a fresh builder after a failed fix, and a `dead end` record at a Dead End. A fix entry that needs a file another running entry holds waits, as for any repair.
3. **Its own PR.** Once its own verification passed, the fix opens as one PR from its branch into the Plan Branch, in the fix-PR layout of `../templates/pr.md` (`## Old Bug PR`), titled `<plan id> fix(<scope>): <subject>`, with the `## Why` `Already broken before plan <id>. The plan needs it because <why>.` It goes through the PR Review like any PR (`./opening-a-pr.md`). `Mode` decides who merges it, as for a Task PR: in `Hands-on` the user merges it, and in `Hands-off` it is merged for them. Its commits never go into a Task's branch or Task PR. As soon as it is open, write a `news` record with its link ("Telling The User"). Once it is merged, the entry is `done`, the log says `fixed`, and the Tasks that waited for it start.
4. **Refused.** When the user closes that PR without merging, or says no to the fix (`./pr-events.md` notices it), write a `needs-human` record of kind `your choice`: `Plan <id> needs <the part>, which was already broken before it. What do you want instead?`, with a recommendation. The log says `asked Q<k> · open`, then `answered` once the user answers. Every entry that does not wait for the fix keeps building. (`principle-never-block-on-the-human`)

#### Old bug, not needed: a ticket, not a fix

It is not fixed in this run. It gets one ticket ("Tickets"), the user is told with a `news` record, and it is listed as Not checked ("Finishing"). In the log its last two fields are `ticket <link> · ticket made`.

#### Bad Check, needed: repaired without asking

1. **Its own entry.** Add one unlabeled code entry `E<n>` covering `repair Check O<n>: <what makes it unreliable>`, with an empty `files`, its own `with` verification, and `run by` `sub-agent`, on its branch `cross/plan-<id>-e<n>`. Put its id in the `waits-for` of every `task` entry that needs that part, and of the ship entry. In the log its last two fields are `repair E<n> · open`.
2. **Its builder never touches the Check.** Its one Actionable Item, the verdict's old-problem block, changes the Verification Layer, so the builder starts a fresh Verification Handler (`./handle-task.md` step 4.1), which changes only what makes the Check unreliable. Plan 34's Check Review confirms that the Check still demands the same thing. A rejected repair is undone and redone by a fresh Verification Handler, each as one Tried line. There is no limit. (`principle-never-weaken-a-check`, `principle-maker-never-has-the-last-word`)
3. **Its own verification** runs the repaired Check twice. The entry opens no PR and merges into the Plan Branch as any unlabeled code entry does. The user gets no message: the log says `repaired`, and the Plan PR lists it ("Finishing").
4. **At a Dead End** the builder reports `needs-human` of kind `dead end`, and the plan waits for the answer.

#### Bad Check, not needed: one repair, then a ticket

The same entry, but no other entry waits for it except the final verification. Its builder starts one Verification Handler and, only if the Check Review rejects its repair, one redo. If no repair is approved, or the repaired Check still changes its result over two runs, the entry ends `done` with every repair commit undone and reports `repair not approved`. Then the Check gets a ticket `Bad test: …` ("Tickets"), whose `## Why it wasn't fixed now` names the repairs tried and why they were not approved, the user is told with a `news` record, and it is listed as Not checked. In the log its last two fields are `ticket <link> · ticket made`, or `repair E<n> · repaired` when a repair was approved. (`principle-never-weaken-a-check`)

#### A Check of something the project no longer has

When the judge proves an `overtaken Check` instead, this does not apply: see below. When the judge says `cannot be repaired: <what is gone>` and the plan's What Changes From Before does not list that removal, no repair is tried, because a repair must demand the same thing. If the part is needed, write a `needs-human` record of kind `dead end` at once, with the judge's proof, and put it in the ship entry's `waits-for`, and in the final verification's (`../SKILL.md` step 3.2, "The final verification waits for the PR's questions"); the log says `asked Q<k> · open`. If not, it gets one ticket `Bad test: …` for the cause, listing every Check it breaks, and is Not checked. (`principle-never-weaken-a-check`)

#### An overtaken Check: one question, the plan doesn't wait

1. **Only with the judge's proof.** The Check passes on the parent of the commit and fails on the commit, and the commit is inside a finished (`done`) plan's approved scope. The verdict names the Check, the plan and the commit. Without that proof the Check is an old bug, a bad Check or can't run, as above.
2. **Never twice.** The judge reads the Coverage Map history first. A Check with a `by answer <record>` row is not asked about again: its log line says `answered Q<k>`, and it is listed as Not checked.
3. **One question per run.** Write one `needs-human` record of kind `overtaken Checks` (`SKILL.md`, "Overtaken Checks"), listing every Overtaken Check the run found, each with its plan, its commit and three answers: re-anchor, remove, keep red. Put it in no `waits-for`. The log lines say `needed: no`, `asked Q<k> · not checked`. (`principle-never-block-on-the-human`)
4. **No answer, no change.** Until the user answers, no Check is re-anchored or removed. Each stays red and is listed as Not checked, and a later run asks again.
5. **An answer is carried out** by a Verification Handler, as `SKILL.md` step 4 says. The log line says `answered`.

#### Can't run, needed: asked right away

Write a `needs-human` record of kind `only you` ("Telling The User"), saying what stops the Check, what only the user can do, such as "sign in to Google Calendar in the test browser", and that the plan waits for it. Put it in the ship entry's `waits-for`, in the final verification's (`../SKILL.md` step 3.2, "The final verification waits for the PR's questions"), and in the `waits-for` of every `task` entry that needs that part. Everything else keeps building. When nobody can sort it out now, such as an outside service that is down, the same record asks whether to wait or what to do instead. In the log its last two fields are `asked Q<k> · open`. (`principle-never-block-on-the-human`)

After the answer, start a fresh judge for that Check only, on the Plan Branch's tip, started as step 2 of "At The Start" starts one. If it passes, the log says `answered`. If it still can't run, write a new `only you` record.

#### Can't run, not needed: Not checked

It is listed as Not checked, and the plan does not wait. When only the user can sort it out, write a `news` record that says what they could do; the log says `told Q<k> · not checked`. With nothing the user can do, such as an outside server that is down, there is no record. It gets a ticket `Test can't run: …` only when something in the project must change for the Check to run, and then its `## Why it wasn't fixed now` says what must change. A Check that can't run because something of the layer is missing, such as a fixture never committed, is a `bad Check`, not `can't run`.

### Tickets

(`principle-work-like-a-professional`)

1. **No second ticket.** Take the `old-problems` Claim (`SKILL.md`, "Shared Jobs") for steps 1 and 2 only, and release it as soon as the ticket exists or is found. When it is owned, take it again every 10 seconds for up to 2 minutes, then keep the ticket for the next wake-up and go on with every entry that does not need it. Read the open issues labelled `old problem` (`gh issue list --label "old problem" --state open`). If one already describes the same cause, judged by reading it, with no fixed key, make none: link that one in `old-problems.md` as `ticket <link> (already open)`, and still write the `news` record with its link.
2. **Make it** with `gh issue create --label "old problem" --title "<title>" --body-file <file>`, from `../templates/old-problem-ticket.md`, in the project's GitHub repo. When the label is missing, create it first with the command in that template. The title is `Old bug: <what is broken, in plain words>`, `Bad test: <what it checks, in plain words>` or `Test can't run: <what it checks, in plain words>`. Its body has the six parts of the template, in order, written in plain words from the verdict.
3. **Without a remote, or without `gh`,** save the ticket as `plan/plan-<id>/tickets/O<n>.md`, with the same title and body. It is committed with `verdicts/` at wrap-up (`./shipping.md` step 1.0), and every place that would link it names that file.
4. **One cause, one ticket,** however many Checks it breaks.

### Telling The User

The user hears right away, through the records under `## Needs human` in the queue file, which the main agent shows as soon as `tools/run-questions` prints them, while everything else keeps building (`SKILL.md` step 1.4). (`principle-never-block-on-the-human`)

* A `needs-human` record of kind `overtaken Checks` ("An overtaken Check") asks for an answer for each Check and stops nothing.
* A `needs-human` record of kind `only you` ("Can't run, needed"), `dead end` ("Bad Check, needed" and "A Check of something the project no longer has") or `your choice` (a refused fix) waits for an answer.
* A `news` record needs no answer and stops nothing. Write one as soon as an old bug's fix PR is open, as soon as a ticket is made or found already open, and for a Check the plan doesn't need that only the user can get running.
* A repaired Check gets no record: only the Check was bad.

Both share the `Q<k>` numbering, so each is shown once. A `news` record never gets an `Answer` line, and nothing waits for it. It has this form:

```md
### Q<k> · O<n> · news
- **What happened:** <one line, in plain words>
- **Link:** <the PR, the ticket, or the local ticket file>
- **What you could do:** <one line, or "nothing">
- **What it needs from the user:** nothing
```

An `only you` record has the fields of `SKILL.md` step 3.2's record, with `What only you can do: <one thing>` in place of `What was tried`, and `Does the plan wait: yes, because <why the plan needs it>`:

```md
### Q<k> · O<n> · only you
- **Actionable Item:** none
- **Failed requirement:** <the item the plan needs it for>
- **What the judge observed:** <what stops the Check>
- **What only you can do:** <one thing, such as "sign in to Google Calendar in the test browser">
- **Why it is stuck:** <why nobody but the user can sort it out>
- **Does the plan wait:** yes, because <why the plan needs it>
- **What it needs from the user:** <"done" once it is sorted out, or whether to wait or what to do instead>
- **Recommendation:** <the pick a top professional would make, and why>
```

In the log, a `news` record about a ticket leaves the ticket in the last-but-one field; one about a fix PR leaves `fix E<n>` there.

### Finishing

1. **Not finished while a needed part is broken.** The ship entry waits for every old problem with `needed: yes` to be `fixed`, `repaired` or `answered`. Until then there is no Plan PR, as a stuck Task gets no PR.
2. **Never held up by what it doesn't need.** A Task's own verification, or the final verification, whose only failures are old problems with `needed: no` is `pass with old problems`. The Task is merged or opens its PR, and the plan goes on to ship. (`principle-never-block-on-the-human`)
3. **Not checked, first.** Every old problem with `needed: no` that is still not fixed or repaired at the end is one line:

   ```md
   Not checked: <what it checks, in plain words> · <why> · <the ticket link, or what you could do>
   ```

   For an old bug without a remote, the ticket link is the local file `plan/plan-<id>/tickets/O<n>.md`, and for an overtaken Check it is `answer Q<k>`. These lines, in the order of `old-problems.md`, are the first lines of the Plan PR's `## Bad news` (`./shipping.md`), the first thing after the goal in the run's report (`SKILL.md` step 4.4), followed there by every line of `old-problems.md`, and, when a Task's own verification passed with one, lines of that Task PR's `## Bad news`, after any `Major change made without you:` line.
4. **An old bug fixed:** one line in the Plan PR's `## The tour`, after the Tasks: `Fixed on the way: <the bug, in plain words>, because <the Task> needed it · <PR link>`.
5. **Tickets:** one line each in the Plan PR's `## Not included`: `Old <bug | test problem>, not fixed because the plan doesn't need it: <ticket link>`.
6. **Only the Check was bad: no message.** Each repaired Check is one line in the Plan PR's `## Checked together`: `Repaired: <what it checks, in plain words>. It was unreliable because <why>; a second agent confirmed it still checks the same thing.`
