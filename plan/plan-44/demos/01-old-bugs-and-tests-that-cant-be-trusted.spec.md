# Spec: Old bugs and tests that can't be trusted

The full text behind `01-old-bugs-and-tests-that-cant-be-trusted.slides.html`. Every rule and every example row is a requirement of plan 44. Rule numbers are used by the plan, its Sub-plans and the other demos.

Words used here: the **builder** is the Execution Sub-agent of an entry (`cross-execute-sub-chef`). The **Execution Agent** is `cross-execute-chef`. The **main agent** is the chat the user typed `/cross-execute` in. The **judge** is `cross-judge-chef`. The **Baseline commit** is the commit on the first line of `plan/plan-<id>/verdicts/baseline.md`: the Plan Branch with the layer built, before any work. **Mode**, `Hands-on` and `Hands-off` are plan 38's. The **Tried List**, `needs-files`, the `## Needs human` record and `tools/run-questions` are plan 42's. The **Check Review** is plan 34's. The PR parts (`## Bad news`, `## The tour`, `## Checked together`, `## Not included`) and the fix-PR layout are plan 36's.

The slides: 1 today and after · 2 the one question · 3 how the judge tells old from new (rules 1 to 6) · 4 an old bug the plan needs (rules 10 to 12) · 5 a ticket (rules 13, 20 to 23) · 6 a bad test (rules 14, 15, 18, 19) · 7 something outside (rules 16, 17) · 8 when you hear (rule 24) · 9 found in the middle of a Task (rules 31 to 33) · 10 the final PR (rules 25 to 28) · 11 what never happens, and the proof · 12 the Tasks.

An **Old Problem** is a Check failure that the run did not cause. It is in a **Needed Part** when the plan cannot be shown working without that part.

## Behaviors

- **Given** a Check that was already failing in `baseline.md`, **when** the run starts, **then** a fresh judge proves on the Baseline commit that it fails the same way, says what is wrong and whether the plan needs that part, and the Execution Agent writes one line in `old-problems.md` before any Task starts.
- **Given** an old bug in a part the plan needs, **when** the queue is made, **then** it gets its own entry on its own branch, fixed without asking, and every Task that needs that part waits for it while the others start.
- **Given** an old bug fix that passed its own verification, **when** it is ready, **then** it opens as its own PR into the Plan Branch, never inside a Task PR, and the user is told right away with a `news` record.
- **Given** an old bug fix PR in `Hands-on`, **when** the user closes it without merging, **then** they are asked, as `your choice`, what they want instead, and everything that does not need that part keeps building.
- **Given** an old bug in a part the plan does not need, **when** no open ticket describes the same cause, **then** it is not fixed, one ticket is made in the project's GitHub repo, and the user is told right away with a `news` record.
- **Given** several Checks that fail because of one cause, **when** the judge finds the cause, **then** they are one old problem, with one fix or one ticket.
- **Given** a bad Check in a part the plan needs, **when** it is repaired, **then** a fresh Verification Handler made the repair, a fresh Check Review approved it as demanding the same thing, the user got no message, and the Plan PR's `## Checked together` lists it.
- **Given** a bad Check in a part the plan does not need, **when** one repair and, after a rejection, one redo are not approved, **then** it gets a ticket and is listed as Not checked, and the plan goes on.
- **Given** a Check that something outside the project stops from running, **when** the plan needs that part, **then** the user is asked right away with an `only you` record, the plan does not open its Plan PR until it is sorted out, and everything else keeps building.
- **Given** a Task's own verification whose only failures are old problems the plan does not need, **when** the builder gets the verdict, **then** the Task passes, and its report and Task PR list them as Not checked.
- **Given** a Task's verification that finds an old problem in a part the plan needs, **when** the builder gets the verdict, **then** it reports `old problem`, its entry waits for the new old-problem entry, and the same builder is resumed afterwards and takes in the Plan Branch.
- **Given** a finished plan with old problems it does not need, **when** the final verification has no other failure, **then** the result is `pass with old problems`, the Plan PR opens, and its `## Bad news` starts with one `Not checked:` line each.
- **Given** an old problem in a part the plan needs that is not yet fixed, repaired or answered, **when** everything else is done, **then** no Plan PR is opened.
- **Given** any old problem, **when** the run ends, **then** the user has heard of it: by a `news` or `only you` record, or by a line in a PR, and the run's report lists every line of `old-problems.md`.

