Commit: 21db7ee

| Check | Kind | Result |
|---|---|---|
| test.plan_40.test_task_4_tells_you (16 Checks: OpeningLine 6, Template 3, Review 3, ShippingAndReport 3, Slides 1) | new | fail |
| test.plan_40.test_task_4_tells_you guards (OpeningLine 2, Template 2) | guard | pass |
| test.plan_40.test_plan_level Must-have 8 guard | altered | pass |
| test.plan_36.test_plan_level Must-have 6 guard | altered | pass |
| every other Check | existing | as V3.md |

Whole suite at 21db7ee: 88 failed, 1007 passed, 50 skipped; new failures are the 16 new Checks, plus one port clash of two suites run at once (test_show_plan ServerRoutes), which passes alone.
