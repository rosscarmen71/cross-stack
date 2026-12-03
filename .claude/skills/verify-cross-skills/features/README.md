# Cross Skills verification map

The user-facing surfaces of this repo, one file per feature. Read `../SKILL.md` first for Launch, Doctor and Cleanup.

| Feature | File | Entry point |
|---|---|---|
| Plan View | `plan-view.md` | `python3 skills/cross-plan/tools/serve-plan.py <root>` then `plan-view.html?plan=<path>` |
| Docs diagrams | `docs-diagrams.md` | `python3 docs/images/build.py`, then each `docs/images/*.svg` in Chrome |
| Skill text | `skill-text.md` | the `SKILL.md` files an agent reads |
| Research reports | `research-reports.md` | `/cross-research`, or `python3 -m test.plan_5.research_run all` for the plan-5 examples |
| Tree demos | `tree-demos.md` | a decision-tree demo `.html` opened from disk (`file://`) |
| Prototype options | `prototype-options.md` | a saved option's `Run` command, in a scratch copy of the project |

## Baseline preconditions

- Python 3 and Google Chrome installed; nothing else.
- Plans driven through the Plan View are scratch copies (`scratch_project()`), except read-only looks at the real `plan/`.

## Proof and skip reporting

- Screenshot plus a DOM probe for every visual claim; the command, output and exit code for every server claim.
- Report an unreachable path with the attempted command and the unmet precondition (for example "skills/cross-plan/tools/serve-plan.py does not exist").
