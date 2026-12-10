# Verification Layer

**Framework:** Python 3 unittest (standard library)
**Run all:** `python3 test/record_run.py && check-coverage-maps test`
**List all:** `python3 -c "import unittest as u; l = u.TestLoader(); w = lambda s: [x for t in s for x in (w(t) if isinstance(t, u.TestSuite) else [t])]; [print(type(t).__module__.replace('.', '/') + '.py::' + type(t).__qualname__ + '.' + t._testMethodName) for t in w(l.discover('test', top_level_dir='.'))]"`
**Verify skill:** none
**Evidence:** test/evidence/
