# Sub-plan: /cross-verification keeps one set

**plan-id:** 32  ·  **task-id:** 32.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 32.1

**After this you can:** run `/cross-verification` on a new project and then on a second plan, and see Area maps with labels and history, a test added by hand sorted in, and an old per-plan project left the old way.
**Worth attacking:** the layout test decides whether an old project could end up half moved.

## Goal
`/cross-verification` tells a one-set project from an old one, builds the one set from scratch, and in a one-set project reuses, changes and deletes Checks only from the plan's What Changes From Before, sorts tests added by hand, labels run-only Checks, and adds a history row for every change.

## Why
- **Why the user wants this:** Checks filed by plan go stale when later plans change them, with no way to manage them, and the user wants to see everything about one part of the project together and trace every plan.
- **Why this result:** one set that describes today, with plans as labels and a history only ever added to ([How are Checks organised over time?](https://github.com/rosscarmen71/cross-stack/issues/41)). The user wants to catch an unwanted change before it is built without approving every line.
- **Why this approach:** old projects must not end up half moved (the ticket), so the old playbook stays for them, untouched, and a new playbook serves one-set projects.

## Out of scope
- `/cross-execute`, the judge and the hook (32.3).
- How Checks are chosen and made trustworthy ([Plan: Tests you can trust](https://github.com/rosscarmen71/cross-stack/issues/83)).
- Moving any existing Checks.

## Permissions
- Old Checks that freeze the text of a skill, agent or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
`/cross-verification` lands every case of `demos/01-what-happens-to-a-check.html` that happens while a plan is verified (paths 1 to 7) on the outcome shown, keeps a `<skill> · <date>` label unchanged when it finds one, picks the playbook by the layout test of `demos/02-one-project-over-three-plans.spec.md`, and its playbook has the two sections that 32.3 reads.

### Final Verification
- `plan/plan-32/task-2-demos/01-the-new-steps.spec.md`: the new and changed steps, and practice runs 1 and 2. Made with the spec playbook.
- Practice run 1 (a tiny new project, then a second plan that reuses, changes and deletes, with a test added by hand and a run-only guard in between) ends with `check-coverage-maps` passing, and every history row the run should add is there. (Must-have 1, 4)
- Practice run 2 (a copy of an old per-plan project) changes only the plan's own per-plan Checks and its `plan-<id>-coverage.md`, and no `coverage/` folder appears. (Must-have 3)
- A project with both layouts makes the skill stop and name the files, before anything is written.
- Two judges on different models score runs 1 and 2 against demo 01, line by line, with proof, and the user reads the results.
- Lines no rule here touches stay word for word. (Must-have 5)

## Current Delta
- `SKILL.md` L38–44 (output filed by plan), L85–89 (playbook choice with no layout test), L101 (one batch per Task), L115–118 (Evidence path, statuses), L128 (per-Task commands from the map), L141–147 (return summary), L22 (run-scoped guards go quiet).
- `playbooks/from-scratch.md` L15, L24, L37, L39: the per-plan map, its header and the per-plan Evidence path.
- `playbooks/from-existing.md`: no line says it is only for old projects.
- `agents/cross-verification-chef/AGENT.md` L18–21 lists "the Coverage Map" and commits as `test(plan-<id>)`.
- `skills/principle-incremental-verification/SKILL.md` L11 and `skills/principle-never-weaken-a-check/SKILL.md` L11 speak of the per-plan map and `altered`.

## How
- **Step 1** gains the layout test, before step 3 picks a playbook. **Step 3** picks `one-set.md` for a one-set project and `from-existing.md` only for an old one.
- **`from-scratch.md`** writes `coverage/layer.md` and one map per Area from the templates, Checks in `<home>/<area>/`, Evidence in `<evidence folder>/<area>/<check>/`. Tests the project already had are listed as `by hand` with a `sorted in` row, unchanged.
- **`one-set.md`** (new): 1 read the Layer File and run the checker; 2 sort every test no map lists (`by hand`, `sorted in`, unchanged); 3 list the Checks the plan needs, as `from-scratch.md` step 3; 4 match each against the maps: `reused`, `changed` or `removed` only from a line of What Changes From Before, `repaired` without asking, anything else a Missed Impact in the return; 5 return the Check list. Then two sections, **When a plan finishes** (on the Plan Branch, before its final PR into main: delete each `run-only · plan <id>` Check, add `last result`) and **When a plan is dropped** (Checks of Tasks not in main are deleted on the plan's branch and never reach main; for Tasks in main, keep: `kept after drop` rows, take out: `removed` rows in the same change as the work).
- **Step 4** batches by Area, still keeping each Task's Checks runnable alone with `--task`. **Step 5** records rows and history instead of statuses. **Step 6** runs the checker after the whole layer. **Step 7** returns every changed map.
- The guard bullet in Non-Negotiables: a guard that holds only while its plan runs is labelled `run-only · plan <id>` and deleted when the plan finishes.
- `from-existing.md` gains one first line: "Only for a project filed by plan. A one-set project uses `./one-set.md`."
- The agent and the two principles change only the lines named in the Current Delta.
- Practice runs in a test home that installed the stack from the README, on throwaway projects, as plan 28 does.

### How out of scope
- Guessing Areas beyond the rule in the plan's How.

## Context
- [order] Waits for 32.1's templates and checker.

## Other Specs
- The old-layout text of `SKILL.md` stays reachable: every old behavior still applies when the layout test says the project is filed by plan.
