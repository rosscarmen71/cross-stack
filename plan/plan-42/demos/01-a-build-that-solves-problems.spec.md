# Spec: A build that solves problems

The full text behind `01-a-build-that-solves-problems.slides.html`. Every rule and every example row is a requirement of plan 42. Rule numbers are used by the plan and its Sub-plans.

Words used here: the **builder** is the Execution Sub-agent of a Task (`cross-execute-sub-chef`). The **Execution Agent** is `cross-execute-chef`. The **main agent** is the chat the user typed `/cross-execute` in. **Mode** is plan 38's Run Setting, `Hands-on` (default) or `Hands-off`. A **Handover block** and step 8 "When You Take Over" are plan 40's.

## Behaviors

- **Given** a verification point whose verdict is `problem`, **when** the builder fixes it and the next verdict shows the same failures, **then** the fix is undone with `git revert`, its Tried line ends `undone`, and the builder reports `handover` with reason `failed fix`, so that a fresh builder makes the next fix.
- **Given** a fresh builder taking over after a failed fix, **when** it starts, **then** it reads the Tried List from the Handover block, goes on in the fix loop at the same verification point with the last verdict, and its first fix differs from every Tried line in the cause it addresses or in its approach.
- **Given** two Tried lines marked `undone` that rest on the same assumption, **when** a third fix is about to start, **then** the builder first tests that assumption with runtime evidence and adds `assumption tested: <assumption> · <held or wrong> · <evidence>` to the Tried List.
- **Given** nothing new left to try on a failing part, **when** the part has not yet been planned another way, **then** the builder plans it a different way that keeps everything fixed (rule 13), adds `replanned: <the new way>` to the Tried List, and builds it.
- **Given** a replanned part that failed too, **when** nothing new is left to try, **then** the builder reports `needs-human` of kind `dead end`, and the user sees the record in the chat while every entry that does not wait for it keeps building.
- **Given** a builder with proof that the item cannot be done (a command and its output), **when** it reports, **then** the record has kind `can't be done` and holds the proof, and no plan, Sub-plan or Check text has changed.
- **Given** the user's answer to a `needs-human` record, **when** the Execution Agent gets it, **then** it starts a fresh builder with the record, the answer and the Tried List, never the agent that asked.
- **Given** a repair that needs a file outside the Task's file list, **when** no rule of 20 stops it, **then** the Execution Agent adds the file to the entry's file list, resumes the same builder, and the Task PR's `## Choices made for you` says "Also changed `<file>`, which the plan didn't list, because <why>".
- **Given** a repair that needs a file on the file list of another Task of the same plan that is running, **when** the builder reports `needs-files`, **then** its entry waits until that Task is `done` or `In Review`, and only then gets the file and goes on.
- **Given** a repair that needs a file on the file list of a Task of the same plan that has not started, **when** the builder reports `needs-files`, **then** it gets the file right away and the other Task now waits for this one.
- **Given** a Major Change the plan did not settle, **when** the Mode is `Hands-on`, **then** the builder reports `needs-human` of kind `major change` with its recommendation, and everything not waiting for it keeps building.
- **Given** a Major Change the plan did not settle, **when** the Mode is `Hands-off`, **then** the builder makes the pick a top professional would make, and the first line of the Task PR's `## Bad news` is `Major change made without you: <what> · <why> · <how to undo it>`.
- **Given** a step that cannot be undone, such as deleting data, **when** the Mode is either one, **then** the builder asks first, with a record of kind `can't be undone`.
- **Given** a design that does not work and would change something that is fixed, **when** another way keeps it, **then** the build takes that way and says so under `## Choices made for you`.
- **Given** an older Check, not listed in the plan's What Changes From Before, that the judge says contradicts the plan, **when** the builder gets the verdict, **then** a fresh builder first looks for a way that keeps both, and asks with kind `older behavior` only with proof that there is none.
- **Given** a choice the plan leaves open, **when** it is not a Major Change, **then** the builder picks what a top professional would, as long as it fits the plan, in either Mode, and lists it with one line why.
- **Given** a design choice that other parts depend on and the plan left open, **when** the builder reaches it, **then** it follows `skills/cross-design/playbooks/when-an-agent-asks.md` itself and builds the answer, unless the answer carries the flag "different from what you approved".
- **Given** a decision that a saved prototype already answers, **when** the builder reaches it, **then** it reuses that prototype's decision and builds nothing throwaway for it.
- **Given** the second fix of the same kind of mistake, **when** the Execution Agent records it, **then** it starts a guard entry whose PR goes into the branch the run started from, and the plan does not wait for it.
- **Given** a finished plan with several Tasks, **when** its final verification passes, **then** the Execution Agent decides whether a test team would test it better than one checker, and the Plan PR says how many testers ran and why, or that none did.

