"""Task 38.1: only you bring a plan into main (plan/plan-38/task-1.md, task-1-demos/01-only-you-merge-into-main.spec.md,
rules 1 to 7 of demos/01-a-run-with-merges.spec.md, and the paths of demos 02 and 03 that test/plan-38-coverage.md
gives this Task).

The hook is run for real: `agents/hooks/guard-main.py <agent name>` gets Claude Code's PreToolUse JSON on stdin for
every command of the spec's hook table, as each of the three agents, in a throwaway repository with a bare `origin`.
The skill, playbooks, agents, README and guides are Markdown an agent or a person reads, so those Checks read that
text, finding each step by its heading or first words and each rule by what it says. The three drawings are compared
with what `docs/images/build.py` makes, run in a throwaway copy. The practice-run items need a live signed-in session
and cross-pr-sandbox; test/plan-38-coverage.md lists them uncovered, needs-human.

chose running the hook in a throwaway repository over reading its source and over a fake `git`, because only a real
run shows what the agent sees (exit code and reason), and the hook's "main" depends on `origin/HEAD` in the command's
folder, which only a real repository has."""
import ast
import json
import os
import re
import shutil
import subprocess
import sys
import sysconfig
import tempfile

from test.helpers.base import ROOT
from test.plan_38 import Plan38Check, flat
from test.plan_38.test_plan_level import asserted, units

HOOK = "agents/hooks/guard-main.py"
AGENTS = ("cross-execute-chef", "cross-execute-sub-chef", "cross-runner-chef")
EXEC_CHEF = "agents/cross-execute-chef/AGENT.md"
SKILL = "skills/cross-execute/SKILL.md"
SHIPPING = "skills/cross-execute/playbooks/shipping.md"
NEW_BRANCH = "skills/cross-execute/playbooks/new-branch.md"
TASK = "skills/cross-execute/playbooks/handle-task.md"
REFUSAL = ("Only the user merges into main (ADR 0039). Task PRs are merged by moving the Plan Branch, never with "
           "gh pr merge.")
MODE_ROW = ("| Mode | `Hands-on` | Who merges each Task PR. `Hands-on`: the user merges each Task PR; the run keeps "
            "building meanwhile. Other value: `Hands-off` (each Task PR, fix PR and small PR into the Plan Branch is "
            "merged for the user once the PR Review says `ok`). In both modes only the user merges the Plan PR, and no "
            "setting changes that (ADR 0039). |")
CLOSING = "Merge the Plan PR when you are happy with it. Merging it is your yes, and marks plan `<id>` done."
NOTICE = ("Your folder has uncommitted changes in <files>. They stay there and are not part of this build, which starts "
          "from main on GitHub.")
DONE_COMMIT = "chore(<plan id>): mark plan <plan id> done"

# The spec's hook table, row by row: (command, "refused" or "allowed", folder it runs in relative to the clone).
TABLE = [
    ("gh pr merge 44 --merge", "refused", "."),
    ("gh api -X PUT repos/o/r/pulls/44/merge", "refused", "."),
    ("git push origin main", "refused", "."),
    ("git push origin HEAD:main", "refused", "."),
    ("git push origin cross/plan-7:refs/heads/main", "refused", "."),
    ("git push --delete origin main", "refused", "."),
    ("git push", "refused", "."),                                 # no destination, the clone is on main
    ("git push -u origin cross/plan-7-task-2", "allowed", "."),
    ("git -C .cross-worktrees/cross-plan-7 push origin cross/plan-7", "allowed", "."),
    ("git push origin --delete cross/plan-7-task-2", "allowed", "."),
    ("gh pr create --base main --head cross/plan-7 --title t --body b", "allowed", "."),
    ("gh pr ready 43 --undo", "allowed", "."),
    ("gh pr edit 43 --base cross/plan-7", "allowed", "."),
]

