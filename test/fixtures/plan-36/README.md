# Fixtures of plan 36 (PRs you can review)

* `baseline/`: every product file in plan 36's file scopes as committed at `351094d`, before the build. Must-have 6
  (`test/plan_36/test_plan_level.py`) compares with it. `skills/cross-execute/templates/pr.md` and `.gitattributes`
  did not exist then.
* `old-layer.sha256`: the sha256 and path of every committed file under `test/` (the old Checks, their helpers and fixtures) outside the Road Map's
  file scopes at `351094d`, compiled `.pyc` files left out. The guard for "No other old Check may be loosened" compares
  with it.
* `review/`: the six prepared PRs of Task 36.1's Must-have 5 (`review/README.md`), built by `test/plan_36/review_sample.py`.
