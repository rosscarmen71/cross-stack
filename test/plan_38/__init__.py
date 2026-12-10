"""Checks of plan/plan-38.md (Merges: one `Mode` setting, a hook that stops any agent merging into main, the Plan PR
as the approval, `tools/pr-watch`, `pr-events.md`, building on while a PR waits, and closed PRs).

This project is still filed by plan (plan 33 is not in this base), so these Checks are filed the old way, as plan 36's
were, with the Coverage Map in test/plan-38-coverage.md and fixtures in test/fixtures/plan-38/. The Verification Layer
was built at /cross-execute step 2 with `plan items only`: this package holds the plan's own items that no Task
covers. Each Task's Checks are added here later by that Task's `checks` entry."""
import os
import re

from test.helpers.base import FIXTURES, Check

FIX = os.path.join(FIXTURES, "plan-38")
BASELINE = os.path.join(FIX, "baseline")
BASELINE_COMMIT = "7c112aa"


def flat(text):
    """Text with Markdown line breaks and runs of spaces folded, so a sentence split over lines still matches."""
    return re.sub(r"\s+", " ", text or "")


class Plan38Check(Check):
    PLAN = "38"
