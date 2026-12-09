"""Must-haves 2 and 3 of plan 24, against the commit the plan started from.

Usage: python3 plan/plan-24/evidence/check_additions_only.py [base-ref]
"""
import subprocess, sys

BASE = sys.argv[1] if len(sys.argv) > 1 else "acb17bf"
EDITED = ["skills/cross-plan/SKILL.md", "skills/grill-how/SKILL.md", "skills/cross-verification/SKILL.md",
          "skills/cross-research/playbooks/scope-broad.md", "skills/cross-research/playbooks/scope-narrow.md",
          "docs/skill-catalogue.md", "docs/principles.md"]
NEW = ["skills/principle-shaping-or-settled-work/SKILL.md", "skills/principle-use-helpers-on-purpose/SKILL.md",
       "skills/principle-maker-never-has-the-last-word/SKILL.md"]
OUTSIDE_SCOPE_BUT_REQUIRED = ["test/plan_1/test_plan_level.py", "docs/images/build.py",
                              "docs/images/principle-shaping-or-settled-work.svg"]


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


SANCTIONED = {
    "Short rules the other skills cite by name. Five are mine:":
        "Short rules the other skills cite by name. Eight are mine:",
    "3. Add every batch to the to-do list in an order that respects the sequential marks. Whether parallel-safe "
    "batches are fanned out to sub-agents is decided by the executing agent, not by this skill.":
        "3. Add every batch to the to-do list in an order that respects the sequential marks. Whether parallel-safe "
        "batches are fanned out to sub-agents is decided by the executing agent, following "
        "`principle-use-helpers-on-purpose`, not by this skill.",
}


def kept(old, new):
    if new == old or SANCTIONED.get(old) == new:
        return True
    stem = old[:-1] if old.endswith(".") else old
    return new.startswith(stem) and len(new) > len(stem)


def missing_in_order(old_lines, new_lines):
    i, missing = 0, []
    for line in old_lines:
        j = i
        while j < len(new_lines) and not kept(line, new_lines[j]):
            j += 1
        if j == len(new_lines):
            missing.append(line)
        else:
            i = j + 1
    return missing


failures = []
for rel in EDITED:
    old = git("show", "%s:%s" % (BASE, rel)).splitlines()
    new = open(rel, encoding="utf-8").read().splitlines()
    gone = missing_in_order(old, new)
    print("%-50s old lines %4d, missing or reworded %d" % (rel, len(old), len(gone)))
    failures += ["%s: %r" % (rel, g) for g in gone]

old = git("show", "%s:skills/grill-how/SKILL.md" % BASE).splitlines()
new = open("skills/grill-how/SKILL.md", encoding="utf-8").read().splitlines()
added = [l for l in new if l not in old and l.strip()]
print("grill-how added lines:", added)
if len(added) != 1 or not added[0].startswith("**Principles:**"):
    failures.append("grill-how gained something other than one Principles line")

changed = sorted(set(git("diff", "--name-only", BASE, "--", ".", ":!plan/").split()) |
                 set(git("ls-files", "--others", "--exclude-standard", "--", ".", ":!plan/").split()))
changed = [c for c in changed if "__pycache__" not in c]
expected = sorted(EDITED + NEW + OUTSIDE_SCOPE_BUT_REQUIRED)
print("changed files outside plan/:", changed)
if changed != expected:
    failures.append("changed files differ: extra %r, absent %r" % (sorted(set(changed) - set(expected)),
                                                                     sorted(set(expected) - set(changed))))

print("FAIL\n" + "\n".join(failures) if failures else "PASS: additions only, and only the expected files changed")
sys.exit(1 if failures else 0)
