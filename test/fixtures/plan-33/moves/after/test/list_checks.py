"""List every Check id, one per line, as <path>::<Class>.<test name>, then the proof-run Checks. The Layer File's
List all."""
import unittest

PROOF_RUNS = ["test/reports/plan_2_words_run.py"]


def walk(suite):
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from walk(test)
        else:
            yield test


for test in walk(unittest.defaultTestLoader.discover("test", top_level_dir=".")):
    print("%s.py::%s.%s" % (type(test).__module__.replace(".", "/"), type(test).__name__, test._testMethodName))
for module in PROOF_RUNS:
    print(module)