## Rules

### Fixes

1. **No limit.** There is no `Fix attempts` Run Setting. Nothing in `/cross-execute`, its agents or its guides counts fixes or stops after a number of them. A send-back by a Check Review (plan 34), a PR Review (plan 36) or the judge's hunt (plan 40), and the repair of a `flaky Check` or `moved code`, are one more line in the Tried List, never a count.
2. **Prove the cause first.** Every fix starts by proving, with runtime evidence, the mechanism that causes the failure (`bug-fix.md` steps 1 and 2). It then makes the smallest change, everywhere the same fault appears: every place in the Task's files, and, through rule 19, any place outside them.
3. **The Tried List.** Each fix, test of an assumption or replanning adds one line:
   `<n>. <what changed> · cause: <the cause it addressed> · assumption: <what it takes for granted> · judge saw: <what the next verdict showed> · kept | undone`.
   The list belongs to the entry. It is in every Handover block, every `needs-human` record and every brief of a fresh agent for that entry, and it is never shortened.
4. **A fix that helped** (a pass, fewer failures, or a different problem) is kept, and the same builder goes on.
5. **A fix that did not help** (the same failures) is undone with `git revert`, and the builder reports `handover` with reason `failed fix`. Its Handover block says `after a failed fix, at <the revert commit>, verdict problem`, and holds the last verdict and the Tried List. The Execution Agent starts a fresh builder, as plan 40 does for any `handover`. The fresh builder goes on in the fix loop at the same verification point, and its first fix must differ from every Tried line in the cause it addresses or in its approach.
6. **Test the assumption.** When two lines marked `undone` rest on the same assumption, no third fix starts until that assumption is tested with runtime evidence and the result is a Tried line.
7. **Help only when a fix needs it.** Extra designers or attackers join a fix only when it needs them: `/cross-design` for a design choice other parts depend on, `arena` when there is more than one good way, `interrogate` when the fix is hard to change later. Never on a set try.
8. **Replan before giving up.** When nothing new is left to try, the builder plans the failing part a different way that keeps everything fixed (rule 13), adds `replanned: <the new way>`, and builds it.
9. **Dead End.** Only when the replanned way has also failed and nothing new is left, the builder reports `needs-human` of kind `dead end`. With proof that the item cannot be done (a command and its output), it reports kind `can't be done` at once. The run never lowers the goal, never changes the plan, a Sub-plan or a Check to get past it, and never calls the work finished.
10. **Reshaping to pass is a failed fix.** A change that reshapes something only to make a Check pass is a failed fix. The judge decides this, as plan 40 says.
11. **Right away.** As soon as the Execution Agent writes a `needs-human` record, the main agent shows it to the user, while every entry that does not wait for it keeps building. It notices with `tools/run-questions wait <plan id> --after <k>`, run in the background, which ends as soon as the queue file's `## Needs human` holds an unanswered record numbered above `k`, prints the new ones, and changes nothing. Records are numbered `Q1`, `Q2`, … in the order written, never removed, and a record is shown once.
12. **A fresh agent continues.** After the user's answer, the Execution Agent starts a fresh builder with the brief of `handle-task.md` step 1, the record, the answer and the Tried List. It takes over as plan 40's step 8 says. The agent that asked is never resumed with an answer.

### When something is in the way

