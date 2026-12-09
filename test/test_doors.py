"""Every skill is sorted as a door or a part in rules/cross-doors.md, and every door is locked.

The rules file is the one list. A door must set `disable-model-invocation: true` and must not describe itself
with "Use when" or "Use for", which invite Claude to start it by itself.
"""
import glob
import os
import re

from test.helpers.base import Check, ROOT, section

RULES = "rules/cross-doors.md"
INVITE = re.compile(r"\bUse (?:when|for)\b")


def skill_folders():
    """Folder path relative to skills/, for every folder with a SKILL.md, keyed by its basename."""
    found = {}
    for pattern in ("skills/*/SKILL.md", "skills/third-party/*/*/SKILL.md"):
        for skill in glob.glob(os.path.join(ROOT, pattern)):
            rel = os.path.relpath(os.path.dirname(skill), os.path.join(ROOT, "skills"))
            found[os.path.basename(rel)] = rel
    return found


def frontmatter(rel):
    with open(os.path.join(ROOT, "skills", rel, "SKILL.md"), encoding="utf-8") as handle:
        lines = handle.read().split("\n")
    fields = {}
    if lines and lines[0] == "---" and "---" in lines[1:]:
        for line in lines[1:lines.index("---", 1)]:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


class TestDoors(Check):
    PLAN = "21"

    def setUp(self):
        super().setUp()
        rules = self.require(RULES)
        doors_text = section(rules, r"^The doors$") or ""
        parts_text = section(rules, r"^The parts$") or ""
        first_cells = [row.split("|")[1] for row in doors_text.splitlines() if row.startswith("|")]
        self.doors = [name.lstrip("/") for cell in first_cells for name in re.findall(r"`([^`]+)`", cell)]
        self.parts = re.findall(r"`([^`]+)`", parts_text)
        self.folders = skill_folders()
        self.note("doors: %s" % self.doors)
        self.note("parts: %s" % self.parts)
        self.assertTrue(self.doors, "%s lists no doors under 'The doors'" % RULES)
        self.assertTrue(self.parts, "%s lists no parts under 'The parts'" % RULES)

    def assertNone(self, offenders):
        if offenders:
            self.fail("\n" + "\n".join(offenders))

    def test_every_skill_is_a_door_or_a_part(self):
        sorted_names = set(self.doors) | set(self.parts)
        bad = ["skills/%s is neither a door nor a part in %s" % (rel, RULES)
               for name, rel in sorted(self.folders.items()) if name not in sorted_names]
        self.assertNone(bad)

    def test_every_name_in_the_rules_has_a_folder(self):
        bad = ["%s lists %s, but there is no such skill folder" % (RULES, name)
               for name in self.doors + self.parts if name not in self.folders]
        self.assertNone(bad)

    def test_every_door_is_locked(self):
        bad = ["door %s has no lock (disable-model-invocation: true)" % name
               for name in self.doors
               if name in self.folders and frontmatter(self.folders[name]).get("disable-model-invocation") != "true"]
        self.assertNone(bad)

    def test_no_door_invites_starting_itself(self):
        bad = []
        for name in self.doors:
            if name not in self.folders:
                continue
            description = frontmatter(self.folders[name]).get("description", "")
            for sentence in re.split(r"(?<=[.!?])\s+", description):
                if INVITE.search(sentence):
                    bad.append("door %s's description invites starting it by itself: \"%s\"" % (name, sentence))
        self.assertNone(bad)
