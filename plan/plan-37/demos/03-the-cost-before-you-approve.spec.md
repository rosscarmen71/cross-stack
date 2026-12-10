# Spec: The cost before you approve

## Behaviors
- **Given** a plan whose Final Verification has an item that can only be checked by running a skill or agent, **when** `/cross-plan` writes that item, **then** it ends the item with `(skill run: /<name>)`.
- **Given** a plan with at least one such item, **when** `/cross-plan` builds out the Final Verification (step 1.4) and again whenever the Final Verification changes, **then** it fills the plan's `Skill Runs` part with one row per skill: the skill, its 3 request kinds, 3 runs before the build if the skill exists today (else 0), 3 runs after the build, 1 run per Non-negotiable checked by that skill's runs, the total runs and twice as many judge answers, plus a total row and the line "Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build are reused and cost nothing."
- **Given** a plan with no such item, **when** `/cross-plan` builds out the Final Verification, **then** the `Skill Runs` part reads `none`.
- **Given** a plan whose `Skill Runs` is not `none`, **when** `/cross-plan` asks for final approval (step 6.5), **then** the question names the total number of runs, the runs per skill, the number of judge answers, the 5 extra runs per failed request, and that the user will read every result before the build is done.
- **Given** a plan whose `Skill Runs` is `none`, **when** `/cross-plan` asks for final approval, **then** the question says nothing about skill runs.

## Rules
- Several items about one skill share its 3 runs. A skill is counted once per plan.
- A skill that exists today runs its 3 requests before the build too, because every new Check must fail first for the right reason. A skill that does not exist yet fails without a run.
- Each Non-negotiable checked by a skill run adds 1 run: once the code is built, the judge breaks it on purpose and reruns the one request that shows it best.
- An item that only checks a skill's text (a word, a line, a link) is not a skill run.
- An agent counts as a skill here: an item about how `cross-judge-chef` behaves when started is a skill run of `cross-judge-chef`.
- Research skills (`/cross-research`, `find-best-practice`, `research-options`) are never counted while research is switched off. An item about how one of them behaves is written as `(skill run: /<name>, waits until research is ready)` and adds 0 runs.
- The count is runs and judge answers only, never minutes or money.
- `docs/plan-files.md` explains the `Skill Runs` part.

## Examples
| Input | Expected output |
|-------|-----------------|
| 2 items about `/grill-what` (one a Non-negotiable), 1 about `/cross-plan`, both skills exist today | `/grill-what` 3 + 3 + 1 = 7 runs, `/cross-plan` 3 + 3 + 0 = 6 runs, total 13 runs and 26 judge answers |
| 1 item about a new skill `/tidy-notes` that does not exist yet | 0 + 3 + 0 = 3 runs, 6 judge answers |
| 1 item about `/grill-what`'s text only ("its description names the five coverage areas") | Skill Runs: none |
| 1 item about `/cross-research`'s behavior, research switched off | Skill Runs: none, and the item says it waits until research is ready |
| final approval with 13 runs | "testing it needs 13 skill runs (7 of /grill-what, 6 of /cross-plan) and 26 judge answers, plus 5 runs for each request that fails and is fixed" |

## Not shown in the demo
- Where in the plan template the part sits: right after `Final Verification`, before `Current Delta`.
- The plan number and skills in the demo are made up.