## Rules

### Telling an old problem from the run's own

1. **Old.** A failure is old only with proof: the judge shows the same failure on the Baseline commit, in a detached throwaway worktree, and gives the command and its output. For a Check that existed before the run, it runs that Check there. For a Check the run added, it shows the broken behavior at the cause with a throwaway command there, and the cause is in lines `git diff <Baseline commit>` does not touch (rule 33). Without such proof the failure is the run's own, and plan 42's fix loop deals with it.
2. **Three kinds.** An old problem is one of:
   * `old bug`: the project is wrong, including a project that only works sometimes;
   * `bad Check`: the Check is wrong. Its result changes with nothing changed because of the Check itself, it cannot reach code that moved before the run, something of the layer it needs is missing, or it checks something the project no longer has;
   * `can't run`: something outside the project and its layer stops it, such as a sign-in, a secret, a paid or outside service, or a tool only the user can install.
   The judge first prepares the run the way the README or the verify skill says, such as installing dependencies or starting a server. Only what is left after that counts as `can't run`.
3. **Run once more.** A failing Check is run once more only to see whether its result changes, as the judge's step 6 does today. It is never run until it passes.
4. **Needed.** For every old problem the judge says `needed: yes` or `needed: no`, with one line why. A part is needed when an item the plan or a Task approved (a `Final Verification` item, a demo, a must-have) cannot be shown working while that part is broken, or when the cause is in a file on a Task's file scope. When it is unclear, it is `needed: yes`.
5. **One cause, one old problem.** Failures with the same cause (the same file and line, or the same outside reason) are one old problem, listed with every Check it breaks.
6. **The verdict.** In plan 36's verdict format, each failure block gains `old: no`, or `old: yes · proof: <command on the Baseline commit and its output> · kind: <old bug | bad Check | can't run> · needed: <yes | no> · <why>`. The verdict gains the line `- **Old problems:** <one per cause: kind · needed · the Checks · the cause, or "none">`, and `Result` gains `pass with old problems`: every failure is old and not needed.

### Where old problems are found

7. **At the start.** After `baseline.md` is saved (`/cross-execute` step 2.4), when any `existing` Check is `fail`, the Execution Agent starts a fresh judge briefed "old problems at the start" with those Checks, before it makes the queue. A `guard` or `new` Check, and a Check of a plan that is not finished yet, is not an old problem. The verdict is saved as `plan/plan-<id>/verdicts/old-problems-start.md`.
8. **The log.** The Execution Agent writes every old problem to `plan/plan-<id>/old-problems.md`, which only it writes and which is committed with `verdicts/` at wrap-up. One line each, only ever added to, except its last field, which is updated:
   `- O<n> · <date> · <kind> · needed: <yes | no> · <the Checks> · <the cause or the outside reason> · <fix E<n> | repair E<n> | ticket <link> | asked Q<k> | told Q<k> | not checked> · <open | fixed | repaired | ticket made | answered | not checked>`
9. **Later.** An old problem found at a Task's own verification, at a verification point inside a Task, or at the final verification is added in the same way, from the builder's `**Old problems:**` report line (rule 31) or the verdict.

### What happens to each

10. **Old bug, needed: fixed now, without asking, apart from the Tasks.** The Execution Agent adds one unlabeled code entry, `E<n>` covering `old bug O<n>: <the bug in plain words>`, on its branch `cross/plan-<id>-e<n>` from the Plan Branch, named as every unlabeled entry's branch is. A fresh builder runs `handle-task.md` with the verdict's block as its instructions and `bug-fix.md`, with the cause's files as its file list, which grows through `needs-files`. Every entry whose Task needs that part gets it in its `waits-for`; every other entry starts as usual. Plan 42's fix rules apply: no limit, the Tried List, a fresh builder after a failed fix, and a Dead End question.
11. **Its own PR.** Once its own verification passed, the fix opens as one PR from its branch into the Plan Branch, in plan 36's fix-PR layout, titled `<plan id> fix(<scope>): <subject>`. Its `## Why` says `Already broken before plan <id>. The plan needs it because <why>.` In `Hands-on` the user merges it, as a Task PR. In `Hands-off` it is merged for them, as plan 38 merges Task PRs. Its commits never go into a Task's branch or Task PR.
12. **Refused.** If the user closes that PR without merging, or says no to it, the Execution Agent writes a `needs-human` record of kind `your choice`: `Plan <id> needs <the part>, which was already broken before it. What do you want instead?`, with a recommendation. Everything that does not need that part keeps building.
13. **Old bug, not needed: a ticket, not a fix.** It is not fixed in this run. It gets one ticket (rules 20 to 23) and is listed as Not checked (rule 25).
14. **Bad Check, needed: repaired without asking.** The Execution Agent adds one unlabeled code entry, `E<n>` covering `repair Check O<n>: <what makes it unreliable>`, on its branch `cross/plan-<id>-e<n>`. Its one Actionable Item changes the Verification Layer, so its builder starts a fresh Verification Handler (`handle-task.md` step 4.1) and never touches the Check itself. Plan 34's Check Review confirms that the Check still demands the same thing; a rejected repair is undone and redone by a fresh Verification Handler. The entry's own verification runs the repaired Check twice. Every entry whose Task needs that part waits for it. There is no limit; at a Dead End the record has kind `dead end`, and the plan waits for the answer.
15. **Bad Check, not needed: one repair, then a ticket.** The same entry, but with one Verification Handler and, only if the Check Review rejects its repair, one redo. If no repair is approved, or the repaired Check still changes its result, the entry ends `done` with the repair undone, the Check gets a ticket and is listed as Not checked. No other entry waits for it except the final verification.
16. **Can't run, needed: asked right away.** The Execution Agent writes a `needs-human` record of kind `only you`, saying what stops the Check, what only the user can do (such as "sign in to Google Calendar in the test browser"), and that the plan waits for it. Everything else keeps building. When nobody can sort it out now, such as an outside service that is down, the same record asks whether to wait or what to do instead. After the answer, a fresh judge runs the Check again.
17. **Can't run, not needed: Not checked.** It is listed as Not checked. When only the user can sort it out, they are told right away with a `news` record that says what they could do; the plan does not wait. It gets a ticket only when something in the project must change for the Check to run.
18. **Never switched off.** No Check is deleted, skipped, marked as expected to fail, loosened or left out of a run to get a build through. A Check changes only through a repair that a Check Review approved.
19. **A Check of something the project no longer has,** when the plan's What Changes From Before does not list it, is a bad Check that cannot be repaired, because a repair must demand the same thing. If the part is needed, the user is asked at once, kind `dead end`; if not, it gets a ticket and is Not checked.

