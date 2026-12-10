# Sub-plan: /cross-verification tests skills, and you read the results

**plan-id:** 37  ·  **task-id:** 37.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 37.2

## Goal
`/cross-verification` writes a Quality List, 3 cases and one Check per item for every skill a plan checks by running it, and a build shows the user every skill with new results under `Needs your eye`, records their yes, and corrects the Quality List first when they disagree.

## Why
- **Why the user wants this:** inherited from the plan.
- **Why this result:** ticket 43: the list comes only from the approved plan, and `/cross-verification` may word it more clearly but adds no wishes of its own. The user reads all 3 results beside the judges' answers whenever there are new ones, as part of approving the build; if they disagree with the judges, the list is corrected first, then the skill.
- **Why this approach:** one new playbook and a pointer from the existing steps, so existing text changes as little as possible; the build reuses plan 34's `Needs your eye` and `needs-human.md` instead of adding a new status.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- The tool itself: Tasks 37.1 and 37.2.
- `/cross-plan`'s count and `docs/plan-files.md`: Task 37.4.
- Drawing the layer's picture: Plan: The picture of your tests.

## Permissions
- As the plan, including the rule on old Checks that freeze text in `test/plan_1/`, `test/plan_2/`, `test/plan_3/`, `test/plan_31/`, `test/plan_32/`, `test/plan_34/`, `test/plan_35/`, `test/plan_36/` and `test/hooks/`.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
`/cross-verification` and `/cross-execute` work as `task-3-demos/01-the-new-steps.spec.md` says, and `/cross-verification`'s own three skill runs pass and are read by the user.

### Final Verification
- `plan/plan-37/task-3-demos/01-the-new-steps.spec.md`: the playbook, the cases, the Checks, red first, research items, the verdict line, the user's yes and the correction when they disagree. Made with the spec playbook.
- Ordinary Checks on the text: `playbooks/skill-runs.md` exists with the steps the spec names; `from-scratch.md` step 3 and `from-existing.md` point to it for items checked by running a skill or agent; `cross-judge-chef` and the Verdict Format have the skill line under `Needs your eye`; `/cross-execute` step 4 shows every Results Page and records each answer with the 3 fingerprints; the README's Install has the three token lines.
- `/cross-verification`'s own skill runs, with a Stand-in User, judged by two judges and read by the user (skill run: /cross-verification):
  - **normal:** a sample plan adding a new skill `/tidy-notes` with 2 behavior items and 1 Non-negotiable → one `skill-runs/tidy-notes/` folder, a Quality List whose every line names its source, 3 cases, 3 Checks, red for the right reason with 0 runs, `skill-runs lint` passing.
  - **hard:** a sample plan with items about two skills, one item that names its own request, and one item about `research-options` → two folders, the named request used word for word, the research item `uncovered: waits until research is ready`, no case for it.
  - **hold back:** a sample plan whose only item checks a skill's text → ordinary text Checks and no `skill-runs/` folder.
- `/cross-execute`'s own skill runs: hands-off builds of a tiny one-Task sample plan in a sealed test home, with a Stand-in User and the real builder, judged by two judges and read by the user (skill run: /cross-execute):
  - **normal:** the sample plan adds `/tidy-notes` (2 behavior items, no Non-negotiable) → its 3 requests run inside the build; the final verification lists `/tidy-notes` under `Needs your eye` with its Results Page; the plan stays `in progress` until the Stand-in User's yes is recorded with the 3 fingerprints in `plan/plan-<id>/verdicts/needs-human.md`. (Non-negotiable 6 of the plan.)
  - **hard:** the same, and the Stand-in User says "the hard one should fail line 2" → a fresh Verification Handler corrects that line, the change is reviewed, the same results are judged again with no new run, and the builder gets a `problem`.
  - **hold back:** a sample project seeded with the normal run's `/tidy-notes` Saved Results and the yes in `needs-human.md` → the results are reused, nothing is under `Needs your eye`, and no new yes is asked for.