13. **Fixed.** Fixed is everything the plan specifies (its demos, `Final Verification`, must-haves, `How`, the design choices the user made, `Out of scope` and `Permissions`) and everything that works today that the plan does not say to change. The build finds another way that keeps it, and asks only at a Dead End, naming what is fixed. Example: a plan adds colors to a calendar whose week starts on Monday; no repair may make it start on Sunday, even though the plan never mentions Monday.
14. **Major and not fixed.** A Major Change is hard to go back on, or would surprise the user when there was a real alternative; the number of files does not matter. In `Hands-on` the builder reports `needs-human` of kind `major change`, with the pick a top professional would make as its recommendation, and the item waits while the rest keeps building. In `Hands-off` it makes that pick and goes on, and the first line of the Task PR's `## Bad news` is `Major change made without you: <what> · <why> · <how to undo it>`. The run's report lists it too.
15. **Not major and not fixed.** The builder goes ahead and lists it under `## Choices made for you`, with one line why.
16. **Can't be undone.** Anything that cannot be undone, such as deleting data, a migration on real data, sending something outside the project, or spending money, is asked first in both Modes, as kind `can't be undone`.
17. **Different from what was approved.** A change that would give the user something different from what they approved, including a `/cross-design` answer with that flag, is treated as rule 13: another way first, and a question in both Modes only when there is none.
18. **Later Tasks are told.** When a builder repairs a design, the Execution Agent adds one line about the repair to the brief of every later Task that depends on it, and a dated line to `road map evolution`.

### Files outside the list

19. **The file list is not a specification.** A builder whose repair needs a file outside its file list stops that item and reports `needs-files`, with each file and one line why. It never edits a file through the shell to get around the hook. The hook does not change.
20. **The Execution Agent answers `needs-files`** in this order:
    1. a plan file, or a path of the Verification Layer: refused. A change to the layer goes through a Verification Handler, as today.
    2. a file that the plan's `Out of scope` or `Permissions` forbid: refused, because it is fixed (rule 13). The builder looks for another way.
    3. a file on the file scope of another plan being built: plan 31's rule, a `needs-human` record that says so, and the entry goes on only once that plan is done.
    4. a file on the file list of another entry of this plan that is `running`: this entry waits until that entry is `done` or `In Review` (plan 38). Then the file is added, and the builder takes in the Plan Branch, or that Task's branch when it is `In Review`, before it goes on.
    5. a file on the file list of an entry of this plan that is `pending`: the file is added now, and that entry gets this one in its `waits-for`.
    6. two `running` entries that each wait for a file of the other: `needs-human` of kind `your choice`, with the Execution Agent's recommendation of which goes first.
    7. anything else: added now.
    The Execution Agent adds files to `plan/plan-<id>/file-scopes/<worktree folder>.txt` under a line `# added for a repair: <why>`, adds a dated line to `road map evolution`, and resumes the same builder. A helper worktree (plan 40) uses the same list.
