"""Checks of plan/plan-36.md (PRs you can review: Task PRs in every mode, the PR template, the PR Review, the tour,
the words entry and folded test code).

This project is still filed by plan, so these Checks are filed the old way (plan 36's How), with the Coverage Map in
test/plan-36-coverage.md and fixtures in test/fixtures/plan-36/. The Verification Layer was built at /cross-execute
step 2 with `plan items only`: this package holds the plan's own items that no Task covers. Each Task's Checks are
added here later by that Task's `checks` entry."""
import os
import re

from test.helpers.base import FIXTURES, Check

FIX = os.path.join(FIXTURES, "plan-36")
BASELINE = os.path.join(FIX, "baseline")
BASELINE_COMMIT = "84e0d15"


def flat(text):
    """Text with Markdown line breaks and runs of spaces folded, so a sentence split over lines still matches."""
    return re.sub(r"\s+", " ", text or "")


class Plan36Check(Check):
    PLAN = "36"
