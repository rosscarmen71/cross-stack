"""Task 40.1: builders use helpers (plan/plan-40/task-1.md, task-1-demos/01-the-helper-and-the-hook.spec.md, rules 3 to 12
of demos/01-one-build-with-helpers.spec.md, slides 2 and 3 of its deck, and the hook parts of Must-haves 1 and 2).

The hook is run as Claude Code runs it: its own process, one JSON call on stdin, the agent's name as its argument, in a
scratch project made from test/fixtures/plan-40/hook/ (a Task `cross-plan-7-task-1` whose file list holds `reports/`
and `builder-tests/`, the layer at `test/`, in the old layout and in the one set). The agents and playbooks are Markdown
an agent reads, so the other Checks read that text, finding each rule by what it says. The drawing is opened in
Chrome as a reader sees it. What a live build does (practice run 1) needs a signed-in session and is listed
`uncovered` in test/plan-40-coverage.md.

chose running the real hook on sample calls over reading its code and over a live helper in a practice run, because
reading code proves nothing about what it refuses and a live helper needs a signed-in session no Check can start.
chose key phrases of each rule over whole sentences for handle-task.md, because the Sub-plan quotes only some of its
lines word for word; those it quotes (the agents, the playbooks, the report line, the README row) are held exactly."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from test.helpers.base import path, section
from test.helpers.svg import norm
from test.plan_40 import FIX, Plan40Check

HOOK = "agents/hooks/guard-verification-layer.py"
RUNNER = "agents/cross-runner-chef/AGENT.md"
SUB_CHEF = "agents/cross-execute-sub-chef/AGENT.md"
HANDLER = "agents/cross-verification-chef/AGENT.md"
EXEC_CHEF = "agents/cross-execute-chef/AGENT.md"
JUDGE = "agents/cross-judge-chef/AGENT.md"
EXECUTE = "skills/cross-execute/SKILL.md"
TASK = "skills/cross-execute/playbooks/handle-task.md"
FEATURE = "skills/cross-execute/playbooks/feature.md"
BUG_FIX = "skills/cross-execute/playbooks/bug-fix.md"
REFACTOR = "skills/cross-execute/playbooks/refactoring.md"
README = "README.md"
ARCHITECTURE = "docs/architecture.md"
AGENTS_SVG = "docs/images/agents.svg"
HELPERS_PRINCIPLE = "`principle-use-helpers-on-purpose`"
TASK_WORKTREE = "cross-plan-7-task-1"
HELPER = TASK_WORKTREE + "-h1"
LAYOUTS = {
    "old-layout": {"check": "test/plan_7/test_sales.py", "command": "python3 -m pytest -q"},
    "one-set": {"check": "test/reports/test_sales.py", "command": "python3 -m pytest -q && check-coverage-maps test"},
}
BUILDER_TESTS = "python3 -m pytest builder-tests -q"      # starts with the layer's `command:`, so only the allowance lets it
NOT_ON_LIST = "not on your entry's file list"
KINDS = ("cross-runner-chef", "cross-judge-chef", "cross-verification-chef")


def flat(text):
    """Text with Markdown line breaks and runs of spaces folded, so a sentence split over lines still matches."""
    return re.sub(r"\s+", " ", text or "")


class HelperProject:
    """A scratch project: plan/plan-7/ with the layer's paths file of one layout and the file list of the Task's worktree
    `cross-plan-7-task-1`, that worktree, its helper worktrees `-h1`, `-h2` (which has a file list of its own), `-h12`
    and `-hx`, a worktree `other-h1` whose `other` has no file list, and the scratch folder of the Task."""

    def __init__(self, check, layout):
        self.check = check
        self.hook = path(HOOK)
        self.root = tempfile.mkdtemp(prefix="cross-check-plan-40-hook-")
        check.addCleanup(shutil.rmtree, self.root, True)
        plan = os.path.join(self.root, "plan", "plan-7")
        os.makedirs(os.path.join(plan, "file-scopes"))
        os.makedirs(os.path.join(self.root, ".git"))                        # the project root is a checkout
        shutil.copy(os.path.join(FIX, "hook", layout, "verification-layer-paths.txt"), plan)
        shutil.copy(os.path.join(FIX, "hook", "file-list.txt"), os.path.join(plan, "file-scopes", TASK_WORKTREE + ".txt"))
        shutil.copy(os.path.join(FIX, "hook", "own-file-list.txt"),
                    os.path.join(plan, "file-scopes", TASK_WORKTREE + "-h2.txt"))
        with open(os.path.join(plan, "execution-queue.md"), "w") as handle:
            handle.write("# Execution Queue\n")
        for name in (TASK_WORKTREE, HELPER, TASK_WORKTREE + "-h2", TASK_WORKTREE + "-h12", TASK_WORKTREE + "-hx",
                     "other-h1"):
            folder = self.worktree(name)
            for sub in ("reports", "billing", "stock", "builder-tests", "test/plan_7", "test/reports", "plan/plan-7"):
                os.makedirs(os.path.join(folder, sub))
            with open(os.path.join(folder, ".git"), "w") as handle:
                handle.write("gitdir: elsewhere\n")
        os.makedirs(os.path.join(self.worktree("scratch-" + TASK_WORKTREE), "arena"))
        check.note("layout %s, paths file:\n%s" % (layout, open(os.path.join(plan, "verification-layer-paths.txt")).read()))

    def worktree(self, name):
        return os.path.join(self.root, ".cross-worktrees", name)

    def call(self, tool, cwd_name=HELPER, **tool_input):
        """(exit code, stderr) of the hook for one call by a `cross-runner-chef` helper working in `cwd_name`."""
        cwd = self.worktree(cwd_name)
        for key in ("file_path", "path"):
            if key in tool_input and not os.path.isabs(tool_input[key]):
                tool_input[key] = os.path.normpath(os.path.join(cwd, tool_input[key]))
        payload = {"tool_name": tool, "tool_input": tool_input, "cwd": cwd, "agent_type": "cross-runner-chef",
                   "hook_event_name": "PreToolUse"}
        result = subprocess.run([sys.executable, self.hook, "cross-runner-chef"], input=json.dumps(payload),
                                capture_output=True, text=True)
        shown = {k: (os.path.relpath(v, self.root) if k in ("file_path", "path") else v) for k, v in tool_input.items()}
        self.check.note("cross-runner-chef in %-26s %-5s %-80s -> %d %s" % (
            cwd_name, tool, json.dumps(shown)[:80], result.returncode, result.stderr.strip()))
        return result.returncode, result.stderr.strip()


class HelperHook(Plan40Check):
    """The hook's sample calls of the Task spec (Examples), from `cross-runner-chef` in `cross-plan-7-task-1-h1`, in both
    layouts, and the spec's Hook rule (Must-haves 1 and 2, rule 6 of demo 01)."""
    GROUP = "task-1"

    def each(self):
        for layout, facts in LAYOUTS.items():
            yield layout, facts, HelperProject(self, layout)

    def allowed(self, project, tool, why, **tool_input):
        code, err = project.call(tool, **tool_input)
        self.assertEqual(code, 0, "%s: expected the hook to allow it, found it refused (exit %d): %s" % (why, code, err))

    def refused(self, project, tool, why, reason, **tool_input):
        code, err = project.call(tool, **tool_input)
        self.assertEqual(code, 2, "%s: expected the hook to refuse it, found exit %d (%s)" % (why, code, err or "allowed"))
        self.assertIn(reason, err, "%s: expected the refusal to say %r, found %r" % (why, reason, err))

    def test_a_helper_edit_outside_the_tasks_file_list_is_refused(self):
        """Spec Examples row 2, Must-have 2: `billing/tax.py` is not on `file-scopes/cross-plan-7-task-1.txt`."""
        for layout, facts, project in self.each():
            for tool in ("Edit", "Write"):
                with self.subTest(layout=layout, tool=tool):
                    self.refused(project, tool, "%s of billing/tax.py in %s (%s)" % (tool, HELPER, layout), NOT_ON_LIST,
                                 file_path="billing/tax.py", old_string="a", new_string="b", content="x")

    def test_a_helper_numbered_past_nine_uses_the_tasks_file_list(self):
        """Spec Hook rule: `<name>-h<k>` with `k` a number, so `-h12` is a helper worktree of `cross-plan-7-task-1`."""
        for layout, facts, project in self.each():
            with self.subTest(layout=layout):
                name = TASK_WORKTREE + "-h12"
                self.refused(project, "Edit", "Edit of billing/tax.py in %s" % name, NOT_ON_LIST, cwd_name=name,
                             file_path="billing/tax.py", old_string="a", new_string="b")
                self.allowed(project, "Edit", "Edit of reports/sales.py in %s" % name, cwd_name=name,
                             file_path="reports/sales.py", old_string="a", new_string="b")

    def test_guard_a_helper_edit_on_the_tasks_file_list_is_allowed(self):
        """Spec Examples rows 1 and 7, Must-have 2: `reports/sales.py` and `builder-tests/test_sales.py` are on the list."""
        for layout, facts, project in self.each():
            with self.subTest(layout=layout):
                self.allowed(project, "Edit", "Edit of reports/sales.py", file_path="reports/sales.py",
                             old_string="a", new_string="b")
                self.allowed(project, "Write", "Write of builder-tests/test_sales.py",
                             file_path="builder-tests/test_sales.py", content="x")

    def test_guard_a_helper_never_reads_searches_edits_or_runs_a_check(self):
        """Spec Examples rows 3 to 5, Must-have 1: a read, a search, an edit and a run of a Check, in both layouts."""
        for layout, facts, project in self.each():
            check = facts["check"]
            with self.subTest(layout=layout):
                self.refused(project, "Read", "Read of " + check, "never opened by the agent doing the work",
                             file_path=check)
                self.refused(project, "Grep", "Grep (content) of the helper worktree", "would show lines of the",
                             pattern="def test", path=".", output_mode="content")
                self.refused(project, "Glob", "Glob of " + os.path.dirname(check), "do not search the Verification Layer",
                             pattern=os.path.dirname(check) + "/*.py")
                self.refused(project, "Edit", "Edit of " + check, "only a Verification Handler changes the",
                             file_path=check, old_string="a", new_string="b")
                self.refused(project, "Bash", "the layer's command", "only a judge runs Checks",
                             command=facts["command"])
                self.refused(project, "Bash", "cat " + check, "never open", command="cat " + check)

    def test_guard_a_helper_may_run_the_builder_tests_command(self):
        """Spec Examples row 6 and Builder Tests rule: plan 35's allowance holds for a helper."""
        for layout, facts, project in self.each():
            with self.subTest(layout=layout):
                self.allowed(project, "Bash", "the builder-tests command", command=BUILDER_TESTS)

    def test_guard_a_helper_never_writes_the_plan_files(self):
        """Spec Examples row 8: `plan/plan-7/execution-queue.md`, in the project and inside the helper's worktree."""
        for layout, facts, project in self.each():
            with self.subTest(layout=layout):
                queue = os.path.join(project.root, "plan", "plan-7", "execution-queue.md")
                for target in (queue, "plan/plan-7/execution-queue.md"):
                    self.refused(project, "Edit", "Edit of " + target, "only the Execution Agent writes the plan files",
                                 file_path=target, old_string="a", new_string="b")

    def test_guard_the_scratch_folder_and_worktrees_with_no_list_stay_unlimited(self):
        """Spec Examples row 9 and Hook rule: a worktree with neither list stays unlimited, as today."""
        for layout, facts, project in self.each():
            with self.subTest(layout=layout):
                scratch = project.worktree("scratch-" + TASK_WORKTREE)
                self.allowed(project, "Write", "Write in the scratch folder", file_path=os.path.join(scratch, "arena", "a.py"),
                             content="x")
                for name in ("other-h1", TASK_WORKTREE + "-hx"):
                    self.allowed(project, "Edit", "Edit of billing/tax.py in %s (no list of its own or of its name)" % name,
                                 cwd_name=name, file_path="billing/tax.py", old_string="a", new_string="b")

    def test_guard_a_helper_worktree_with_its_own_file_list_keeps_it(self):
        """Spec Hook rule: `cross-plan-7-task-1-h2.txt` holds `stock/`, so it, not the Task's list, holds the helper."""
        for layout, facts, project in self.each():
            name = TASK_WORKTREE + "-h2"
            with self.subTest(layout=layout):
                self.allowed(project, "Edit", "Edit of stock/page.py in " + name, cwd_name=name,
                             file_path="stock/page.py", old_string="a", new_string="b")
                self.refused(project, "Edit", "Edit of reports/sales.py in " + name, NOT_ON_LIST, cwd_name=name,
                             file_path="reports/sales.py", old_string="a", new_string="b")

    def test_hook_says_cross_runner_chef_is_every_agent_a_builder_starts(self):
        """Sub-plan How: the docstring's `cross-runner-chef` line says "every agent an Execution Sub-agent starts, other
        than its judge or Verification Handler"."""
        text = self.require(HOOK)
        doc = flat(text.split('"""')[1] if text.count('"""') >= 2 else "")
        entry = re.search(r"cross-runner-chef (.*?)(?= cross-execute-chef )", doc)
        self.note("docstring entry: %r" % (entry.group(1) if entry else None))
        self.assertTrue(entry, "expected a `cross-runner-chef` entry in the hook's docstring, found none")
        self.assertIn("every agent an Execution Sub-agent starts, other than its judge or Verification Handler",
                      entry.group(1), "expected the docstring's cross-runner-chef entry to name every agent a builder "
                      "starts, found: %s" % entry.group(1))
        self.assertNotIn("for arena or interrogate", entry.group(1), "the entry still limits it to arena or interrogate")


