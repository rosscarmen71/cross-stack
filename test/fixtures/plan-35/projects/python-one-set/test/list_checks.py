"""Print every Check id, one per line, in the form of the Check column."""
import unittest

def walk(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from walk(item)
        else:
            module, cls, name = item.id().rsplit(".", 2)
            yield "%s.py::%s" % (module.replace(".", "/"), name)

for check in sorted(walk(unittest.defaultTestLoader.discover("test", top_level_dir="."))):
    print(check)