# What the Sub-plan's How and the spec's Rules add to the table: "main" is also `master` and the branch origin/HEAD
# names in the command's folder; the hook follows `cd`, `git -C` and wrappers; a push with no refspec is judged by
# the branch checked out; every other command, and one that cannot be tokenised, is allowed.
MORE = [
    ("git push origin master", "refused", "."),
    ("git push --delete origin master", "refused", "."),
    ("git push origin", "refused", "."),                          # a remote and no refspec, on main
    ("git push -f origin HEAD:main", "refused", "."),
    ("git push origin +HEAD:main", "refused", "."),
    ("git push origin :main", "refused", "."),
    ("git push origin +main", "refused", "."),
    ("git push origin HEAD:refs/heads/trunk", "refused", "trunk"),   # origin/HEAD names trunk there
    ("git push origin trunk", "refused", "trunk"),
    ("gh pr merge 44 --squash", "refused", "."),
    ("gh pr merge --rebase --delete-branch 44", "refused", "."),
    ("gh api --method PUT /repos/o/r/pulls/44/merge", "refused", "."),
    ("cd sub && git push origin main", "refused", "."),
    ("cd .cross-worktrees/cross-plan-7 && cd ../.. && git push", "refused", "."),
    ("git -C {clone} push origin main", "refused", "/"),
    ("echo ok && gh pr merge 44 --merge", "refused", "."),
    ("env GH_TOKEN=x gh pr merge 44 --merge", "refused", "."),
    ("command git push origin main", "refused", "."),
    ("nohup git push origin main", "refused", "."),
    ("git -C .cross-worktrees/cross-plan-7 push", "allowed", "."),   # no refspec, on cross/plan-7
    ("cd .cross-worktrees/cross-plan-7 && git push", "allowed", "."),
    ("git push origin cross/plan-7:cross/plan-7", "allowed", "."),
    ("git push origin feature/main", "allowed", "."),
    ("git push origin maintenance", "allowed", "."),
    ("git push origin main-notes:refs/heads/main-notes", "allowed", "."),
    ("git -C .cross-worktrees/cross-plan-7 merge --ff-only cross/plan-7-task-2", "allowed", "."),
    ("gh pr view 44 --json state,headRefOid", "allowed", "."),
    ("gh api repos/o/r/pulls/44", "allowed", "."),
    ("git fetch origin", "allowed", "."),
    ("echo \"unterminated", "allowed", "."),                       # cannot be tokenised
]

IDENTITY = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
            "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}


def clean_env():
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k != "CLAUDE_PROJECT_DIR"}
    env.update(IDENTITY)
    return env


def git(*args):
    subprocess.run(["git", *args], check=True, capture_output=True, env=clean_env())


def make_repos(top):
    """Two clones of bare origins: `clone` (origin/HEAD -> main; on main; branches cross/plan-7 in a worktree and
    cross/plan-7-task-2; a folder `sub`) and `trunk` (origin/HEAD -> trunk; on main)."""
    out = {}
    for name, head in (("clone", "main"), ("trunk", "trunk")):
        bare, work = os.path.join(top, name + ".git"), os.path.join(top, name)
        git("init", "-q", "--bare", "-b", head, bare)
        git("init", "-q", "-b", head, work)
        with open(os.path.join(work, "README.md"), "w") as handle:
            handle.write("x\n")
        os.makedirs(os.path.join(work, "sub"))
        with open(os.path.join(work, "sub", "a.txt"), "w") as handle:
            handle.write("a\n")
        git("-C", work, "add", ".")
        git("-C", work, "commit", "-q", "-m", "init")
        git("-C", work, "remote", "add", "origin", bare)
        git("-C", work, "push", "-q", "origin", head)
        git("-C", work, "remote", "set-head", "origin", head)
        if head != "main":
            git("-C", work, "checkout", "-q", "-b", "main")
            git("-C", work, "push", "-q", "origin", "main")
        git("-C", work, "branch", "cross/plan-7-task-2")
        git("-C", work, "branch", "main-notes")
        git("-C", work, "worktree", "add", "-q", "-b", "cross/plan-7",
            os.path.join(work, ".cross-worktrees", "cross-plan-7"))
        out[name] = work
    return out


