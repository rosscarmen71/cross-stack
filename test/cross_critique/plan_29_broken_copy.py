"""Proves each Check group of plan 29 turns red on a broken copy of the project.

Run from the project root: python3 -m test.cross_critique.plan_29_broken_copy
Each case copies the committed tree to a temp folder, breaks one thing, and runs one group with
CROSS_CHECK_ROOT pointing at the copy. It prints the failing Checks and exits non-zero if a group has none.
"""
import os
import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile

from test.helpers.base import PROJECT

PYTEST = [sys.executable, "-m", "pytest"] if importlib.util.find_spec("pytest") else [shutil.which("pytest")]


def edit(rel, old, new):
    def apply(root):
        full = os.path.join(root, rel)
        with open(full, encoding="utf-8") as handle:
            text = handle.read()
        assert old in text, "%s lacks %r" % (rel, old)
        with open(full, "w", encoding="utf-8") as handle:
            handle.write(text.replace(old, new, 1))
    return apply


def delete(rel):
    return lambda root: os.remove(os.path.join(root, rel))


CASES = [
    ("door row gone", "test/cross_critique/test_plan_29_task_1_code.py::Door",
     edit("rules/cross-doors.md", "| `/cross-critique` |", "| `/cross-critic` |")),
    ("door unlocked", "test/cross_critique/test_plan_29_task_1_code.py::Door",
     edit("skills/cross-critique/SKILL.md", "disable-model-invocation: true", "disable-model-invocation: false")),
    ("test team started without asking", "test/cross_critique/test_plan_29_task_1_code.py::Door",
     edit("skills/cross-critique/SKILL.md", "Start no tester until the user answers.", "Start the testers.")),
    ("a kind of attack dropped", "test/cross_critique/test_plan_29_task_1_code.py::Code",
     edit("skills/cross-critique/playbooks/code.md", "| Weak tests |", "| Tests |")),
    ("second agent not named", "test/cross_critique/test_plan_29_task_1_code.py::Code",
     edit("skills/cross-critique/playbooks/code.md", "Name `principle-maker-never-has-the-last-word` here and follow it. ", "")),
    ("exclude snippet writes the wrong line", "test/cross_critique/test_plan_29_task_1_code.py::Tickets",
     edit("skills/cross-critique/playbooks/tickets.md", "grep -qxF 'critique/' \"$f\" || { [ -z \"$(tail -c1 \"$f\")\" ] || echo >> \"$f\"; echo 'critique/' >> \"$f\"; }",
          "echo 'critique' >> \"$f\"")),
    ("closed problems come back", "test/cross_critique/test_plan_29_task_1_code.py::Tickets",
     edit("skills/cross-critique/playbooks/tickets.md", "Closed by the user: make nothing, unless", "Closed by the user: make it again, unless")),
    ("skill playbook missing", "test/cross_critique/test_plan_29_task_2_skill.py", delete("skills/cross-critique/playbooks/skill.md")),
    ("skill judged by reading", "test/cross_critique/test_plan_29_task_2_skill.py",
     edit("skills/cross-critique/playbooks/skill.md", "Never judge it only by reading it.", "Reading it is enough.")),
    ("interrogate changed", "test/whole_app/test_plan_29_plan_level.py",
     edit("skills/interrogate/SKILL.md", "# Interrogate", "# Interrogate!")),
    ("cross-research opened", "test/whole_app/test_plan_29_plan_level.py",
     edit("skills/cross-critique/playbooks/code.md", "Never open `/cross-research`.", "Open `/cross-research` for it.")),
    ("design side forgets critique tickets", "test/cross_design/test_plan_29_task_3_design.py::FindingTickets",
     edit("skills/cross-design/playbooks/exists.md", "`/cross-critique` leaves", "`/cross-review` leaves")),
    ("closed ticket not asked about", "test/cross_design/test_plan_29_task_3_design.py::TheFourCases",
     edit("skills/cross-design/playbooks/exists.md", "and ask whether to talk it through anyway (yes/no). On a no, stop.",
          "and go on.")),
    ("brought ticket searches everything", "test/cross_design/test_plan_29_task_3_design.py::TheFourCases",
     edit("skills/cross-design/playbooks/exists.md", "Skip steps 1 to 4 and go to step 5", "Go on from step 1")),
    ("comment written before the yes", "test/cross_design/test_plan_29_task_3_design.py::OneComment",
     edit("skills/cross-design/SKILL.md", "On a yes in a session that started from a critique ticket, add one comment",
          "In a session that started from a critique ticket, add a comment")),
    ("critique exception dropped", "test/cross_design/test_plan_29_task_3_design.py::OneComment",
     edit("skills/cross-design/SKILL.md", " The one exception: without GitHub, the one comment on a critique ticket "
          "(see \"How Every Session With The User Ends\") goes in that ticket's file in `critique/`.", "")),
    ("plan 25's agent playbook changed", "test/cross_design/test_plan_29_task_3_design.py::RestOfCrossDesign",
     edit("skills/cross-design/playbooks/when-an-agent-asks.md", "# When An Agent Asks", "# When An Agent Asks!")),
]

def copy_tree(dest):
    archive = subprocess.run(["git", "archive", "HEAD"], cwd=PROJECT, stdout=subprocess.PIPE, check=True).stdout
    subprocess.run(["tar", "-x", "-C", dest], input=archive, check=True)


def main():
    stayed_green = []
    for name, target, breaks in CASES:
        with tempfile.TemporaryDirectory() as root:
            copy_tree(root)
            breaks(root)
            run = subprocess.run(PYTEST + ["-q", "-p", "no:cacheprovider", target],
                                 cwd=PROJECT, env=dict(os.environ, CROSS_CHECK_ROOT=root),
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
        failed = re.findall(r"^FAILED (\S+)", run.stdout, re.M)
        print("%-40s %s  %s" % (name, "RED  " if failed else "GREEN", ", ".join(f.split("::")[-1] for f in failed)))
        if not failed:
            stayed_green.append(name)
    if stayed_green:
        print("stayed green on a broken copy: %s" % stayed_green)
        sys.exit(1)


if __name__ == "__main__":
    main()
