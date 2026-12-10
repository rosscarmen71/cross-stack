"""Checks of plan/plan-40.md (Helpers and honest checking: builders' helpers as cross-runner-chef, the handover,
the judge's hunt beyond the Checks, the `Not proven` line and the opening line).

This project is still filed by plan, so these Checks are filed the old way (plan 40's How), with the Coverage Map in
test/plan-40-coverage.md and fixtures in test/fixtures/plan-40/. The Verification Layer was built at /cross-execute
step 2 with `plan items only`: this package holds the plan's own items that no Task covers. Each Task's Checks are
added here later by that Task's `checks` entry."""
import os

from test.helpers.base import FIXTURES, Check

FIX = os.path.join(FIXTURES, "plan-40")
BASELINE = os.path.join(FIX, "baseline")
BASELINE_COMMIT = "7c112aa"


class Plan40Check(Check):
    PLAN = "40"
