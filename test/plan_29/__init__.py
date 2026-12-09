"""Checks of plan/plan-29.md (/cross-critique). A skill is Markdown an agent follows, so these Checks read the
instructions an agent gets, file by file, against the plan's Final Verification and the demo specs."""
import re

from test.helpers.base import Check, section

SKILL = "skills/cross-critique/SKILL.md"
CODE = "skills/cross-critique/playbooks/code.md"
TICKETS = "skills/cross-critique/playbooks/tickets.md"
SKILL_PLAYBOOK = "skills/cross-critique/playbooks/skill.md"
DESIGN = "skills/cross-design/SKILL.md"
DESIGN_EXISTS = "skills/cross-design/playbooks/exists.md"
DESIGN_ASKS = "skills/cross-design/playbooks/when-an-agent-asks.md"

ALWAYS = ["Wrong result", "Odd input", "Something failing", "Another computer", "Knock-on damage", "Weak tests"]
WHERE_IT_MAKES_SENSE = ["Interrupted or done twice", "Two at once", "Harmful input", "Getting past a block",
                        "Leaks", "Overload"]


def frontmatter(text):
    lines = text.split("\n")
    fields = {}
    if lines and lines[0] == "---" and "---" in lines[1:]:
        for line in lines[1:lines.index("---", 1)]:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


def positions(text, needles):
    """Index of the first match of each regex in text, or -1."""
    found = []
    for needle in needles:
        hit = re.search(needle, text, re.I)
        found.append(hit.start() if hit else -1)
    return found


class SkillText(Check):
    PLAN = "29"

    def sec(self, rel, heading, level=None):
        body = section(self.require(rel), heading, level)
        self.note("%s / %s:\n%s" % (rel, heading, body))
        self.assertIsNotNone(body, "%s has no heading matching %r" % (rel, heading))
        return body

    def assertInOrder(self, text, needles, where):
        at = positions(text, needles)
        self.note("%s order: %r" % (where, list(zip(needles, at))))
        self.assertNotIn(-1, at, "%s lacks: %s" % (where, [n for n, a in zip(needles, at) if a < 0]))
        self.assertEqual(at, sorted(at), "%s does not have them in this order: %s" % (where, needles))
