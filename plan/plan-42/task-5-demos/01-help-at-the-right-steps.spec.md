# Spec: Help at the right steps

The detail behind slide 8 of `plan/plan-42/demos/01-a-build-that-solves-problems.slides.html`. Rules 34 to 40 of `plan/plan-42/demos/01-a-build-that-solves-problems.spec.md` hold; this file adds the exact wording. Each is a Named Step: the step names the skill and says what it is good for there; the agent at that step judges, without asking the user, and its report says what it used and why, or why it did not.

## Behaviors

- **Given** a builder breaking a Task into items, **when** it has not studied the code in the file scope, **then** it runs `how` on that code first, and its report says so; **when** it already knows it, it skips `how`.
- **Given** an item with more than one good way that the plan did not settle, **when** the builder judges a contest worthwhile, **then** it runs `arena` with `cross-runner-chef` runners, and otherwise builds one way and says why in its report. It is never told the contest is mandatory.
- **Given** a built Task whose Sub-plan has a `Worth attacking` line, or whose choices had serious alternatives and are hard to change later, **when** the builder reaches the new step 5.1, **then** it judges whether to run `interrogate` before the Task's own verification, and reports what it did and why.
- **Given** a Task that changes something other parts already use, **when** the builder reaches step 5.1, **then** it runs `blast-radius` and the Task PR's `## Risk` holds what it found.
- **Given** a final verification that passed for a plan with several Tasks, **when** the Execution Agent judges a test team worthwhile, **then** it starts one `cross-judge-chef` tester per approved thing to try and one for older behavior, saves their report, and the Plan PR's `## Checked together` has one line with how many and why.
- **Given** a tester that proves a problem, **when** the team's report arrives, **then** the final verification's fix loop runs for it as for any `problem`.
- **Given** a run in `Hands-off`, **when** it runs, **then** `plan/plan-<id>/decisions.tsv` gains a row for each choice and decision in every report, and at wrap-up a fresh agent on a different model reviews it and its flags reach the Plan PR's `## Bad news` as `Worth your eye: …`.
- **Given** a run in `Hands-on`, **when** it runs, **then** no `decisions.tsv` is kept, because the user approves each Task PR.

## Rules

1. **`task-decompose.md` step 1** gains: "If you have not studied this code, run `how` on it first, and say so in your report; skip it for code you already know."
2. **`bug-fix.md` step 2** gains: "In code you have not studied, run `how` on the affected subsystem before forming hypotheses."
3. **`feature.md` step 4** loses "Mandatory: no skip-with-reason escape, and Laziness Protocol does not override it (the gain is review separation, not lines saved)." and reads: "When the implementation admits more than one good shape that the plan did not settle (error handling, abstraction layer), a contest with the **arena** skill is good: the runners surface the alternatives and a fresh judge guards the pick. Judge whether it is worth it here, and say in your report whether you ran one and why. (`principle-use-helpers-on-purpose`)"
4. **`feature.md` step 7** ("If the design is contested, `interrogate` …") is deleted; `handle-task.md` step 5.1 holds it.
5. **`feature.md` step 2, `bug-fix.md` step 3, `refactoring.md` step 3** name `architect` only through `/cross-design` (Task 42.3). The fix loop's "redesigning the Actionable Item with `architect`" is gone (Task 42.1).
6. **`handle-task.md` step 5** gains a first sub-step, and the others move down by one:
   "1. **Before the Task's own verification.** (`principle-use-helpers-on-purpose`, `principle-maker-never-has-the-last-word`)
      * **Attackers** (`interrogate`) are good when there were serious alternatives and the choice is hard to change later. The Sub-plan's `Worth attacking` line is a hint. Start its agents as `cross-runner-chef`. Fix what it proves, as any other item.
      * **`blast-radius`** is good when the Task changes something other parts already use. Fix what it proves breaks; keep what it found for the PR's `## Risk`.
      Judge each yourself, and say in your report whether you used it and why."
