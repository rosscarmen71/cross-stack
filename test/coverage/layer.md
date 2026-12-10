# Verification Layer

**Framework:** Python 3 unittest (standard library); run Python with PYTHONDONTWRITEBYTECODE=1
**Run all:** `python3 -m unittest discover -s test -t . && skills/cross-verification/tools/check-coverage-maps test`
**List all:** `PYTHONDONTWRITEBYTECODE=1 python3 -c "import unittest as u; l = u.TestLoader(); w = lambda s: [x for t in s for x in (w(t) if isinstance(t, u.TestSuite) else [t])]; [print(type(t).__module__.replace('.', '/') + '.py::' + type(t).__qualname__ + '.' + t._testMethodName) for t in w(l.discover('test', top_level_dir='.')) + w(l.loadTestsFromName('test.cross_research.plan_5_research_run_checks'))]" && printf '%s\n' plan/plan-22/run/install_test.py test/cross_critique/plan_29_broken_copy.py test/cross_execute/plan_35_practice_run.py test/cross_execute/plan_36_review_sample.py test/cross_map/plan_20_words_run.py test/cross_plan/plan_28_practice_run.py test/cross_research/plan_5_research_run.py test/cross_verification/plan_32_practice_run.py test/cross_verification/plan_33_practice_run.py test/cross_verification/plan_37_stub_claude.py test/cross_verification/plan_39_whole_run.py test/fixtures/plan-34/conftest.py`
**Verify skill:** .claude/skills/verify-cross-skills/SKILL.md
**Evidence:** test/evidence/