class AgentText(Plan40Check):
    """The four agents and the Parallel entries rule (Sub-plan How, rules 3, 4 and 11, plan Final Verification)."""
    GROUP = "task-1"

    def front(self, rel):
        text = self.require(rel)
        hit = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        self.assertTrue(hit, "%s has no frontmatter" % rel)
        return hit.group(1), flat(text[hit.end():])

    def has(self, text, needles, where):
        absent = [n for n in needles if n not in text]
        for n in needles:
            self.note("%-90s %s" % (n[:90], "found" if n in text else "NOT FOUND"))
        self.assertEqual(absent, [], "%s: expected, word for word, found missing: %s" % (where, " | ".join(absent)))

    def lacks(self, text, needles, where):
        present = [n for n in needles if n in text]
        for n in needles:
            self.note("%-90s %s" % (n[:90], "STILL THERE" if n in present else "gone"))
        self.assertEqual(present, [], "%s: expected these old words gone, found: %s" % (where, " | ".join(present)))

    def test_runner_is_the_agent_for_every_helper_lookup_and_contest_agent(self):
        """Plan How and Final Verification: the new description; Sub-plan How: L18 word for word."""
        head, body = self.front(RUNNER)
        self.has(flat(head), ["An agent that an Execution Sub-agent starts as a helper: one part of its Task, a lookup, "
                              "or one agent of an `arena`, `interrogate` or other skill a step names"],
                 RUNNER + " description")
        self.lacks(flat(head), ["starts for one `arena` or `interrogate`"], RUNNER + " description")
        self.has(body, ["An Execution Sub-agent of one run of `/cross-execute` started you as its helper: for one part "
                        "of its Task, a lookup, or one agent of an `arena`, `interrogate` or other skill a step names. "
                        "Do what your brief asks, in the folder it names, and commit only on the branch it names."],
                 RUNNER)
        self.lacks(body, ["started you for one `arena` or `interrogate`"], RUNNER)

    def test_runner_part_too_big_goes_back_to_its_builder(self):
        """Rule 4, Sub-plan How: L22 keeps "you start no agents" and plan 35's words, and adds the sentence, in that
        same paragraph."""
        text = self.require(RUNNER)
        body = text[re.match(r"^---\n.*?\n---\n", text, re.S).end():] if text.startswith("---\n") else text
        paragraphs = [flat(p).strip() for p in re.split(r"\n\s*\n", body)]
        l22 = [p for p in paragraphs if "you start no agents." in p]
        self.note("paragraphs holding \"you start no agents.\": %r" % l22)
        self.assertEqual(len(l22), 1, "%s: expected one paragraph holding \"you start no agents.\", found %d"
                         % (RUNNER, len(l22)))
        self.has(l22[0], ["You never open the layer and never write Checks: you never write, open or run a Check, and "
                          "you start no agents.",
                          "If your part is too big to do well alone, say so in your Return; your builder splits it.",
                          "You write Builder Tests in the Builder Tests place (ADR 0036)."],
                 RUNNER + " L22 (the paragraph with \"you start no agents.\")")

    def test_guard_runner_still_cannot_start_agents_and_carries_the_hook(self):
        """Rule 4, plan How: its frontmatter, hook line and `disallowedTools: Agent` do not change."""
        head, body = self.front(RUNNER)
        self.note(head)
        self.assertRegex(head, r"(?m)^disallowedTools: Agent$", "expected `disallowedTools: Agent` in %s" % RUNNER)
        self.assertIn('cross-guard-verification-layer.py" cross-runner-chef', head,
                      "expected the hook line for cross-runner-chef in %s" % RUNNER)

    def test_guard_the_judge_starts_no_agents(self):
        """Rule 3: "The judge starts none." `cross-judge-chef` keeps `Agent` in `disallowedTools`, has no `Agent` in
        `tools`, and still tells the judge it starts no agents."""
        head, body = self.front(JUDGE)
        self.note(head)
        fields = dict((k.strip(), v.strip()) for k, v in re.findall(r"(?m)^(\w+):(.*)$", head))
        blocked = [t.strip() for t in fields.get("disallowedTools", "").split(",")]
        tools = [t.strip() for t in fields.get("tools", "").split(",")]
        self.assertIn("Agent", blocked, "expected `Agent` in the `disallowedTools` of %s, found: %r" % (JUDGE, blocked))
        self.assertNotIn("Agent", tools, "expected no `Agent` in the `tools` of %s, found: %r" % (JUDGE, tools))
        self.assertIn("You start no agents.", body, "expected \"You start no agents.\" in %s, found none" % JUDGE)

    def test_sub_chef_may_start_helpers_as_cross_runner_chef(self):
        """Rule 3, Sub-plan How: `cross-execute-sub-chef` L22 word for word."""
        head, body = self.front(SUB_CHEF)
        # The Sub-plan's sentence word for word; plan 36 (test/plan_36, Task 36.2) also asks this line to name the PR
        # Review, so "(`cross-judge-chef`, including the PR Review)" is accepted in place of "(`cross-judge-chef`)".
        sentence = re.compile(re.escape(
            "The agents you may start are one judge (`cross-judge-chef`) or one Verification Handler "
            "(`cross-verification-chef`) at a time, and any helper, lookup or `arena` or `interrogate` agent as "
            "`cross-runner-chef`, as your playbook says. Your hook does not cover the agents you start, and "
            "`cross-runner-chef` carries the same hook as you.").replace(
            re.escape("(`cross-judge-chef`)"), re.escape("(`cross-judge-chef`") + "(, including the PR Review)?" + re.escape(")")))
        hit = sentence.search(body)
        self.note("Sub-plan sentence: %s" % ("found: %r" % hit.group(0) if hit else "NOT FOUND"))
        self.assertTrue(hit, "%s: expected the Sub-plan's L22 sentence (\"The agents you may start are one judge ... "
                             "carries the same hook as you.\"), found none" % SUB_CHEF)
        self.lacks(body, ["The only agents you may start are"], SUB_CHEF)

    def test_verification_handler_starts_its_helpers_as_itself(self):
        """Rule 3, Sub-plan How, plan Final Verification: the one new bullet."""
        head, body = self.front(HANDLER)
        bullets = [l for l in self.require(HANDLER).splitlines() if l.startswith("* **Helpers:**")]
        self.note("Helpers bullets: %r" % bullets)
        self.assertEqual(bullets, ["* **Helpers:** start every helper as `cross-verification-chef`, so the same hook holds "
                                   "it (decision record 0018)."],
                         "expected one bullet `* **Helpers:** start every helper as `cross-verification-chef`, ...` in %s"
                         % HANDLER)

    def test_helpers_do_not_count_toward_parallel_entries(self):
        """Rule 11, plan Final Verification: /cross-execute step 3.2 and the `Parallel entries` row add its helpers to
        the agents a sub-agent starts that do not count."""
        rule = next((l for l in self.require(EXECUTE).splitlines() if l.startswith("* **Parallel entries.**")), "")
        row = next((l for l in self.require(EXEC_CHEF).splitlines() if l.startswith("| Parallel entries |")), "")
        for where, text, sentence in (
                (EXECUTE + " step 3.2", rule, r"[^.]*agents it starts itself do not count[^.]*\."),
                (EXEC_CHEF + " Parallel entries row", row, r"The agents a sub-agent starts itself \([^)]*\) do not count\.")):
            hit = re.search(sentence, text)
            self.note("%s: %r" % (where, hit.group(0) if hit else text))
            with self.subTest(where=where):
                self.assertTrue(hit, "expected the sentence on the agents a sub-agent starts that do not count in %s, "
                                     "found: %s" % (where, text))
                self.assertRegex(hit.group(0), r"\bits helpers\b",
                                 "expected `its helpers` among the agents that do not count in %s, found: %s"
                                 % (where, hit.group(0)))
                self.assertRegex(hit.group(0), r"one judge or Verification Handler at a time")