### Tickets

20. **The ticket** is a GitHub issue in the project's repo, made by the Execution Agent with `gh issue create`, from `skills/cross-execute/templates/old-problem-ticket.md`, with the label `old problem`, which is created if missing. Its title is `Old bug: <what is broken, in plain words>`, `Bad test: <what it checks, in plain words>` or `Test can't run: <what it checks, in plain words>`.
21. **Its body** has, in order: `## What's broken` (plain words), `## How to see it` (the judge's command on the Baseline commit and its output), `## Cause` (file and line, or "not proven"), `## Checks that catch it` (each in plain words), `## Why it wasn't fixed now` (`Plan <id>, <title>, doesn't need this part: <why>`, or the repair that was tried and why it was not approved), and `## Found` (the date, the plan and the Baseline commit).
22. **No second ticket.** Before making one, the Execution Agent reads the open issues labelled `old problem`. If one already describes the same cause, it makes none, links that one in `old-problems.md`, and writes `ticket <link> (already open)`.
23. **Without a remote, or without `gh`,** the ticket is saved as `plan/plan-<id>/tickets/O<n>.md` with the same title and body, committed with `verdicts/`, and every place that would link it names that file.

### When the user hears

24. **Right away,** through plan 42's records, which the main agent shows as soon as `tools/run-questions` prints them, while everything else keeps building:
    * a `needs-human` record of kind `only you` (rule 16), `dead end` (rules 14 and 19) or `your choice` (rule 12), which waits for an answer;
    * a `news` record, which needs no answer and stops nothing: as soon as an old bug's fix PR is open (rule 11), as soon as a ticket is made or found already open (rule 22), and for a Check the plan doesn't need that only the user can get running (rule 17).
    Both share the `Q<k>` numbering, so each is shown once. A `news` record has this form:
    ```md
    ### Q<k> · O<n> · news
    - **What happened:** <one line, in plain words>
    - **Link:** <the PR, the ticket, or the local ticket file>
    - **What you could do:** <one line, or "nothing">
    - **What it needs from the user:** nothing
    ```
    An `only you` record has plan 42's fields, with `What only you can do` in place of `What was tried` and `Does the plan wait: yes, because <why the plan needs it>`.