21. **The PR says so.** Every added file appears in the Task PR's `## Choices made for you` as `Also changed <file>, which the plan didn't list, because <why>`.
22. **The Road Map does not change.** The added files are recorded only in the file list, `road map evolution` and the PR.

### Older behavior

23. **A clash found only during the build.** When the judge says that an `existing` or `guard` Check that the plan's What Changes From Before does not list contradicts what the plan asks, a fresh builder first looks for a way that keeps both, as a Tried line. Only with proof that there is none does it report `needs-human` of kind `older behavior`. Everything else keeps building, and the plan is not finished until the user answers: the ship entry waits for it.

### Choices

24. **One setting.** The `Undecided choices` Run Setting is removed. Every choice the plan leaves open, and anything the work needs that `Permissions` do not mention, is decided by the builder as a top professional would decide it, as long as it fits the plan, in either Mode, and listed under `Choices made` with one line why. `Mode` decides only whether a Major Change is asked first (rule 14).
25. **Keep what the request can't work without.** In `task-decompose.md` step 5, an Actionable Item that no row asks for is dropped, unless the request cannot really work without it. Then it is kept, and listed under `Choices made`.
26. **Open design choices.** A design choice that other parts depend on and that the plan left open is taken to `/cross-design`: the builder reads `skills/cross-design/SKILL.md` and follows `playbooks/when-an-agent-asks.md` itself. It builds the answer and lists it, with the one line why, under `Choices made`. A flagged answer follows rule 17, and a Major one rule 14. `architect` is used only through `/cross-design`. A design the plan settled is never redone.
27. **Saved prototypes.** Before it builds a throwaway prototype, the builder looks for a saved one that answers the decision: the plan's links to `prototype/<name>` branches, and the list from `tools/show-prototype`. It reuses that decision. Real parts of the pick may be reused if they pass the normal tests and review. Fake parts are never reused.
28. **A prototype for you.** In `Hands-on`, when a Major decision is one where seeing versions run would help, the record says `offer /cross-prototype`. The main agent offers it in one line. On a yes, it opens `/cross-prototype` in the chat, and the verdict is the answer. On a no, it is an ordinary `major change` question.

### A mistake made twice

29. **The mistakes log.** Each builder report has `**Mistakes fixed:** <one line per proven cause: kind of mistake · file and line · fix commit, or "none">`. The Execution Agent copies each line into `plan/plan-<id>/mistakes.md`, which only it writes and which is committed with `verdicts/`.
30. **The second time.** When a proven cause is the same kind of mistake as an earlier line, in this run or in an earlier plan's `mistakes.md`, the Execution Agent adds one guard entry for it. There is at most one guard entry per kind of mistake per plan.
31. **The guard.** A fresh builder follows `playbooks/guard.md` on a branch `cross/plan-<id>-guard-<n>`, started from the branch the run started from. It picks the highest level that works: a change of structure that makes the mistake impossible, then a type, then an automatic check whose error names the fix, then a test written by a Verification Handler. A warning or a written rule alone is never a guard. The guard must fail on a throwaway copy of the commit that had the mistake, and pass on the fixed one. Its file list starts empty and grows through rule 20.
32. **Its own PR.** The guard's PR goes into the branch the run started from. The run never merges it, in either Mode, and it is never part of the Plan PR. The plan never waits for it. The Plan PR's `## Not included` lists it as `Guard for <mistake>: <PR link>, yours to merge or close`. Closing it changes nothing else.
33. **Until then.** Until the guard is merged, the brief of every later builder of the run names the mistake in one line.

### Help at the right steps

Each is a Named Step: the step says what the skill is good for there, the agent judges whether to use it without asking the user, and its report says what it used and why.

34. **`how`** in `task-decompose.md` step 1 and `bug-fix.md` step 2: before planning a change to code the builder has not studied, adding to it, tidying it or hunting a bug in it. Skipped for code it already knows.
35. **`arena`** in `feature.md` step 4: good when there is more than one good way and the plan did not settle it. No longer mandatory.
36. **`interrogate`** in a new first sub-step of `handle-task.md` step 5, before the Task's own verification: good when there were serious alternatives and the choice is hard to change later. The Sub-plan's `Worth attacking` line is a hint. Its agents are `cross-runner-chef`, as today.
37. **`blast-radius`** in the same sub-step: good when the Task changes something other parts already use. What it finds fills the Task PR's `## Risk`.
38. **`architect`** only through `/cross-design` (rule 26): `feature.md` step 2, `bug-fix.md` step 3, `refactoring.md` step 3 and the fix loop no longer run it directly.
39. **`swarm`**, once, after the final verification passes and before the ship entry: good when the plan has several Tasks and a team would test it better than one checker. Each tester is a fresh `cross-judge-chef` that tries one thing the user approved, on a throwaway copy, and one more checks that what worked before still works. A tester that proves a problem makes it a `problem` for the final verification's fix loop. The team's report is saved as `plan/plan-<id>/verdicts/<entry id>-team.md`, and the Plan PR's `## Checked together` has one line: `A team of <n> testers tried <what>, because <why>.`, or `No test team: <why>.`.
40. **`show-me-your-work`** in `Hands-off`: the Execution Agent logs its decisions and the choices in every report in `plan/plan-<id>/decisions.tsv` with the skill's `scripts/log.sh`, committed with `verdicts/`. At wrap-up a fresh agent on a different model reviews the log and the run's transcripts, and each flag goes in the Plan PR's `## Bad news` as `Worth your eye: <flag>`, and in the run's report.

### Principles