class HandleTask(Plan40Check):
    """`handle-task.md`: the Rules' "The agents you start.", step 3 items 4 and 5, and step 5.4's `Helpers` line (rules 3
    to 12 of demo 01, the Task spec's Behaviors and Other Specs)."""
    GROUP = "task-1"

    def rules(self):
        body = section(self.require(TASK), r"^Rules For The Execution Sub-agent$", 2)
        self.assertIsNotNone(body, "%s has no section `Rules For The Execution Sub-agent`" % TASK)
        return body

    def agents_rule(self):
        """The Rules bullet "The agents you start.", with its sub-bullets and lines, up to the next top-level bullet."""
        lines = self.rules().splitlines()
        start = next((i for i, l in enumerate(lines) if l.startswith("* **The agents you start.**")), None)
        self.note("Rules bullet found at line %r of the section" % start)
        self.assertIsNotNone(start, "expected a Rules bullet `* **The agents you start.**` in %s, found none" % TASK)
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("* ")), len(lines))
        return flat("\n".join(lines[start:end]))

    def step_3(self):
        body = section(self.require(TASK), r"^3\. Create Actionable Items$", 3)
        self.assertIsNotNone(body, "%s has no step `3. Create Actionable Items`" % TASK)
        return body

    def item(self, number, title):
        """Item `number.` of step 3's top-level list (with its sub-items), which must open with `**title**`."""
        lines = self.step_3().splitlines()
        start = next((i for i, l in enumerate(lines) if re.match(r"^%d\. " % number, l)), None)
        self.assertIsNotNone(start, "expected item %d of step 3 in %s, found none" % (number, TASK))
        end = next((i for i in range(start + 1, len(lines)) if re.match(r"^\d+\. ", lines[i])), len(lines))
        text = flat("\n".join(lines[start:end]))
        self.note("step 3 item %d: %s" % (number, text))
        self.assertTrue(text.startswith("%d. **%s**" % (number, title)),
                        "expected step 3 item %d to open with **%s**, found: %s" % (number, title, text[:120]))
        return text

    def parts(self):
        return self.item(4, "Hand out parts.")

    def report_block(self):
        """The lines, stripped, of the fenced block of step 5.4 ("4. **Report**"), up to step 5's next numbered item."""
        body = section(self.require(TASK), r"^5\. Wrap Up$", 3)
        self.assertIsNotNone(body, "%s has no step `5. Wrap Up`" % TASK)
        lines = body.splitlines()
        start = next((i for i, l in enumerate(lines) if re.match(r"^4\. \*\*Report\*\*", l)), None)
        self.assertIsNotNone(start, "expected step 5.4 `4. **Report**` in %s, found none" % TASK)
        end = next((i for i in range(start + 1, len(lines)) if re.match(r"^\d+\. ", lines[i])), len(lines))
        fences = [i for i in range(start + 1, end) if lines[i].strip().startswith("```")]
        self.assertGreaterEqual(len(fences), 2, "expected a fenced report block in step 5.4 of %s" % TASK)
        block = [l.strip() for l in lines[fences[0] + 1:fences[1]]]
        self.note("step 5.4 report block:\n" + "\n".join(block))
        return block

    def expect(self, text, needles, where, literal=()):
        absent = []
        for n in literal:
            self.note("%-90s %s" % (n[:90], "found" if n in text else "NOT FOUND"))
            if n not in text:
                absent.append(n)
        for n in needles:
            hit = re.search(n, text, re.I)
            self.note("%-90s %s" % (n[:90], ("found: %r" % hit.group(0)[:80]) if hit else "NOT FOUND"))
            if not hit:
                absent.append(n)
        self.assertEqual(absent, [], "%s: expected, found missing: %s" % (where, " | ".join(absent)))

    def test_rules_the_agents_you_start(self):
        """Sub-plan How, rules 3, 10 and 11: the three cases, the two-judges sentence kept, `Parallel entries`."""
        self.assertNotIn("One agent of your own at a time", self.require(TASK),
                         "expected \"One agent of your own at a time\" replaced, found it still in %s" % TASK)
        rule = self.agents_rule()
        self.note(rule)
        self.expect(rule, [
            r"one judge \(`cross-judge-chef`\)[^.;]*one Verification Handler \(`cross-verification-chef`\) at a time",
            r"helpers and lookups[^.;]*`cross-runner-chef`[^.;]*side by side with each other and with (that|your) one judge",
            r"helpers and lookups[^.;]*(each )?in its own worktree",
            r"`arena` or (one )?`interrogate` at a time[^.;]*`cross-runner-chef`|`cross-runner-chef`[^.;]*one `arena` or "
            r"(one )?`interrogate` at a time",
            r"do not count toward `Parallel entries`",
        ], "%s Rules, The agents you start" % TASK,
            literal=["This keeps two judges from running Checks over each other in the same worktree.", HELPERS_PRINCIPLE])

    def test_guard_every_agent_a_builder_starts_is_one_of_three_kinds(self):
        """Task spec rule "Every agent a builder starts" and rule 3: the builder's texts name no other agent type."""
        # Agent type names are matched case for case, so `plan` (a kind of entry) is not taken for the `Plan` agent.
        others = re.compile(r"`(general-purpose|Explore|Plan|claude|cross-execute-chef|cross-research-chef)`|"
                            r"(?i:\b(general-purpose|Explore) (agent|sub-agent))")
        found = []
        for rel in (TASK, FEATURE, BUG_FIX, REFACTOR, SUB_CHEF):
            text = self.require(rel)
            if rel == TASK:
                text = self.rules() + "\n" + self.step_3()
            if rel == SUB_CHEF:
                text = re.sub(r"(?s)^---.*?---", "", text)
            for hit in others.finditer(text):
                found.append("%s: %s" % (rel, hit.group(0)))
        # the builder's own kind, `cross-execute-sub-chef`, is named for its hook, never as an agent it starts
        named = sorted(set(re.findall(r"`(cross-[a-z-]+-chef)`", self.rules() + self.step_3())) - {"cross-execute-sub-chef"})
        self.note("other agent types named: %r\nchef kinds named in Rules and step 3: %r" % (found, named))
        self.assertEqual(found, [], "expected only %s as agents a builder starts, found: %r" % (", ".join(KINDS), found))
        self.assertEqual([k for k in named if k not in KINDS], [], "expected only %s in the Rules and step 3, found %r"
                         % (", ".join(KINDS), named))

    def test_step_3_hand_out_parts_says_when_to_split(self):
        """Rule 5, Task spec Behaviors 1 and 3: after task-decompose, by the principle, parts sharing no files, the
        shared choices committed first, 3 or more parts of real work or 2 big ones."""
        first = flat(self.step_3()).split(" 2. ")[0]
        self.assertIn("task-decompose.md", first, "expected step 3 item 1 still to run task-decompose.md first")
        self.expect(self.parts(), [r"share no files", r"(choice|choices)[^.]*(shar)[^.]*commit|commit[^.]*shared choice",
                                   r"Task Branch", r"\b3 or more parts\b", r"\b2 big ones\b"],
                    "%s step 3 item 4" % TASK, literal=[HELPERS_PRINCIPLE])

    def test_step_3_each_writing_helper_gets_its_own_worktree(self):
        """Rule 6, Task spec Behavior 1, plan How: the worktree, the branch, `<k>` from 1, and the git command."""
        self.expect(self.parts(), [r"(count\w* )?from 1", r"`cross-runner-chef`"], "%s step 3 item 4" % TASK, literal=[
            "git worktree add -b <task branch>-h<k> <project root>/.cross-worktrees/<task worktree>-h<k> HEAD",
            "<task branch>-h<k>", "<project root>/.cross-worktrees/<task worktree>-h<k>"])

    def test_step_3_a_helpers_brief_and_return(self):
        """Rule 7, Task spec Behavior 1: the five parts of the Brief and what the Return holds."""
        self.expect(self.parts(), [
            r"goal of the Task and of its part", r"\bwhy\b", r"files it may change", r"what has been tried",
            r"what to send back", r"Return[^.]*what is done", r"what is not", r"surprises", r"commits",
            r"Builder Tests? it added or changed"],
            "%s step 3 item 4 (the Brief)" % TASK, literal=[
                "`Out of scope`", "`Permissions`", "never open the Verification Layer", "commit only on your branch",
                "start no agents"])

    def test_step_3_helpers_write_builder_tests(self):
        """Rule 8, Task spec rule Builder Tests: in the Builder Tests Place, and they may run the `builder-tests:` command."""
        self.expect(self.parts(), [r"Builder Tests (in the )?Builder Tests [Pp]lace", r"`builder-tests:`"],
                    "%s step 3 item 4" % TASK)

    def test_step_3_the_builder_reads_each_diff_then_merges_and_cleans_up(self):
        """Rule 9, Task spec Behavior 2, plan How: `git diff <start>..<helper branch>`, `git merge --no-ff`, then
        `git worktree remove` and `git branch -d`, in that order; undone work done again or handed to a fresh helper."""
        text = self.parts()
        steps = [r"git diff <start>\.\.", r"git merge --no-ff", r"git worktree remove", r"git branch -d"]
        where = [re.search(s, text) for s in steps]
        self.note("positions: %r" % [(s, w.start() if w else None) for s, w in zip(steps, where)])
        self.assertEqual([s for s, w in zip(steps, where) if not w], [], "expected each of the four git commands in "
                         "%s step 3 item 4" % TASK)
        starts = [w.start() for w in where]
        self.assertEqual(starts, sorted(starts), "expected diff, then merge --no-ff, then worktree remove, then branch "
                                                 "-d, found another order")
        self.expect(text, [r"undone[^.]*(yourself|fresh helper)|(yourself|fresh helper)[^.]*undone"],
                    "%s step 3 item 4" % TASK)

    def test_step_3_one_task_one_check_one_pr(self):
        """Rule 10, Task spec Behavior 2: a verification point only once every helper of its part is merged."""
        self.expect(self.parts(), [
            r"verification point[^.]*only once[^.]*merged|verification point[^.]*after[^.]*merged|"
            r"merged[^.]*before[^.]*verification point",
            r"one judge", r"one Task'?s own verification|own verification of the whole Task", r"one Task PR"],
            "%s step 3 item 4" % TASK)

    def test_step_3_side_by_side_and_a_refused_start(self):
        """Rule 11, the Task spec's Not shown ("A refused start ... a text Check on handle-task.md only")."""
        self.expect(self.parts(), [
            r"side by side", r"\b3 to 5\b", r"not a limit",
            r"refuse[sd]? to start[^.]*(yourself|itself)|(yourself|itself)[^.]*refuse[sd]? to start",
            r"never skipped for lack of a place[^.]*\bit waits\b"], "%s step 3 item 4" % TASK)

    def test_step_3_a_part_too_big_an_undone_part_and_a_conflict(self):
        """Rule 4 and the Sub-plan's Other Specs: a part too big comes back; an undone part leaves its branch unmerged
        and is deleted; a conflicting merge follows merge.md and is noted for road map evolution."""
        self.expect(self.parts(), [
            r"too big[^.]*\bsplit\w*\b[^.]*\bagain\b[^.]*\bor\b[^.]*\b(yourself|itself)\b",
            r"unmerged|not merged|without merging", r"delet\w+ (it|the branch|its branch)|`git branch -D`",
            r"conflict[^.]*`?\.?/?merge\.md`?", r"Notes for road map evolution"], "%s step 3 item 4" % TASK)

    def test_step_3_a_big_search_goes_to_one_read_only_lookup_helper(self):
        """Rule 5 and 6, Task spec Behavior 4: item 5, a `cross-runner-chef` working read-only in your worktree."""
        self.expect(self.item(5, "A big search"), [r"\b(one|a single|only one) lookup helper", r"`cross-runner-chef`",
                                                   r"read-only", r"in your (own )?worktree",
                                                   r"quick lookup[^.]*yourself"],
                    "%s step 3 item 5" % TASK, literal=[HELPERS_PRINCIPLE])

    def test_report_has_the_helpers_line(self):
        """Rule 12, Task spec Behavior 3: step 5.4's report gains the line, word for word."""
        lines = self.report_block()
        self.assertIn('- **Helpers:** <one line each: part · worktree · merged at <commit> or what was left undone, or '
                      '"none">', lines, "expected the `Helpers` line in the report block of step 5.4 of %s, found: %r"
                      % (TASK, lines))
        self.assertIn("Helpers", self.parts(), "expected step 3 item 4 to say what goes in the report's `Helpers` line")


