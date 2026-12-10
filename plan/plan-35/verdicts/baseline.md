Commit: 470e0a8619a40c030a401d69047b012d852d54a2

Red-first result of the Verification Handler of step 2, rolled up as it returned it. A judge that needs one Check's result reruns it at this commit.

| Check | Kind | Result |
|---|---|---|
| Every non-guard Check in `test/plan_35/` (63, plus failing subtests in 4 parent Checks) | new | fail |
| 12 guards in `test/plan_35/` (6 `Hook`, `Samples`, baseline sample, conflict sample, run-3 branches, principles guide, Must-have 6 guard) | guard | pass |
| `test.plan_32.test_task_1_checker.Templates.test_layer_template_has_exactly_the_fixed_shape` (altered) | existing | pass |
| Old Checks failing before the layer (plans 2, 3, 26, 28, 31, `test_switcher`): 79 at `58943c3` | existing | fail |
| `test/plan_31/test_task_1_checker.py::Behaviors::test_this_project_today` (reads live project state) | existing | fail |
| Every other old Check | existing | pass |

Whole suite at this commit: 142 failed, 634 passed, 25 skipped.
