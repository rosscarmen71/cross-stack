"""Plan 25's must-haves that hold across the whole skill: nothing written into the project, temp folder only,
no /cross-research, and the copied skills it uses left as they are."""
import hashlib
import os
import re

from test.helpers.base import Check, path, run_scoped
from test.plan_25 import SKILL, all_text, flat, h2

READ_ONLY_GIT = re.compile(r"^git (log|blame|show|diff|status)\b")
COPIED = {
    "skills/architect": "bc76cbe7c7cb5bcfe9b18b026ff9ea89d39197a5b919572c90bc9394ee06351b",
    "skills/third-party/matt_pocock/improve-codebase-architecture":
        "6de3a4340b080b2627482a25d4fa443e0306db3c328c1b16cf46e8f82c4f9cee",
}


def folder_hash(rel):
    root = path(rel)
    files = sorted(os.path.relpath(os.path.join(d, f), root)
                   for d, _, names in os.walk(root) if "__pycache__" not in d for f in names)
    digest = hashlib.sha256()
    for name in files:
        with open(os.path.join(root, name), "rb") as handle:
            digest.update(name.encode() + b"\0" + handle.read() + b"\0")
    return digest.hexdigest()


class NothingInTheProject(Check):
    PLAN = "25"
    GROUP = "plan"

    def test_it_never_changes_the_project_and_writes_only_to_its_session_folder(self):
        """NN1 and NN2: no file in the project changes, and every file it or a helper writes goes in one session
        folder under the system's temp folder, briefs and grounding notes included."""
        rules = flat(h2(self.require(SKILL), r"Non-Negotiables") or "")
        self.note(rules)
        self.assertContainsAll(rules, [r"Never change a file in the project",
                                       r"no commit, no branch, no `git worktree add`, no install",
                                       r"`<tmp>/cross-design-<YYYYMMDD-HHMMSS>/`", r"\$TMPDIR",
                                       r"Every file you or a helper writes goes there, briefs and grounding notes included"],
                               "SKILL.md Non-Negotiables")

    def test_every_git_command_it_runs_is_read_only(self):
        """NN1: a git command the skill tells it to run only reads; the others appear only after "no" or "never"."""
        offenders = []
        for rel, text in all_text().items():
            for line in text.splitlines():
                for cmd in re.findall(r"`(git [^`]+)`", line):
                    if READ_ONLY_GIT.match(cmd):
                        continue
                    if not re.search(r"(?i)\b(no|never)\b[^.]*`%s`" % re.escape(cmd), line):
                        offenders.append("%s: %s" % (rel, cmd))
        self.note("offenders: %r" % offenders)
        self.assertEqual(offenders, [])

    def test_the_page_and_sketches_go_in_the_session_folder(self):
        """NN2 and How: the page is copied into the session folder, reloads itself every 2 seconds, and is opened once."""
        page = flat(h2(self.require(SKILL), r"The Page") or "")
        self.note(page)
        self.assertContainsAll(page, [r"`<session folder>/page\.html`", r"open it once", r"every 2 seconds",
                                      r"never open it again", r"temporary"], "SKILL.md The Page")
        template = self.require("skills/cross-design/templates/page.html")
        self.assertRegex(template, r'<meta http-equiv="refresh" content="2">')
        self.assertRegex(template, r'<details id="for-the-plan">\s*<summary>For the plan')


class NoResearch(Check):
    PLAN = "25"
    GROUP = "plan"

    def test_cross_research_is_never_run_or_offered(self):
        """Out of scope and How: /cross-research is never run or offered; the maker's guide is read directly."""
        mentions = [(rel, l) for rel, text in all_text().items() for l in text.splitlines() if "/cross-research" in l]
        self.note("mentions: %r" % mentions)
        for rel, line in mentions:
            self.assertRegex(line, r"(?i)\b(no|never)\b", "%s mentions /cross-research without ruling it out" % rel)
        self.assertRegex(flat(self.require(SKILL)), r"read the tool maker's own guide yourself, quickly, and name it")


class CopiedSkillsUnchanged(Check):
    PLAN = "25"
    GROUP = "plan"

    @run_scoped
    def test_architect_and_matt_pococks_audit_are_byte_for_byte_unchanged(self):
        """NN7: skills/architect/ and improve-codebase-architecture/ match what they were when this plan was built."""
        for rel, want in COPIED.items():
            got = folder_hash(rel) if os.path.isdir(path(rel)) else None
            self.note("%s %s" % (rel, got))
            self.assertEqual(got, want, "%s changed" % rel)