class Playbooks(Plan40Check):
    """The three Execution Playbooks (Sub-plan How, plan Final Verification: no longer "yourself" with no other agents,
    each pointing to `principle-use-helpers-on-purpose`)."""
    GROUP = "task-1"

    def line(self, rel, start):
        found = [l for l in self.require(rel).splitlines() if l.startswith(start)]
        self.note("%s, line starting %r: %r" % (rel, start, found))
        self.assertEqual(len(found), 1, "expected one line of %s starting %r, found %d" % (rel, start, len(found)))
        return found[0]

    def test_feature_builds_it_itself_or_hands_parts_to_helpers(self):
        line = self.line(FEATURE, "**You own the design. Plan, review, verify.**")
        self.assertEqual(line, "**You own the design. Plan, review, verify.** Build it yourself, or hand separate parts to "
                               "helpers as `handle-task.md` step 3 says (`principle-use-helpers-on-purpose`).",
                         "expected feature.md L8 as the Sub-plan's How gives it")
        code = self.line(FEATURE, "5. Write the code")
        self.assertTrue(code.startswith("5. Write the code, yourself or through helpers, with a specific scope (file "
                                        "paths, named data shape"),
                        "expected \"Write the code, yourself or through helpers\" and the rest of the line kept, found: %s"
                        % code[:120])

    def test_bug_fix_may_hand_a_big_search_to_a_lookup_helper(self):
        line = self.line(BUG_FIX, "**You own this task. Plan, review, verify.**")
        self.assertIn("Do the investigation and the fix yourself, or hand a big search to a lookup helper, as "
                      "`handle-task.md` allows", line, "expected bug-fix.md L8 as the Sub-plan's How gives it")
        self.assertNotIn("the only agents you start", line)
        self.assertTrue(line.endswith("You never read the Checks, so work from the item or the judge's verdict."),
                        "expected the rest of bug-fix.md L8 kept, found: %s" % line)
        fix = self.line(BUG_FIX, "3. Plan the fix.")
        self.assertRegex(fix, r"^3\. Plan the fix\. If it crosses a function boundary, `architect` first\. Make the fix,? "
                              r"(\(`principle-use-helpers-on-purpose`\) )?inside the Task's file scope",
                         "expected \"Make the fix yourself\" to become \"Make the fix\", the rest kept")

    def test_refactoring_mechanical_edits_yourself_or_through_helpers(self):
        line = self.line(REFACTOR, "5. Move in small behavior-preserving steps")
        self.assertIn("Make the mechanical edits, yourself or through helpers for separate files", line,
                      "expected refactoring.md L16 as the Sub-plan's How gives it")
        self.assertRegex(line, r"with a specific scope \(file paths, the names being moved, the behavior to hold\)\.$",
                         "expected the rest of the line kept")
        self.assertNotIn("Make the mechanical edits yourself", line)

    def test_each_playbook_points_to_the_helpers_principle(self):
        """Plan Final Verification: "each points to `principle-use-helpers-on-purpose`"."""
        missing = [rel for rel in (FEATURE, BUG_FIX, REFACTOR) if HELPERS_PRINCIPLE not in self.require(rel)]
        self.note("missing the principle: %r" % missing)
        self.assertEqual(missing, [], "expected %s in each Execution Playbook, missing in %r" % (HELPERS_PRINCIPLE, missing))

    def test_no_playbook_says_the_builder_starts_no_other_agents(self):
        found = []
        for rel in (FEATURE, BUG_FIX, REFACTOR):
            for words in ("the only agents you start", "You build it yourself", "Make the fix yourself",
                          "Write the code yourself", "Make the mechanical edits yourself"):
                if words in self.require(rel):
                    found.append("%s: %s" % (rel, words))
        self.note(found)
        self.assertEqual(found, [], "expected these words gone: %r" % found)


