"""List every Check id, one per line, as <path>::<test name>. The Layer File's List all."""
import unittest


def walk(suite):
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from walk(test)
        else:
            yield test


for test in walk(unittest.defaultTestLoader.discover("test", top_level_dir=".")):
    print("%s.py::%s" % (type(test).__module__.replace(".", "/"), test._testMethodName))
