"""Every skill and agent reads principle-work-like-a-professional at its start, and no principle does.

"At its start" means within the first 15 lines after the frontmatter. A skill or agent added later
without the line turns this red and is named.
"""
import glob
import os

from test.helpers.base import Check, ROOT

PRINCIPLE = "principle-work-like-a-professional"
WINDOW = 15


def start_of(full):
    with open(full, encoding="utf-8") as handle:
        lines = handle.read().split("\n")
    if lines and lines[0] == "---" and "---" in lines[1:]:
        lines = lines[lines.index("---", 1) + 1:]
    return "\n".join(lines[:WINDOW])


def files(pattern):
    return sorted(os.path.relpath(f, ROOT) for f in glob.glob(os.path.join(ROOT, pattern), recursive=True))


def is_principle(rel):
    return os.path.basename(os.path.dirname(rel)).startswith("principle-")


class TestWorkLikeAProfessional(Check):
    PLAN = "23"
    GROUP = "task-4"

    def assertNone(self, offenders):
        if offenders:
            self.fail("\n" + "\n".join(offenders))

    def test_every_skill_and_agent_reads_it_at_its_start(self):
        targets = [f for f in files("skills/**/SKILL.md") if not is_principle(f)] + files("agents/*/AGENT.md")
        self.note("checked %d files" % len(targets))
        self.assertTrue(targets, "found no skills or agents under %s" % ROOT)
        bad = ["%s does not read %s in its first %d lines" % (f, PRINCIPLE, WINDOW)
               for f in targets if PRINCIPLE not in start_of(os.path.join(ROOT, f))]
        self.assertNone(bad)

    def test_no_principle_reads_it(self):
        principles = [f for f in files("skills/principle-*/SKILL.md") if PRINCIPLE + "/" not in f]
        bad = ["%s is a principle and must not read %s" % (f, PRINCIPLE)
               for f in principles if PRINCIPLE in start_of(os.path.join(ROOT, f))]
        self.assertNone(bad)
