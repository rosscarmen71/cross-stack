# Fixtures of plan 36 (PRs you can review)

* `baseline/`: every product file in plan 36's file scopes as committed at `84e0d15`, the Plan Branch before the build with plan 35's follow-up in
  (byte for byte the same as at `351094d`). Must-have 6
  (`test/plan_36/test_plan_level.py`) compares with it. `skills/cross-execute/templates/pr.md` and `.gitattributes`
  did not exist then.
* `old-layer.sha256`: the sha256 and path of every committed file under `test/` (the old Checks, their helpers and fixtures) outside the Road Map's
  file scopes at `84e0d15`, compiled `.pyc` files left out. The guard for "No other old Check may be loosened" compares
  with it.
* `review/`: the six prepared PRs of Task 36.1's Must-have 5 (`review/README.md`), built by `test/plan_36/review_sample.py`.