- The break on purpose of the plan's Non-negotiable 6: a copy of `/cross-execute` without the step that waits for the user's yes, rerunning the normal request, makes that line fail (1 run). (skill run: /cross-execute)
- **Non-negotiable 2** (plan): a search of every live transcript of this Task finds no research skill opened or offered.
- **Non-negotiable 7** (plan): every line of each changed file before the build is still there after it, in the same order, except the lines this Task names.

## Current Delta
- `skills/cross-verification/SKILL.md` step 3 (L80–93) and `playbooks/from-scratch.md` step 3 (L27–40) have no kind of Check for a skill whose results vary.
- `agents/cross-judge-chef/AGENT.md` (L23–35) and the Verdict Format in `skills/cross-execute/playbooks/handle-verification.md` (L28–39) have no place for a skill's results; plan 34 adds `Needs your eye`.
- `skills/cross-execute/SKILL.md` step 4 (L186–212) asks for approval with no results to read.
- `agents/cross-verification-chef/AGENT.md` has no brief for correcting a Quality List line from the user's words.
- `README.md` Install (L133–172) says nothing about a login for test runs.

## How 
- **How `/cross-execute` runs in a sealed home:** a local bare git remote in the sample project's temporary folder; a stub `gh` on the test home's `PATH` that records every PR it is asked to open as Evidence and answers as merged; the Stand-in User asks for the status whenever a turn ends with no question and no finished report, until the run reports it is finished or 120 minutes pass (set in the case); the `/tidy-notes` Checks inside it start their own sealed runs under its `TMPDIR`. If Claude Code's sandbox cannot run inside itself, the run fails and says so (🟡 guess, no research).
- **Writing this Task's own skill-run Checks:** they are written in this Task's `checks` entry (plan 35) by a Verification Handler that follows the plan's How directly, because `playbooks/skill-runs.md` is what this Task adds. The runs before the build use the commit just before this Task.
- `/cross-verification`, the playbook, the verdict line, the user's yes, the correction and breaking a skill Non-negotiable, exactly as the plan's How says.
- `cross-verification-chef`'s "One change during a run" gains "a Quality List line the user disagreed with: reword it from the user's words, and change nothing else".
- The new and changed steps name `principle-maker-never-has-the-last-word` where the user reads results and where two judges decide, and `principle-shaping-or-settled-work` where cases use only the pieces the plan names.
- Checks in `test/plan_37/test_task_3_layer.py`; the sample plans and sample project in `test/fixtures/plan-37/`.

### How out of scope
- Changing plan 34's rules for `needs-human`, the Check Review or breaking Non-negotiables beyond the one rule for skills.

## Context
- [map] Plan: Testing skills: https://github.com/rosscarmen71/cross-stack/issues/84
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43
- [map] Plan: Tests you can trust: https://github.com/rosscarmen71/cross-stack/issues/83
- [map] Plan: One set of tests: https://github.com/rosscarmen71/cross-stack/issues/81
- [map] Plan: Tests one Task at a time: https://github.com/rosscarmen71/cross-stack/issues/85
- [auto-yes] Who writes the 3 requests? → `/cross-verification`, hidden in the layer, unless the plan names them. 🟡
- [auto-yes] Do skill Checks fail first? → yes; an existing skill runs its 3 requests before the build; a new one fails for free. 🟡
- [auto-yes] How is a skill Non-negotiable broken on purpose? → break the skill's text in the throwaway copy and rerun the one request that shows it best. 🟡
- [auto-yes] README gets three lines on the token, and no other guide changes in this Task.

## Other Specs
- `plan/plan-37/task-3-demos/01-the-new-steps.spec.md`
- `plan/plan-37/demos/01-what-happens-to-a-result.spec.md`
- `plan/plan-37/demos/02-reading-the-results.spec.md`