7. **The Task PR's `## Risk`** (plan 36) holds what `blast-radius` found, in plain words, when it ran.
8. **`handle-verification.md`**, "Steps, For A Verification Entry Run By A Judge", gains after step 3 ("Pass"):
   "3a. **A test team.** For the final verification only, after it passed: a test team (`swarm`) is good when the plan has several Tasks and a team would test it better than one checker. Judge it. If you start one, start one fresh `cross-judge-chef` per thing the user approved that is worth trying as a person would (a demo, or a group of `final verification` items), and one more that checks that what worked before still works, each briefed "as a tester", with the Plan Branch tip and the paths. Save their report as `plan/plan-<id>/verdicts/<entry id>-team.md`. A tester that proves a problem makes it a `problem`: run step 6. Otherwise mark the entry `done`. Either way, keep one line for the Plan PR: `A team of <n> testers tried <what>, because <why>.` or `No test team: <why>.` (`principle-maker-never-has-the-last-word`, `principle-use-helpers-on-purpose`)"
9. **`agents/cross-judge-chef/AGENT.md`** gains a section "As A Tester", like plan 34's and plan 36's sections: "If your brief says you are a tester, try the one thing it names as a person would, on a detached throwaway worktree of the commit it names, outside the project. Do not run the whole layer. Reply only `PASS`, `ISSUES` with every problem you can prove and the command and output that show it, or `BLOCKED` with why. You change nothing in the project."
10. **`agents/cross-execute-chef/AGENT.md`** "The agents you start" adds testers (`cross-judge-chef`, briefed as a tester) and, in Hands-off, the reviewer of the decision log.
11. **`/cross-execute` step 3.2** gains a rule "**Decision log (Hands-off).**: In `Hands-off`, follow `../show-me-your-work/SKILL.md`: log each choice, Major Change, repair, added file and Tried line from every report as one row of `plan/plan-<id>/decisions.tsv` with its `scripts/log.sh`, and log your own decisions. (`principle-never-block-on-the-human`)" `decisions.tsv` is added to the files only the Execution Agent writes, and is committed with `verdicts/` at wrap-up.
12. **`/cross-execute` step 4** gains, before the report, for `Hands-off`: "Start a fresh agent on a different model family from the Execution Agent's to review `decisions.tsv` and the run's transcripts, as `show-me-your-work`'s "Cross-model review of the trail" says. Keep its flags." Step 4.4's report lists them first under "Worth your eye".
13. **`shipping.md`** adds to the Plan PR: the team line in `## Checked together`, and each flag in `## Bad news` as `Worth your eye: <flag>`.
14. **`docs/when-it-asks-you.md`** or `docs/workflow.md`: one sentence each for the test team and the decision log.

## Examples

| Situation | Result |
|---|---|
| A one-Task plan | `No test team: one Task, and its checker already tried it.` |
| A four-Task plan with three demos | 4 testers: one per demo, one for older behavior; the line names them |
| Task 7.2's Sub-plan says `Worth attacking: how events are stored` | The builder runs `interrogate` before 7.2's own verification and says what it found |
| Task 7.3 renames a function three other parts call | `blast-radius` runs; `## Risk` says "three screens call this; each was checked" |
| A small Task changing one private helper | No `blast-radius`; the report says "nothing else uses it" |
| `grep -n "Mandatory" skills/cross-execute/playbooks/feature.md` | no hit |
| Practice run 6, Hands-off, a three-Task plan | `decisions.tsv` exists with one row per choice; the Plan PR's `## Bad news` has the reviewer's flags or "Worth your eye: nothing"; `## Checked together` has the team line |

## Not shown in the demo

- How many testers is "enough": the Execution Agent's judgment, one per approved thing worth trying plus one; pstack's 14 per PR is not followed, because each Task already had a fresh checker (ticket 61).
- The model of the trail reviewer: a different family from the Execution Agent's, as `show-me-your-work` says.
