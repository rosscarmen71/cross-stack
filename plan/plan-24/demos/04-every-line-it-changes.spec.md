# Spec: Every line plan 24 changes

## Behaviors
- **Given** the plan is built, **when** /cross-plan reaches steps 3, 3.1, 4, 4.1 or 4.4, **then** it reads `principle-shaping-or-settled-work` and shows its 📖 line, because the step's `Principles:` line names it.
- **Given** grill-how asks a question about how pieces are arranged, **when** it asks, **then** it reads `principle-shaping-or-settled-work` and shows its 📖 line, because its one new line, a `**Principles:**` line at the top, says so. For any other question it does not.
- **Given** /cross-verification writes a Check, **when** the code is hard to reach, **then** it uses the pieces the plan names and reports the difficulty.
- **Given** /cross-verification plans its batches (step 4, item 3), **when** it decides whether to hand them to sub-agents, **then** it follows `principle-use-helpers-on-purpose`.
- **Given** /cross-research starts researchers (step 4) or the Link Checker (step 6) in either scope playbook, **when** it does, **then** the step names rule 2 or rule 3. The rest of what it does is unchanged.

## Rules
- grill-how gains only that one `**Principles:**` line, because an old test (`test/plan_2/test_plan_level.py`) allows only Principles lines there.
- Changes are additions only. No existing line in any skill is removed or reworded, except to append the pointer to it.
- Files changed: the three new `skills/principle-*/SKILL.md`, `skills/cross-plan/SKILL.md`, `skills/grill-how/SKILL.md`, `skills/cross-verification/SKILL.md`, `skills/cross-research/playbooks/scope-broad.md`, `skills/cross-research/playbooks/scope-narrow.md`, `docs/skill-catalogue.md`, `docs/principles.md`, and `rules/cross-doors.md` only if plan 21 created it.
- No file under `skills/cross-execute/`, `agents/`, `skills/cross-map/`, `skills/grill-what/`, `skills/grill-non-negotiables/` or any pstack skill changes.
- `docs/skill-catalogue.md` says "Eight are mine" and has one row for each new rule. `docs/principles.md` has a full entry for `principle-shaping-or-settled-work`, with the same parts as the other entries, because /cross-plan applies it.

## Examples
| Input | Expected output |
|-------|-----------------|
| `grep -n "principle-shaping-or-settled-work" skills/cross-plan/SKILL.md` | The `Principles:` lines of steps 3, 3.1, 4, 4.1 and 4.4, and one entry in its list of principles |
| `grep -c "principle-use-helpers-on-purpose" skills/cross-research/playbooks/scope-narrow.md` | 1 |
| `git diff --stat` after the build | Only the files listed under Rules |

## Not shown in the demo
- The wording shown is the target. Exact line breaks may differ.
- Each line marked "..." in the slides stands for text that stays as it is today.