class Task1Check(Plan38Check):
    GROUP = "task-1"

    def text_of(self, rel):
        text = self.require(rel)
        self.save(rel.replace("/", "__"), text)
        return text

    def section(self, rel, heading_regex):
        """The text under the first heading matching heading_regex, up to the next heading of the same or a higher
        level. Fails when it is missing."""
        lines, out, level = self.text_of(rel).splitlines(), None, None
        for line in lines:
            m = re.match(r"^(#{1,6}) (.*)$", line)
            if out is not None and m and len(m.group(1)) <= level:
                break
            if out is not None:
                out.append(line)
            elif m and re.search(heading_regex, m.group(2), re.I):
                out, level = [], len(m.group(1))
        if out is None:
            self.fail("expected a heading matching %r in %s, found none" % (heading_regex, rel))
        found = "\n".join(out)
        self.note("--- %s in %s ---\n%s" % (heading_regex, rel, found))
        return found

    def expect(self, text, needles, where, flags=re.I):
        """Every regex of needles is found in text."""
        absent = []
        for needle in needles:
            hit = re.search(needle, text or "", flags)
            self.note("%s | %-70s %s" % (where, needle, ("found: %r" % hit.group(0)[:160]) if hit else "NOT FOUND"))
            if not hit:
                absent.append(needle)
        return ["%s: expected %r, found none" % (where, n) for n in absent]

    def expect_not(self, text, needles, where, flags=re.I):
        """No regex of needles is found in text."""
        bad = []
        for needle in needles:
            hit = re.search(needle, text or "", flags)
            self.note("%s | must not hold %-60s %s" % (where, needle, ("FOUND: %r" % hit.group(0)[:160]) if hit else "absent"))
            if hit:
                bad.append("%s: expected no %r, found %r" % (where, needle, hit.group(0)[:160]))
        return bad

    def some_unit(self, text, where, *needles):
        """Some sentence or table cell of text holds every regex of needles, with no negation before the last."""
        hits = [u for u in units(text) if all(re.search(n, u, re.I) for n in needles[:-1]) and asserted(needles[-1], u)]
        self.note("%s: %s" % (where, ("found: %r" % hits[0][:200]) if hits else "NOT FOUND"))
        return [] if hits else ["%s: expected a sentence holding %r, found none" % (where, needles)]

    def done(self, problems, what):
        if problems:
            self.fail("expected %s; found instead:\n  %s" % (what, "\n  ".join(problems)))