41. Every step this plan changes names the principle it now follows, on its `Principles:` line or in brackets at the end of its sentence: `principle-fix-root-causes` (rule 2), `principle-maker-never-has-the-last-word` (rules 5, 12, 36, 39), `principle-attack-the-premise` (rule 6), `principle-never-block-on-the-human` (rules 11, 14), `principle-shaping-or-settled-work` (rules 13 to 20, 26), `principle-work-like-a-professional` (rules 24, 25), `principle-encode-lessons-in-structure` (rules 29 to 33) and `principle-use-helpers-on-purpose` (rules 7, 35 to 39).

## The `## Needs human` record

```md
### Q<k> · T2 · Task 7.2 · <dead end | can't be done | major change | can't be undone | older behavior | your choice>
- **Actionable Item:** <the item that is stuck, or "none" for a verification entry>
- **Failed requirement:** <the `final verification` item, or "none">
- **What the judge observed:** <from the last verdict, or "none">
- **What was tried:** <the Tried List, every line>
- **Why it is stuck:** <the other way it was planned and why that failed too; the proof that it cannot be done; what is fixed and in the way; or why the choice is yours>
- **What the sub-agent thinks is wrong:** <its diagnosis>
- **What it needs from the user:** <the decision or information>
- **Recommendation:** <the pick a top professional would make, and why, or "none">
- **Picture:** <plan 36's small diagram>
- **Answer:** <added once the user answers: their answer, word for word>
```

## Examples

| Situation | What happens |
|---|---|
| A discount is wrong; fix 1 and fix 2 both assume prices are rounded too early, and both fail | Each is undone and a fresh builder takes over after each. Before fix 3, the third builder tests "prices are rounded too early" with a print of the values, finds it wrong, and adds that line. Fix 3 addresses the real cause. No question is asked, however many fixes it takes |
| A Task must show live exchange rates, `Permissions` forbid any network call, and no saved rates exist | The builder replans with a cached file, finds none may be added, and reports `can't be done` with the refused call as proof. The user sees it in the chat within a minute, while Task 7.3 goes on building |
| The user answers "use a fixed rate of 1.1" | A fresh builder starts with the record, the answer and every Tried line |
| A calendar plan, week starts on Monday; a repair would be simpler with Sunday | Monday is fixed. The builder finds another way. If none exists, it asks, naming "the week starts on Monday" |
| A repair needs `src/storage.js`, which no Task lists | It is added to the Task's file list with `# added for a repair: …`, and the PR says "Also changed `src/storage.js`, which the plan didn't list, because …" |
| A repair needs `src/colors.js`, which Task 7.2 is changing right now | Task 7.3 waits until 7.2 is merged or `In Review`, then takes it in and goes on |
| How the colors are saved is not settled; Hands-on | The user is asked, with the recommendation "save them with each event, because …"; the rest keeps building |
| The same, Hands-off | The builder saves them with each event, and the Task PR's `## Bad news` starts `Major change made without you: colors are saved with each event · … · to undo: …` |
| Which file a helper function goes in is not settled | The builder picks, and it is one line under `## Choices made for you` |
| The work would delete the test users in the real database | Asked first, in both Modes |
| An older Check, "a past booking can't be moved", clashes with the new drag-to-move | A fresh builder makes past bookings not draggable, which keeps both. Only if that were impossible would the user be asked, and the plan would wait |
| The plan doesn't say where the rule for deleting old sketches lives, and other parts depend on it | The builder follows `/cross-design`'s `when-an-agent-asks.md`, builds the answer, and lists it with one line why |
| The plan links `prototype/date-picker`, whose note picked version B | The builder builds version B's way, reuses its real parts after they pass the normal tests, and builds no throwaway prototype |
| Two Tasks both forget to update the second caller of a renamed function | The second fix starts a guard entry. A check that fails when a renamed function still has an old caller is proven on the old commit, and its PR goes to `main`, separate from the plan |
| A four-Task plan passes its final verification | The Execution Agent starts 5 testers, one per approved demo and one for older behavior, and the Plan PR says so in one line |

## Not shown in the demo

- How long a stuck part may run before the user hears of it: there is no limit, by the user's choice (decision record 0033).
- How "the same kind of mistake" is judged. The Execution Agent judges it, guided by the cause lines; there is no list of kinds.
- How the main agent passes an answer to a running Execution Agent: with SendMessage, as plan 38 passes events and a Mode switch.