class Guides(Plan40Check):
    """README, docs/architecture.md and the agents drawing say what `cross-runner-chef` now is (Sub-plan Final State, How)."""
    GROUP = "task-1"

    def test_readme_who_does_what_row(self):
        rows = [l for l in self.require(README).splitlines() if re.match(r"^\|[^|]*\|[^|]*`cross-runner-chef`", l)]
        self.note(rows)
        self.assertEqual(len(rows), 1, "expected one row of the README table naming `cross-runner-chef`, found %d" % len(rows))
        cells = [c.strip() for c in rows[0].strip().strip("|").split("|")]
        self.assertEqual(len(cells), 5, "expected 5 cells, found %r" % cells)
        self.assertEqual(cells[0], "A helper a Sub-agent starts: part of its Task, a lookup, or an `arena` or "
                                   "`interrogate` agent")
        self.assertIn("`cross-runner-chef`", cells[1])
        self.assertEqual(cells[2:], ["only in its own worktree or scratch folder, on the Task's files",
                                     "never, and never reads them", "never"])

    def test_readme_folder_and_status_lines_name_helpers(self):
        text = self.require(README)
        folder = [l for l in text.splitlines() if re.search(r"cross-runner-chef/\s", l)]
        status = [l for l in text.splitlines() if l.startswith("- Claude Code does not apply a sub-agent's hook")]
        self.note("folder line: %r\nStatus line: %r" % (folder, status))
        self.assertEqual(len(folder), 1, "expected one folder line for cross-runner-chef/ in the README")
        self.assertRegex(folder[0], r"(?i)helper", "expected the folder line to say it is for helpers")
        self.assertEqual(len(status), 1, "expected the README's Status line about a sub-agent's hook")
        self.assertRegex(status[0], r"(?i)helpers?[^.]*`cross-runner-chef`",
                         "expected the Status line to say helpers are started as `cross-runner-chef`")

    def test_architecture_runner_row_becomes_helper(self):
        lines = self.require(ARCHITECTURE).splitlines()
        helper = [l for l in lines if l.startswith("| **Helper** |")]
        runner = [l for l in lines if l.startswith("| **Runner** |")]
        self.note("Helper rows %r\nRunner rows %r" % (helper, runner))
        self.assertEqual(runner, [], "expected the Runner row to become Helper, found it still there")
        self.assertEqual(len(helper), 1, "expected one `| **Helper** |` row in %s" % ARCHITECTURE)
        self.assertRegex(helper[0], r"(?i)part of (a|its) Task")
        self.assertRegex(helper[0], r"(?i)lookup")