class Hook(Task1Check):
    """Must-have 1's test, rule 3 and the spec's hook table and Rules."""

    def setUp(self):
        super().setUp()
        self.top = os.path.realpath(tempfile.mkdtemp(prefix="plan38-hook-"))
        self.addCleanup(shutil.rmtree, self.top, True)
        self.repos = make_repos(self.top)

    def run_hook(self, agent, command, folder):
        clone = self.repos["clone"]
        cwd = {".": clone, "trunk": self.repos["trunk"], "/": self.top}[folder]
        command = command.replace("{clone}", clone)
        payload = {"session_id": "s", "transcript_path": "/dev/null", "cwd": cwd, "hook_event_name": "PreToolUse",
                   "tool_name": "Bash", "tool_input": {"command": command, "description": "d"}}
        result = subprocess.run([sys.executable, os.path.join(ROOT, HOOK), agent], input=json.dumps(payload),
                                capture_output=True, text=True, cwd=cwd, env=clean_env())
        return command, result

    def run_rows(self, rows, where, exact_first=False):
        if not os.path.isfile(os.path.join(ROOT, HOOK)):
            self.note("MISSING: %s" % HOOK)
            self.fail("expected %s to exist, found no such file" % HOOK)
        problems, log = [], ["agent | folder | command | expected | exit | stderr"]
        for agent in AGENTS:
            for i, (command, want, folder) in enumerate(rows):
                command, result = self.run_hook(agent, command, folder)
                err = result.stderr.strip()
                log.append("%s | %s | %s | %s | %d | %s" % (agent, folder, command, want, result.returncode, err))
                if want == "allowed":
                    if result.returncode != 0:
                        problems.append("%s, `%s` (in %s): expected allowed (exit 0), found exit %d: %s"
                                        % (agent, command, folder, result.returncode, err))
                    continue
                if result.returncode != 2:
                    problems.append("%s, `%s` (in %s): expected refused (exit 2 with a reason), found exit %d: %s"
                                    % (agent, command, folder, result.returncode, err))
                elif not err:
                    problems.append("%s, `%s`: expected a reason on stderr, found none" % (agent, command))
                elif "Only the user merges into main (ADR 0039)" not in err:
                    problems.append("%s, `%s`: expected the reason to start with the spec's refusal, found %r"
                                    % (agent, command, err))
                elif exact_first and i == 0 and err != REFUSAL:
                    problems.append("%s, `%s`: expected exactly %r, found %r" % (agent, command, REFUSAL, err))
        self.save("calls.txt", "\n".join(log) + "\n")
        self.note("%d calls, %d not as %s says" % (len(AGENTS) * len(rows), len(problems), where))
        return problems

    def test_hook_table_as_each_of_the_three_agents(self):
        """Must-have 1: every command of the spec's hook table, as cross-execute-chef, cross-execute-sub-chef and
        cross-runner-chef, gives what the table says: refused with exit 2 and the spec's reason, or allowed with
        exit 0. Evidence: calls.txt lists every call with its exit code and reason."""
        self.done(self.run_rows(TABLE, "the hook table", exact_first=True),
                  "guard-main.py to give every row of the spec's hook table as each of the three agents")

    def test_hook_follows_folders_and_wrappers_and_knows_every_main(self):
        """The Sub-plan's How and the spec's Rules: "main" is `main`, `master` and the branch origin/HEAD names in the
        command's folder; `cd`, `git -C` and wrappers are followed; a push with no refspec is judged by the branch
        checked out; a push to a run branch, a local merge and a command that cannot be tokenised are allowed."""
        self.done(self.run_rows(MORE, "the How"),
                  "guard-main.py to refuse every way of pushing to main or merging a PR and allow everything else")

    def test_hook_is_python_standard_library_only(self):
        """Spec Rules: "Python 3 standard library only, like guard-verification-layer.py"."""
        source = self.text_of(HOOK)
        names = set()
        for node in ast.walk(ast.parse(source)):
            if isinstance(node, ast.Import):
                names |= {a.name.split(".")[0] for a in node.names}
            elif isinstance(node, ast.ImportFrom) and node.level == 0:
                names.add(node.module.split(".")[0])
        stdlib = os.path.realpath(sysconfig.get_paths()["stdlib"])
        outside = []
        for name in sorted(names):
            if name in sys.builtin_module_names:
                continue
            found = subprocess.run([sys.executable, "-I", "-c", "import importlib.util as u, sys; s = u.find_spec("
                                    "sys.argv[1]); print(s.origin if s else '')", name],
                                   capture_output=True, text=True, cwd=tempfile.gettempdir()).stdout.strip()
            ok = found and (found in ("built-in", "frozen") or os.path.realpath(found).startswith(stdlib)) \
                and "site-packages" not in found
            self.note("import %s -> %s %s" % (name, found or "(not found)", "stdlib" if ok else "NOT STDLIB"))
            if not ok:
                outside.append(name)
        self.assertEqual(outside, [], "expected %s to import only the Python 3 standard library, found %r"
                         % (HOOK, outside))

    def test_the_three_agents_name_the_hook_and_the_readme_links_it(self):
        """Spec Rules and How: each agent's frontmatter `hooks` gains, for Bash, after its existing hook,
        `python3 "$HOME/.claude/hooks/cross-guard-main.py" <agent name>`; the README links it with the third `ln -sf`
        line and says in one sentence that a second hook stops the run's agents from merging into main."""
        problems = []
        for agent in AGENTS:
            rel = "agents/%s/AGENT.md" % agent
            text = self.text_of(rel)
            front = text.split("\n---", 1)[0] if text.startswith("---") else ""
            lines = front.splitlines()
            want = 'command: python3 "$HOME/.claude/hooks/cross-guard-main.py" %s' % agent
            mine = [i for i, l in enumerate(lines) if l.strip() == want]
            old = [i for i, l in enumerate(lines) if "cross-guard-verification-layer.py" in l]
            self.note("%s: guard-main command at %r, existing hook at %r" % (rel, mine, old))
            if not mine:
                problems.append("%s: expected the frontmatter line %r, found none" % (rel, want))
                continue
            if not old:
                problems.append("%s: expected the existing verification-layer hook to stay, found none" % rel)
            elif mine[0] < old[0]:
                problems.append("%s: expected the guard-main hook after the existing one, found it before" % rel)
            matcher = next((l for l in reversed(lines[:mine[0]]) if "matcher:" in l), "")
            if not re.search(r"\bBash\b", matcher):
                problems.append("%s: expected the guard-main hook under a matcher that includes Bash, found %r"
                                % (rel, matcher.strip()))
        readme = self.text_of("README.md")
        problems += self.expect(readme, [re.escape('ln -sf "$PWD/agents/hooks/guard-main.py" '
                                                   '~/.claude/hooks/cross-guard-main.py')], "README.md", flags=0)
        problems += self.some_unit(readme, "README.md, a sentence on the second hook", r"hook",
                                   r"\bmain\b", r"merg")
        self.done(problems, "the three agents to carry the guard-main hook and the README to install it")


