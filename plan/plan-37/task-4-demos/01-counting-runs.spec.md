# Spec: /cross-plan counts the runs

## Behaviors
- **Given** `/cross-plan` step 1.4, **when** it writes a Final Verification item that can only be checked by running a skill or agent, **then** the item ends with `(skill run: /<name>)`.
- **Given** step 1.4, **when** the Final Verification is written, **then** `/cross-plan` fills the plan's `## Skill Runs` part with the table from demo 03, or `none`.
- **Given** any later step that changes the Final Verification (1.3, 3.2, 6.4), **when** the change is saved, **then** the `Skill Runs` part is recounted.
- **Given** step 6.5, **when** `Skill Runs` is not `none`, **then** the approval question names the total runs, the runs per skill, the judge answers, the 5 extra runs per failed request, and that the user reads every result before the build is done.
- **Given** step 6.5, **when** `Skill Runs` is `none`, **then** the approval question is as today.
- **Given** the plan template, **when** a new plan is made, **then** it has `## Skill Runs` right after `### Final Verification`, with a note saying how it is counted.
- **Given** `docs/plan-files.md`, **when** a user reads it, **then** its table of plan parts lists `Skill Runs` and one short paragraph explains it, and its "Reading a verdict" sample shows the `Needs your eye` line for a skill.

## Rules
- The count follows demo 03's rules exactly: 3 runs after the build per skill, 3 before it if the skill exists today, 1 per Non-negotiable checked by that skill's runs, twice as many judge answers, research skills 0 while research is off.
- Only the lines this Task names change in `skills/cross-plan/SKILL.md` and the template.

## Examples
| Input | Expected output |
|-------|-----------------|
| normal request: "make /grill-what stop asking how", `/grill-what` exists | Skill Runs: `/grill-what` 3 + 3 = 6 runs, 12 judge answers (7 and 14 if "never asks how" becomes a Non-negotiable) |
| hard request: a change to `/grill-what` and to `/cross-plan`, with one item about both | two rows; the shared item is counted once per skill |
| hold-back request: "fix a typo in the README" | `Skill Runs: none`, and the approval question says nothing about runs |

## Not shown in the demo
- The requests above are the three requests of this Task's own skill runs of `/cross-plan`.