class AgentsDrawing(Plan40Check):
    """Visual Check: docs/images/agents.svg in Chrome as a reader sees it: helpers drawn under the Execution Sub-agent
    of Task 7.1, with an arrow from it, and no node or label overlapping another (Sub-plan How, Guides)."""
    GROUP = "task-1"

    def test_agents_drawing_shows_helpers_under_a_sub_agent_with_no_overlap(self):
        from test.helpers.cdp import Browser
        from test.helpers.svg import FILLS, parse
        from test.plan_1.test_task_4_diagrams import DiagramsVisual
        svg = self.require(AGENTS_SVG)
        nodes, edges = parse(svg)
        sub = [n for n in nodes if norm(n.text).startswith("Execution Sub-agent builds Task 7.1")]
        helpers = [n for n in nodes if re.match(r"(?i)helpers?\b", norm(n.text))]
        self.note("nodes: %r\nhelpers: %r" % ([norm(n.text) for n in nodes], helpers))
        self.assertEqual(len(sub), 1, "expected the node 'Execution Sub-agent builds Task 7.1', found %r" % sub)
        self.assertTrue(helpers, "expected a node whose text opens with 'Helper', found none in %s" % AGENTS_SVG)
        arrows = [e for e in edges if e.source is sub[0] and e.target in helpers]
        self.note("arrows from the Sub-agent to a helper: %r" % arrows)
        self.assertTrue(arrows, "expected an arrow from 'Execution Sub-agent builds Task 7.1' to a helper node")
        for h in helpers:
            self.assertGreater(h.box[1], sub[0].box[3] - 1, "expected helper %r drawn under the Sub-agent" % h.text)
        probe_check = DiagramsVisual.__new__(DiagramsVisual)
        with Browser() as browser:
            browser.goto("file://" + path(AGENTS_SVG), settle=0.8)
            shot = self.save("agents.png", b"")
            browser.screenshot(shot, full_page=True)
            probe = browser.eval(DiagramsVisual.PROBE % json.dumps(sorted(FILLS)))
        self.save("agents-probe.json", json.dumps(probe, indent=1))
        overlap, inside = probe_check.overlap, probe_check.inside
        problems = []
        shown = [norm(" ".join(n["text"])) for n in probe["nodes"]]
        for i in range(len(probe["nodes"])):
            for j in range(i + 1, len(probe["nodes"])):
                if overlap(probe["nodes"][i]["box"], probe["nodes"][j]["box"]):
                    problems.append("nodes overlap: %r / %r" % (shown[i], shown[j]))
        for t in probe["nodeText"]:
            if not inside(t["box"], probe["nodes"][t["node"]]["box"]):
                problems.append("label leaves its node: %r" % t["text"])
        texts = probe["nodeText"] + probe["edgeText"]
        for t in probe["edgeText"]:
            for k, n in enumerate(probe["nodes"]):
                if overlap(t["box"], n["box"]):
                    problems.append("arrow label %r overlaps node %r" % (t["text"], shown[k]))
        for i in range(len(texts)):
            for j in range(i + 1, len(texts)):
                if overlap(texts[i]["box"], texts[j]["box"]):
                    problems.append("labels overlap: %r / %r" % (texts[i]["text"], texts[j]["text"]))
        self.note("problems: %r" % problems)
        self.assertEqual(problems, [], "expected no overlap in %s, found: %r" % (AGENTS_SVG, problems))