25. **Not checked, first.** Every old problem the plan does not need that is still not fixed or repaired at the end is one line `Not checked: <what it checks, in plain words> · <why> · <the ticket link, or what you could do>`. These lines are the first lines of the Plan PR's `## Bad news`, the first thing after the goal in the run's report, and, when a Task's own verification passed with one, lines of that Task PR's `## Bad news`, after plan 42's `Major change made without you:` line.
26. **Only the Check was bad: no message.** Each repaired Check is one line in the Plan PR's `## Checked together`: `Repaired: <what it checks, in plain words>. It was unreliable because <why>; a second agent confirmed it still checks the same thing.`
27. **An old bug fixed:** one line in the Plan PR's `## The tour`, after the Tasks: `Fixed on the way: <the bug, in plain words>, because <the Task> needed it · <PR link>`.
28. **Tickets:** one line each in the Plan PR's `## Not included`: `Old <bug | test problem>, not fixed because the plan doesn't need it: <ticket link>`.

### Finishing

29. **Not finished while a needed part is broken.** The ship entry waits for every old problem with `needed: yes` to be `fixed`, `repaired` or `answered`. Until then there is no Plan PR, as plan 36 gives a stuck Task no PR.
30. **Never held up by what it doesn't need.** A Task's own verification, or the final verification, whose only failures are old problems with `needed: no` is `pass with old problems`. The Task is merged or opens its PR, and the plan goes on to ship.

### Inside a Task

31. **Not needed.** The builder treats them as passed for its item, and its report gains `- **Old problems:** <one line each, from the verdict, or "none">`. The Execution Agent adds them to the log and acts as rules 13, 15 and 17 say.
32. **Needed.** The builder stops that item and reports `old problem` with the verdict's block, as it reports `needs-files`. The Execution Agent adds the entry of rule 10, 14 or the record of rule 16, makes this entry wait for it, and resumes the same builder once it is `done` or answered. The builder takes in the Plan Branch and runs a new verification of the item. The builder never fixes an old bug or repairs a Check inside its own Task.
33. **A new Check that shows an old bug.** When a Check the run added fails because of a cause the run did not touch, the judge proves it as rule 1 says, with a throwaway command on the Baseline commit, such as calling the cancel function and printing that the spot is still taken. It is then an old bug like any other.

### Principles

34. Every step this plan changes names the principle it follows, on its `Principles:` line or in brackets at the end of its sentence: `principle-fix-root-causes` (rules 1, 5, 10), `principle-never-weaken-a-check` (rules 14, 15, 18, 19), `principle-maker-never-has-the-last-word` (rules 14, 32), `principle-never-block-on-the-human` (rules 16, 24, 30) and `principle-work-like-a-professional` (rules 4, 20 to 22).

## Examples

The plan adds a waiting list to a booking app: when someone cancels, the first person waiting gets the spot. Task 7.1 lets people join the waiting list. Task 7.2 gives the spot to the first person and emails them.

| Situation | What happens |
|---|---|
| "cancelling frees the spot" was failing in `baseline.md`; Task 7.2 needs it | O1, old bug, needed. E1 fixes it on `cross/plan-7-e1`; Task 7.2 waits for E1 while Task 7.1 builds. When E1's PR opens, the user sees `Q1 · O1 · news`. The Plan PR's tour ends with `Fixed on the way: cancelling didn't free the spot, because Task 7.2 needed it · <PR link>` |
| The user closes E1's PR | `Q2 · E1 · your choice`: "Plan 7 needs cancelling, which was already broken before it. What do you want instead?" Task 7.1 keeps building |
| "a profile photo uploads" and "a profile photo shows in the header" both fail; one cause in `src/upload.js:31` | O2, old bug, not needed, one old problem with two Checks. One ticket `Old bug: profile photos don't upload`; `Q3 · O2 · news`. The Plan PR's `## Bad news` starts `Not checked: a profile photo uploads, and shows in the header · already broken, and this plan doesn't use photos · <ticket>` |
| An open issue labelled `old problem` already says profile photos don't upload because of `src/upload.js:31` | No new ticket; O2's line says `ticket <link> (already open)`; the user still gets a `news` record with that link |
| "the confirmation email is sent" fails one time and passes the other, because it waits a fixed second | O3, bad Check, needed. E2 repairs it through a Verification Handler; a Check Review approves it. No message. `## Checked together`: `Repaired: the confirmation email is sent. It was unreliable because it waited a fixed second; a second agent confirmed it still checks the same thing.` |
| "the calendar syncs" can't run: the Google sign-in in the test browser expired; the plan doesn't touch the calendar | O4, can't run, not needed. `Q4 · O4 · news` with "What you could do: sign in to Google Calendar in the test browser". No ticket. Not checked |
| The same, but the waiting list adds the new booking to the calendar | `Q4 · O4 · only you`; no Plan PR until the user answers "done"; then a fresh judge runs it again |
| 67 Checks open files that were deleted the day before; the plan needs none of them | One old problem per cause, here one: bad Check that can't be repaired (rule 19), not needed. One ticket `Bad test: 67 tests open files that were deleted` listing them, and one Not checked line |
| An old Check of a part the plan doesn't need is unreliable; the first repair widens a timeout and is rejected, the redo is rejected too | E3 ends `done` with nothing changed; one ticket `Bad test: …`; Not checked |
| Task 7.2's new Check "the first person waiting gets the spot" fails because cancelling never frees it, and no older Check covers cancelling | The judge prints, on the Baseline commit, that the spot is still taken after a cancel; O5, old bug, needed. The builder reports `old problem`; E4 fixes it; the same builder resumes after E4 is merged |
| A Check fails after Task 7.1 and passes on the Baseline commit | Not old. Plan 42's fix loop |
| The project has no GitHub remote | The ticket is `plan/plan-7/tickets/O2.md`, and the Not checked line names that file |

## Not shown in the demo

- How the judge proves "old" for every kind of project: its choice of command, within rule 1.
- How the main agent shows a `news` record: the same way as any record, word for word; it passes nothing back.
- Repairing a single bad Check when no plan is being built: [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96).
- What the four signs of the Layer View show for these Checks: plan 39.
- Slide 10 shows only the Plan PR's parts this plan adds lines to; plan 36's other parts are left out.
