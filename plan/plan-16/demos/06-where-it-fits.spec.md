# Spec: Where /cross-critique fits

## Behaviors
- **Given** the finished skill, **when** the user runs `/cross-critique`, **then** it goes through four stages in order: scope, attack, prove, report. With fix mode, a fix stage follows the report.
- **Given** a proven break in fix mode, **when** it is fixed, **then** the fix goes through pstack's bug-fix route: repro, root cause, failing test first, smallest fix.
- **Given** no plan exists for the code, **when** the user runs `/cross-critique` on it, **then** it runs normally. It needs no plan, Verification Layer or Run Settings.
- **Given** the skill's folder, **when** a second playbook is added later, **then** the skill's own instructions do not need to change.

## Rules
- `/cross-critique` is a separate skill from `/cross-execute`, which stays dedicated to carrying out plans.
- In this plan, only the user runs `/cross-critique`. No other skill calls it.
- Pieces marked "new" on slide 2 (three scope modes, 12 attack areas + Other, coverage grid, unproven list, fix rounds with fresh attackers) exist in no current pstack skill and are built by this plan.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-critique` on a repo with no plans | Runs in the focused mode; no error about a missing plan |
| `/cross-critique skills/cross-plan/tools fix` | Proven breaks are fixed through pstack's bug-fix route, then re-attacked |

## Not shown in the demo
- The 12 attack areas by name (see `01-example-report.html` and the plan's final verification).