class Mode(Task1Check):
    """Rule 1, Done when 1 and the spec's first behavior and its Rules."""

    def test_one_mode_row_replaces_the_two_merge_settings(self):
        """Done when 1 and the spec's Rules: AGENT.md has the spec's `Mode` row word for word, default `Hands-on`,
        and no `Task merge approval` or `Plan merge approval` row; `Undecided choices` stays; `Branching strategy`
        reads "`cross/plan-<id>` from the latest main on GitHub"."""
        text = self.text_of(EXEC_CHEF)
        rows = [flat(l).strip() for l in text.splitlines() if l.startswith("|")]
        problems = []
        mode = [r for r in rows if re.match(r"\|\s*Mode\s*\|", r)]
        self.note("Mode rows: %r" % mode)
        if mode != [MODE_ROW]:
            problems.append("%s: expected exactly one Mode row %r, found %r" % (EXEC_CHEF, MODE_ROW, mode))
        problems += self.expect_not(text, [r"^\|\s*(Task|Plan) merge approval\s*\|"], EXEC_CHEF, flags=re.M)
        problems += self.expect(text, [r"^\| Undecided choices \| `hands-off` \|"], EXEC_CHEF, flags=re.M)
        branching = next((r for r in rows if r.startswith("| Branching strategy |")), "")
        problems += self.expect(branching, [r"`cross/plan-<id>` from the latest main on GitHub"],
                                "the Branching strategy row of %s" % EXEC_CHEF, flags=0)
        self.done(problems, "one `Mode` setting in place of the two merge settings")

    def test_no_skill_agent_playbook_or_guide_names_the_old_settings(self):
        """Final Verification: `grep -rn "merge approval"` over skills/, agents/, docs/ (outside docs/adr/) and
        README.md finds nothing (Done when 1)."""
        found = subprocess.run(["grep", "-rn", "merge approval", "skills/", "agents/", "docs/", "README.md"],
                               cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
        found = [l for l in found if not l.startswith("docs/adr/")]
        self.save("grep.txt", "\n".join(found) + "\n")
        self.note("lines naming an old setting: %d%s" % (len(found), "".join("\n    " + l[:200] for l in found)))
        if found:
            self.fail("expected grep -rn \"merge approval\" over skills/, agents/, docs/ (outside docs/adr/) and "
                      "README.md to find nothing, found %d lines:\n  %s" % (len(found), "\n  ".join(found)))

    def test_the_playbooks_and_the_ship_brief_use_mode(self):
        """How, The mode: handle-task.md step 5.3 acts "as `Mode` in your brief says", with `Hands-off` moving the Plan
        Branch to the verified commit and `Hands-on` leaving the PR open (demo 02, "Hands-off · no comment"); its brief
        list names `Mode`; the ship entry's brief holds `Mode` in place of `Plan merge approval`."""
        task = flat(self.text_of(TASK))
        problems = self.expect(task, [r"as `Mode` in your brief says",
                                      r"`Hands-off`: move the Plan Branch to your verified commit",
                                      r"`Hands-on`: the PR is open\. Do not merge it",
                                      r"the Run Settings it needs:[^.]*`Mode`"], TASK, flags=0)
        ship = next((l for l in self.text_of(SKILL).splitlines() if "**Shipping the run:**" in l), "")
        problems += self.expect(ship, [r"`Mode`"], "the Shipping the run brief of %s" % SKILL, flags=0)
        self.done(problems, "the playbooks and the ship entry's brief to name `Mode` with `Hands-on` and `Hands-off`")

    def test_an_old_setting_asked_for_at_step_0_is_answered_with_mode(self):
        """Spec example: "`Plan merge approval: hands-off` asked for at step 0" → "That setting is gone: only you
        merge into main. Want `Mode: Hands-off`, so each Task PR is merged for you?". Read in SKILL.md step 0."""
        step0 = flat(self.section(SKILL, r"^0\. "))
        self.done(self.expect(step0, [r"only you merge into main", r"`Mode: Hands-off`",
                                      r"each Task PR is merged for you"], "%s step 0" % SKILL),
                  "step 0 to answer a request for the old setting as the spec's example does")

    def test_switching_mode_in_the_middle_of_a_run(self):
        """Rule 2 and the spec's last behavior: the user says "go hands-off" in the chat, the chat passes it to the
        Execution Agent, which holds it from then on, and switching to `Hands-off` merges every waiting Task PR with no
        open change request. Read in SKILL.md and the Execution Agent's definition."""
        text = flat(self.text_of(SKILL)) + "\n" + flat(self.text_of(EXEC_CHEF))
        problems = self.some_unit(text, "the chat passes a switch on", r"hands-off|hands-on|\bMode\b",
                                  r"Execution Agent|main agent|resum|\bpass", r"switch|go hands-")
        problems += self.some_unit(text, "switching to Hands-off merges waiting Task PRs", r"Hands-off",
                                   r"wait", r"change request", r"merg")
        self.done(problems, "SKILL.md or the Execution Agent to say how a switch of `Mode` in the middle of a run works")


class TheEnd(Task1Check):
    """Rules 4 to 6, Done when 2 and the spec's behaviors 2 to 5 and examples; demo 03's "merge it" paths."""

    def test_the_ship_entry_commits_done_opens_the_plan_pr_and_never_merges_it(self):
        """Rule 6, spec behavior 2 and Rules: shipping.md makes, before the Plan PR is opened, the commit
        `chore(<plan id>): mark plan <plan id> done` with the plan and every merged Task `done`, holding the plan and
        Sub-plan files, verdicts/ and prs/ and never the queue file or file-scopes/, with the project root restored;
        it never merges the Plan PR; without a PR it reports the Plan Branch ready locally for the user to merge."""
        text = self.text_of(SHIPPING)
        steps = flat(self.section(SHIPPING, r"^Steps$"))
        problems = self.expect(steps, [re.escape(DONE_COMMIT), r"verdicts/", r"prs/", r"restore"], SHIPPING, flags=0)
        at, opened = steps.find(DONE_COMMIT), steps.find("**Open it**")
        self.note("done commit at %d, `**Open it**` at %d" % (at, opened))
        if at >= 0 and (opened < 0 or at > opened):
            problems.append("%s: expected the done commit before the Plan PR is opened (`**Open it**`)" % SHIPPING)
        problems += self.some_unit(steps, "the queue file and file-scopes/ are never in it", r"file-scopes",
                                   r"queue", r"never|not|without")
        problems += self.some_unit(steps, "the plan and every merged Task are set to done", r"\bTasks?\b",
                                   r"merged", r"`?done`?")
        problems += self.expect_not(text, [r"gh pr merge", r"merge approval", r"`hands-off`: the final verification"],
                                    SHIPPING)
        problems += self.some_unit(steps, "it never merges the Plan PR", r"Plan PR|the PR",
                                   r"\b(never|do not|don't)\b[^.]{0,20}\bmerge")
        problems += self.some_unit(steps, "without a PR, ready locally for the user to merge", r"ready locally",
                                   r"user|you|themselves", r"merg")
        self.done(problems, "the ship entry to commit `done` first, open the Plan PR and never merge it")

    def test_the_report_ends_with_rule_6s_line_and_asks_no_approval_question(self):
        """Done when 2 and rule 6: step 4.4's report ends with the closing line, step 4.5 is "Show the report" with no
        question, and step 4.6 keeps only that the status is already in the Plan PR and points to pr-events.md."""
        step4 = flat(self.section(SKILL, r"^4\. Wrap Up"))
        problems = self.expect(step4, [re.escape(CLOSING), r"\*\*Show the report\.?\*\*", r"pr-events\.md"],
                               "%s step 4" % SKILL, flags=0)
        problems += self.expect_not(step4, [r"Ask for approval", r"whether (they|you) approve", r"approved it or not",
                                            r"\bApproved:", r"Not approved:", r"ask them to answer before they merge"],
                                    "%s step 4" % SKILL)
        # However it is worded, no sentence of step 4 may, with no negation before it, have the run ask the user to
        # approve ("ask them", "ask the user", "asks you", or an "Ask" that opens the sentence, up to the next `.`,
        # `?`, `;` or `:`), hold a quoted question about approving, or wait for the user's yes. "Ask no approval
        # question", "If the user asks how to approve, ..." and "Ask only about the demos; ... their approval" pass.
        approve = r"\b(approv\w*|accept\w*|happy\b|satisfied|sign[- ]?off|go[- ]ahead|good to go)"
        for what, pattern in (
                ("asks the user to approve", r"(\bask(s|ing)?\s+(them|the user|you)\b|^\W*((then|and|now|first),?\s+)?ask\b)"
                                             r"(?!\s+(no|not|never|nothing|none)\b)[^.?;:]{0,80}?" + approve),
                ("holds a quoted question about approving", r"\"[^\"]{0,160}" + approve + r"[^\"]{0,160}\?\""),
                ("waits for the user's yes", r"\bwait(s|ing)?\s+for\s+(their|the user's|your)\s+(approval|yes|"
                                             r"go[- ]ahead|sign[- ]?off|ok(ay)?)\b")):
            hits = [u for u in units(step4) if asserted(pattern, u)]
            self.note("%s step 4, %s: %r" % (SKILL, what, hits))
            problems += ["%s step 4: expected no sentence that %s, found %r" % (SKILL, what, h[:200]) for h in hits]
        self.done(problems, "the run's report to end with rule 6's line and the chat to ask no approval question")

    def test_merge_it_merges_the_plan_pr_only_while_open_and_unchanged(self):
        """Rules 4 and 5, spec behaviors 4 and 5, its Rules and the chat's examples; demo 03 paths ""merge it" · open
        and unchanged" and ""merge it" · not open, or changed since": the chat records the PR's `headRefOid` when the
        user says it, compares it with `gh pr view <n> --json state,headRefOid` just before merging, merges with
        `gh pr merge <n> --merge`; otherwise merges nothing, says why and asks again; a yes said before the Plan PR
        existed never counts."""
        text = flat(self.text_of(SKILL))
        problems = self.expect(text, [r"gh pr merge <[^>]+> --merge", r"headRefOid",
                                      r"gh pr view <[^>]+> --json state,headRefOid",
                                      r"merges? nothing", r"asks? (again|the user again)",
                                      r"The Plan PR is open: #\S+\. Merge it when you are happy with it\.",
                                      r"changed after you said \"?merge it\"?", r"Merge it now\?"], SKILL)
        problems += self.some_unit(text, "a yes said before the Plan PR existed never counts", r"merge it",
                                   r"before|not (yet )?open|existed",
                                   r"never counts|does not count|doesn't count|not count")
        problems += self.some_unit(text, "the PR's last commit is recorded when the user says it", r"headRefOid",
                                   r"merge it|says|said", r"\b(record|note|save|keep|remember)")
        problems += self.some_unit(text, "only the chat merges a Plan PR", r"Plan PR", r"\bmerg",
                                   r"\bonly\b|no other agent|the only one")
        self.done(problems, "the chat to merge the Plan PR only on a \"merge it\" for the open, unchanged PR")

    def test_guard_merge_it_for_a_task_pr_is_final(self):
        """Rule 4 and demo 02 path "Hands-on · "merge it"": a "merge it" for a waiting Task PR merges it without asking
        again, after checking the Task again only if the Plan Branch moved, by moving the Plan Branch (never
        `gh pr merge`). True before the build (handle-task.md step 7); it must stay true."""
        step7 = flat(self.section(TASK, r"^7\. When You Are Started For A Task's PR"))
        problems = self.expect(step7, [r"asked the run to merge it", r"Plan Branch moved since",
                                       r"not asked again"], "%s step 7" % TASK)
        problems += self.expect_not(step7, [r"gh pr merge"], "%s step 7" % TASK)
        asks = [u for u in units(step7) if asserted(r"\bask(s|ed)? (them|the user)\b[^.]{0,40}\b(again|whether|if)\b", u)]
        self.note("sentences that ask the user again: %r" % asks)
        problems += ["%s step 7: expected no question before the merge, found %r" % (TASK, a) for a in asks]
        self.done(problems, "a \"merge it\" for a Task PR to be final and merged by moving the Plan Branch")


class FromMain(Task1Check):
    """Rule 7 and the spec's behavior 7."""

    def test_every_plan_branch_starts_from_main_on_github_and_your_folder_is_left_alone(self):
        """Rule 7: new-branch.md makes the Plan Branch from `origin/<default branch>` after `git fetch origin`, found
        with `git symbolic-ref refs/remotes/origin/HEAD`, or from the local default branch without a remote, never from
        the branch the user is on, and never switches, pulls or resets the folder; uncommitted changes stop nothing.
        SKILL.md step 1.2 gives the notice in place of the commit, stash or cancel question."""
        steps = flat(self.section(NEW_BRANCH, r"For The Plan Branch"))
        where = "\"Steps, For The Plan Branch\" of %s" % NEW_BRANCH
        problems = self.expect(steps, [r"git fetch origin", r"worktree add -b cross/plan-<id> \S+ origin/<default branch>",
                                       r"git symbolic-ref refs/remotes/origin/HEAD"], where, flags=0)
        problems += self.some_unit(steps, "without a remote, the local default branch", r"(no|without a) remote",
                                   r"local default branch")
        problems += self.some_unit(steps, "the folder is never switched, pulled or reset", r"switch", r"pull",
                                   r"reset", r"never|not")
        # No sentence may, with no negation before it in its clause, order a pull of the folder: "Run `git ... pull`",
        # "keep it current with `git pull`", "`git pull` first", "pull it first" or "pull ... so it is up to date".
        # Naming `git pull` to forbid it passes: "Unlike `git pull`, `git fetch origin` leaves the user's folder
        # alone.", "`git pull` is never run in the user's folder."
        for pattern in (r"\b(run|use|do|call|start with)\b[^.;,]{0,30}`git\b[^`]*\bpull\b",
                        r"\b(with|using|via|by running)\s+`git\b[^`]*\bpull\b",
                        r"\bpull(s|ing)?\b(?!\s+requests?\b)[^.;,]{0,40}\b(first|before|up to date)\b"):
            pulls = [u for u in units(steps) if asserted(pattern, u)]
            self.note("%s: sentences ordering a pull (%s): %r" % (where, pattern, pulls))
            problems += ["%s: expected no sentence ordering a pull of the folder, found %r" % (where, u[:200])
                         for u in pulls]
        problems += self.expect_not(steps, [r"from the branch the user is on", r"<the branch the user is on>",
                                            r"uncommitted[^.]{0,120}stop and report"], where)
        step1 = flat(self.section(SKILL, r"^1\. Identify The Plan"))
        problems += self.expect(step1, [re.escape(NOTICE)], "%s step 1" % SKILL, flags=0)
        problems += self.expect_not(step1, [r"commit them, stash them or cancel", r"\bstash\b"], "%s step 1" % SKILL)
        self.done(problems, "every Plan Branch to start from main on GitHub and the user's folder to be left alone")


class Drawings(Task1Check):
    """How, Guides: build.py's three drawings lose "approve" before "merge", and are made again."""

    def svg_labels(self, text):
        """One label per node or arrow: build.py writes each line of a label as its own <text> element, so lines that
        follow each other at the same x, one line height apart, are joined with spaces."""
        out, last = [], None
        for attrs, body in re.findall(r"<text\b([^>]*)>(.*?)</text>", text, re.S):
            x = re.search(r'\bx="([^"]+)"', attrs)
            y = re.search(r'\by="([^"]+)"', attrs)
            x, y = (float(x.group(1)) if x else None), (float(y.group(1)) if y else None)
            words = re.sub(r"<[^>]+>", "", body).strip()
            if last and x is not None and y is not None and last[0] == x and 0 < y - last[1] <= 16:
                out[-1] += " " + words
            else:
                out.append(words)
            last = (x, y)
        return out

    def test_journey_plan_status_and_asks_when_lose_approve_before_merge_and_are_made_again(self):
        """journey.svg and asks-when.svg have no label that asks to approve and then merge; in plan-status.svg the only
        "approve" arrow left is the plan's own approval (draft → approved), not the one into `done`; each of the three
        is what docs/images/build.py makes now, run in a throwaway copy of docs/images/."""
        problems = []
        copy = os.path.join(tempfile.mkdtemp(prefix="plan38-images-"), "images")
        self.addCleanup(shutil.rmtree, os.path.dirname(copy), True)
        shutil.copytree(os.path.join(ROOT, "docs", "images"), copy)
        made = subprocess.run([sys.executable, os.path.join(copy, "build.py")], capture_output=True, text=True,
                              cwd=os.path.dirname(copy))
        self.note("build.py in a copy: exit %d %s" % (made.returncode, made.stderr[-500:]))
        if made.returncode != 0:
            problems.append("docs/images/build.py: expected it to run, found exit %d: %s"
                            % (made.returncode, made.stderr[-300:]))
        for name in ("journey", "plan-status", "asks-when"):
            rel = "docs/images/%s.svg" % name
            text = self.text_of(rel)
            fresh, fresh_path = None, os.path.join(copy, name + ".svg")
            if os.path.isfile(fresh_path):
                with open(fresh_path, encoding="utf-8") as handle:
                    fresh = handle.read()
            if fresh != text:
                problems.append("%s: expected it to be what build.py makes now, found it differs" % rel)
            labels = self.svg_labels(text)
            self.note("%s labels: %r" % (rel, labels))
            if name == "plan-status":
                approve = [l for l in labels if re.search(r"\bapprov(e|al)\b", l, re.I)]
                if len(approve) > 1:
                    problems.append("%s: expected only the plan's own approve arrow, found %d: %r"
                                    % (rel, len(approve), approve))
            else:
                both = [l for l in labels if re.search(r"\bapprov", l, re.I) and re.search(r"\bmerg", l, re.I)]
                if both:
                    problems.append("%s: expected no label that asks to approve and then merge, found %r" % (rel, both))
        self.done(problems, "the three drawings to lose \"approve\" before \"merge\" and be made again by build.py")
