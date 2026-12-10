"""Task 37.1: run a skill in a sealed test home (plan/plan-37/task-1.md, task-1-demos/01-a-sealed-run.spec.md).

Every Behavior, Rule and Example of the spec, and Non-negotiables 1 to 4 and 8 of the plan with the stub `claude`
(test/cross_verification/plan_37_stub_claude.py), which records every call: its arguments, its folder, which environment variables
reached it (never the token's value), the test home's skills, agents and settings, and where a searched text was found.
The live smoke runs are in LiveSmokeRuns: they need a login token and fail without one.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest

from test.helpers.base import ROOT
from test.helpers.plan_37 import (ALLOWED_ENV, FIX, NOT_LOGGED_IN, OPENED_RESEARCH, RESEARCH, SAMPLE, SKILL_FOLDERS, TOKENS,
                          TOOL, Plan37Check, ToolCheck, case_section, clip, git, live_env, main_checkout,
                          quality_lines, stub_claude)

REQUEST = "/echo-back The blue kettle is on the left shelf."
QUESTION = "I can repeat it. Which shelf do you mean, the left one by the door?"


def first_turns(calls):
    return [c for c in calls if c["kind"] == "turn" and not c.get("resumed")]


class Task1(ToolCheck):
    GROUP = "task-1"


# ---------------------------------------------------------------- Behavior 1 and the Saved Result

class ASealedRun(Task1):
    """Behavior 1: the first run copies the stack, installs it in a new test home, copies the sample project, runs the
    request with `claude -p` and writes the Saved Result to <evidence folder>/skill-runs/<skill>/<kind>/."""

    def test_first_run_prints_ran_and_writes_the_four_files_of_the_saved_result(self):
        code, out, err = self.run_kind("normal")
        self.save_calls()
        self.expect_exit(code, 0, out, err, "the first `skill-runs run --kind normal`")
        short, line = self.ran_line_hash(out)
        self.expect_line(out, r"^ran normal in .+ · 1 turn", "one skill turn counted in the `ran` line")
        folder = self.saved("normal")
        for name in ("conversation.md", "changed-files.diff", "run.json", "transcript.jsonl"):
            self.assertTrue(os.path.isfile(os.path.join(folder, name)),
                            "expected %s in the Saved Result %s, found only %r" % (name, folder,
                                                                                 sorted(os.listdir(folder)) if os.path.isdir(folder) else "no folder"))
        run = self.run_json()
        self.assertEqual(run.get("fingerprint", "")[:12], short,
                         "expected the printed fingerprint %s to be the first 12 characters of run.json's, found %r"
                         % (short, run.get("fingerprint")))
        conversation = self.file_text(os.path.join(folder, "conversation.md"))
        self.assertIn(REQUEST, conversation, "expected conversation.md to hold the request word for word, found %r" % clip(conversation))
        self.assertIn("The blue kettle is on the left shelf.", conversation.replace(REQUEST, ""),
                      "expected conversation.md to hold the skill's reply, found %r" % clip(conversation))

    def test_run_json_holds_what_the_rules_name(self):
        self.script(turns=[{"text": "Which note?\n\nPlease say which one?"}, {"text": "The blue kettle is on the left shelf.",
                                                                                "usage": {"input_tokens": 70, "output_tokens": 30}}],
                    standin=["The kettle one.", "[done]"])
        code, out, err = self.run_kind("normal")
        self.expect_exit(code, 0, out, err, "a run with one Stand-in turn")
        run = self.run_json()
        self.save("run.json", json.dumps(run, indent=1))
        missing = [k for k in ("skill", "kind", "fingerprint", "files", "model", "claude_version", "started", "duration_s",
                               "usage", "turns", "standin_turns", "read_files", "status", "stage", "skill_runs_version")
                   if k not in run]
        self.assertEqual(missing, [], "expected run.json to hold every field the contract names, found these missing: %r" % missing)
        self.assertEqual((run["skill"], run["kind"], run["status"]), ("echo-back", "normal", "finished"),
                         "expected skill echo-back, kind normal, status finished, found %r" % ((run["skill"], run["kind"], run["status"]),))
        self.assertRegex(run["fingerprint"], r"^[0-9a-f]{64}$", "expected a sha256 fingerprint")
        self.assertEqual(run["model"], "claude-opus-4-1-20250805",
                         "expected the model from the transcript's init line, found %r" % run["model"])
        self.assertEqual(run["claude_version"], "2.0.31 (Claude Code)",
                         "expected the first line of `claude --version`, found %r" % run["claude_version"])
        self.assertRegex(str(run["started"]), r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", "expected an ISO start time")
        self.assertIsInstance(run["duration_s"], (int, float), "expected duration_s to be a number")
        self.assertEqual((run["usage"].get("input_tokens"), run["usage"].get("output_tokens")), (170, 50),
                         "expected token usage summed over the result lines (100+70 in, 20+30 out), found %r" % run["usage"])
        self.assertEqual((run["turns"], run["standin_turns"]), (2, 1),
                         "expected 2 skill turns and 1 Stand-in turn, found %r" % ((run["turns"], run["standin_turns"]),))
        expected_stage = os.environ.get("SKILL_RUNS_STAGE") or "built"
        self.assertEqual(run["stage"], expected_stage, "expected the stage %r, found %r" % (expected_stage, run["stage"]))
        self.assertIn(SKILL_FOLDERS + "/echo-back/normal/case.md", run["files"],
                      "expected run.json's files to map the case to its hash, found %r" % sorted(run["files"])[:20])

    def test_conversation_and_changed_files_hold_every_turn_tool_call_and_change(self):
        self.script(turns=[{"text": "Which note do you want back?",
                            "tools": [{"name": "Read", "input": {"file_path": "{CWD}/notes.md"}},
                                      {"name": "Bash", "input": {"command": "ls"}}],
                            "write": {"notes.md": "# Notes\n\n- Water the fern on Mondays.\n", "echo/latest.md": "kettle\n"}},
                           {"text": "The blue kettle is on the left shelf."}],
                    standin=["The kettle note.", "[done]"])
        code, out, err = self.run_kind("normal")
        self.expect_exit(code, 0, out, err, "a run that reads, runs a command and changes two files")
        folder = self.saved("normal")
        conversation = self.file_text(os.path.join(folder, "conversation.md"))
        order = [REQUEST, "Which note do you want back?", "The kettle note.", "The blue kettle is on the left shelf."]
        # Each part is searched for after the end of the one before it: turn 2's text is also inside the request.
        positions, start = [], 0
        for part in order:
            at = conversation.find(part, start)
            positions.append(at)
            if at < 0:
                break
            start = at + len(part)
        self.assertTrue(len(positions) == len(order) and all(p >= 0 for p in positions),
                        "expected the request, turn 1, the Stand-in answer and turn 2 in that order in conversation.md, "
                        "found positions %r in %r" % (positions, clip(conversation)))
        tool_lines = [l for l in conversation.splitlines() if re.search(r"\bRead\b", l) and "notes.md" in l]
        self.assertTrue(tool_lines, "expected the Read of notes.md on one line of conversation.md, found %r" % clip(conversation))
        self.assertTrue([l for l in conversation.splitlines() if re.search(r"\bBash\b", l)],
                        "expected the Bash call on one line of conversation.md, found %r" % clip(conversation))
        diff = self.file_text(os.path.join(folder, "changed-files.diff"))
        self.save("changed-files.diff", diff)
        self.assertIn("Water the fern on Mondays", diff, "expected the change to notes.md in changed-files.diff")
        self.assertIn("echo/latest.md", diff, "expected the new untracked file echo/latest.md in changed-files.diff")
        transcript = self.file_text(os.path.join(folder, "transcript.jsonl"))
        self.assertTrue(any(json.loads(l).get("type") == "result" for l in transcript.splitlines() if l.strip()),
                        "expected the raw stream-json result lines in transcript.jsonl")

    def test_saved_result_goes_to_the_main_checkouts_evidence_when_run_from_a_worktree(self):
        """Rule: Saved Results live in the Evidence folder of the main checkout, shared by every worktree."""
        worktree = os.path.join(self.tmp, "wt")
        git(self.proj, "worktree", "add", "-q", "--detach", worktree)
        self.require_tool(worktree)
        code, out, err = self.tool("run", os.path.join(worktree, SKILL_FOLDERS, "echo-back"), "--kind", "normal",
                                   proj=worktree, evidence=False)
        self.expect_exit(code, 0, out, err, "a run started from a worktree, with no SKILL_RUNS_EVIDENCE")
        main = os.path.join(self.proj, "test", "evidence", "skill-runs", "echo-back", "normal", "conversation.md")
        side = os.path.join(worktree, "test", "evidence", "skill-runs", "echo-back", "normal", "conversation.md")
        self.assertTrue(os.path.isfile(main), "expected the Saved Result in the main checkout's test/evidence/, found none at %s" % main)
        self.assertFalse(os.path.exists(side), "expected no Saved Result in the worktree's own test/evidence/, found %s" % side)


class TheSealedHome(Task1):
    """Rules: what is copied where, the test home, its settings, the environment and the temporary folders."""

    def run_once(self, **script):
        if script:
            self.script(**script)
        code, out, err = self.run_kind("normal")
        calls = self.save_calls()
        self.expect_exit(code, 0, out, err, "`skill-runs run --kind normal`")
        turns = [c for c in calls if c["kind"] == "turn"]
        if not turns:
            self.fail("expected at least one skill turn of the stub `claude`, found calls %r" % [c["kind"] for c in calls])
        return calls, turns[0]

    def test_the_stack_is_copied_from_the_working_tree_without_plan_or_the_verification_home(self):
        marker = "Uncommitted line that a break on purpose would add, plan 37."
        self.edit("skills/cross-plan/templates/plan.md", append="\n%s\n" % marker)
        self.edit("skills/cross-plan/untracked-note.md", text="not listed by git ls-files\n")
        calls, turn = self.run_once(read_back=["skills/cross-plan/templates/plan.md", "skills/cross-plan/untracked-note.md"])
        stack = turn.get("stack")
        self.assertTrue(stack, "expected the test home's skills to be links into a stack copy, found %r" % turn.get("home_skills"))
        self.assertFalse(os.path.realpath(stack).startswith(os.path.realpath(self.proj)),
                         "expected the stack to be a copy, found the installed skills pointing into the project %s" % stack)
        back = turn.get("read_back") or {}
        self.assertIn(marker, back.get("skills/cross-plan/templates/plan.md") or "",
                      "expected the stack copy to hold the file as it is on disk, uncommitted line included, found %r"
                      % clip(back.get("skills/cross-plan/templates/plan.md"), 200))
        self.assertIsNone(back.get("skills/cross-plan/untracked-note.md"),
                          "expected only files git ls-files lists in the stack copy, found an untracked file copied")
        self.assertEqual(turn.get("stack_has"), {"plan": False, "test": False},
                         "expected the stack copy to hold neither plan/ nor the verification home test/, found %r" % turn.get("stack_has"))
        self.assertEqual(turn.get("cwd_has"), {"plan": False, "test": False},
                         "expected the sample project copy to hold neither plan/ nor test/, found %r" % turn.get("cwd_has"))

    def test_the_stack_is_installed_by_the_readme_into_a_new_test_home_never_a_link_into_the_project(self):
        """Non-negotiable 1, the stub half: HOME is the test home and no installed skill is a link into the project."""
        calls, turn = self.run_once()
        problems = []
        for call in calls:
            if call["kind"] in ("doctor", "turn"):
                home = os.path.realpath(call["home"] or "")
                for bad, what in ((os.path.realpath(self.user_home), "the user's home"), (os.path.realpath(self.proj), "the project"),
                                  (os.path.realpath(ROOT), "this checkout")):
                    if home == bad or home.startswith(bad + os.sep):
                        problems.append("%s call ran with HOME %s inside %s" % (call["kind"], call["home"], what))
        skills, agents = turn.get("home_skills") or {}, turn.get("home_agents") or {}
        if not turn.get("stack"):
            self.fail("expected the test home's skills to be links into a stack copy, found %r" % skills)
        for want in ("cross-plan", "cross-verification", "cross-execute", "grill-what"):
            if want not in skills:
                problems.append("skill %s not installed in the test home" % want)
        for want in ("cross-judge-chef.md", "cross-verification-chef.md"):
            if want not in agents:
                problems.append("agent %s not installed in the test home" % want)
        for name, info in list(skills.items()) + list(agents.items()):
            real = info["real"]
            for bad in (os.path.realpath(self.proj), os.path.realpath(ROOT), os.path.realpath(main_checkout())):
                if real == bad or real.startswith(bad + os.sep):
                    problems.append("%s resolves into the project: %s" % (name, real))
            if not os.path.realpath(turn["stack"]) in real and info["link"]:
                problems.append("%s links outside the stack copy: %s" % (name, real))
        self.note("installed skills: %r\nagents: %r" % (sorted(skills), sorted(agents)))
        self.assertEqual(problems, [], "expected a new test home with the stack installed from a copy, found: %r" % problems)
        self.assertEqual(os.listdir(self.user_home), [], "expected nothing written to the user's home, found %r" % os.listdir(self.user_home))

    def test_research_skills_are_removed_from_the_test_home_and_denied_in_its_settings(self):
        """Non-negotiable 2: no research skill or agent in the test home, and settings that deny them and turn on
        the sandbox."""
        calls, turn = self.run_once()
        skills, agents = turn.get("home_skills") or {}, turn.get("home_agents") or {}
        present = [s for s in RESEARCH if s in skills] + (["cross-research-chef.md"] if "cross-research-chef.md" in agents else [])
        self.assertEqual(present, [], "expected no research skill or cross-research-chef in the test home, found %r" % present)
        settings = turn.get("settings")
        self.save("test-home-settings.json", json.dumps(settings, indent=1))
        if not isinstance(settings, dict):
            self.fail("expected <test home>/.claude/settings.json as JSON, found %r" % settings)
        sandbox = settings.get("sandbox") or {}
        self.assertEqual((sandbox.get("enabled"), sandbox.get("allowUnsandboxedCommands")), (True, False),
                         "expected the sandbox enabled with no unsandboxed commands, found %r" % sandbox)
        deny = (settings.get("permissions") or {}).get("deny") or []
        want = ["Skill(cross-research)", "Skill(find-best-practice)", "Skill(research-options)", "Agent(cross-research-chef)",
                "Task(cross-research-chef)", "Read(**/cross-research/**)", "Read(**/find-best-practice/**)",
                "Read(**/research-options/**)", "Read(**/cross-research-chef*)"]
        def forms(path):
            real = os.path.realpath(path)
            return {"//%s/**" % p.lstrip("/") for p in (path, real, re.sub(r"^/private/", "/", real))}
        for tool in ("Edit", "Write"):
            for path, what in ((self.user_home, "the real home"), (os.path.dirname(self.proj), "the project's folder and its siblings")):
                if not any("%s(%s)" % (tool, f) in deny for f in forms(path)):
                    want.append("%s(//%s/**) for %s" % (tool, os.path.realpath(path).lstrip("/"), what))
        missing = [w for w in want if w not in deny]
        self.assertEqual(missing, [], "expected every deny rule the contract names, found these missing: %r (deny holds %r)" % (missing, deny))

    def test_only_path_home_lang_term_tmpdir_and_one_token_reach_claude(self):
        """Rule: only PATH, HOME, LANG, TERM and one of the two tokens reach `claude` (TMPDIR as the contract adds)."""
        self.script(turns=[{"text": "Which one?"}, {"text": "The blue kettle is on the left shelf."}],
                    standin=["The kettle.", "[done]"])
        code, out, err = self.tool("run", self.folder(), "--kind", "normal", both_tokens=True)
        calls = self.save_calls()
        self.expect_exit(code, 0, out, err, "a run with both tokens and two extra variables set")
        problems = []
        for call in calls:
            extra = set(call["env_keys"]) - ALLOWED_ENV - set(TOKENS) - {"__CF_USER_TEXT_ENCODING", "__PYVENV_LAUNCHER__"}
            if extra:
                problems.append("%s call got %r" % (call["kind"], sorted(extra)))
            if call["token"] != ["CLAUDE_CODE_OAUTH_TOKEN"]:
                problems.append("%s call got tokens %r, expected only CLAUDE_CODE_OAUTH_TOKEN" % (call["kind"], call["token"]))
        kinds = sorted(set(c["kind"] for c in calls))
        self.assertTrue({"doctor", "turn", "standin"} <= set(kinds), "expected doctor, turn and Stand-in calls, found %r" % kinds)
        self.assertEqual(problems, [], "expected only the named environment to reach `claude`, found: %r" % problems)

    def test_tmpdir_points_inside_the_sample_projects_temporary_folder(self):
        calls, turn = self.run_once()
        tmpdir, cwd = os.path.realpath(turn.get("tmpdir") or ""), os.path.realpath(turn["cwd"])
        root = os.path.realpath(self.tool_tmp)
        common = os.path.commonpath([tmpdir, cwd]) if tmpdir else ""
        self.assertTrue(tmpdir and common.startswith(root + os.sep) and common != root,
                        "expected TMPDIR inside the sample project's temporary folder (shared with the copy at %s), found %r"
                        % (cwd, turn.get("tmpdir")))

    def test_both_temporary_folders_are_deleted_when_the_run_ends(self):
        calls, turn = self.run_once()
        left = [p for p in (turn["home"], turn.get("stack"), turn["cwd"], turn.get("tmpdir")) if p and os.path.exists(p)]
        self.assertEqual(left, [], "expected the test home, the stack copy and the sample project copy deleted, found %r" % left)
        self.assertEqual(os.listdir(self.tool_tmp), [], "expected nothing left in the tool's TMPDIR, found %r" % os.listdir(self.tool_tmp))

    def test_both_temporary_folders_are_deleted_when_the_run_fails(self):
        self.script(turns=[{"text": "partial", "exit": 137}])
        code, out, err = self.run_kind("normal")
        calls = self.save_calls()
        self.expect_exit(code, 1, out, err, "a run whose `claude` exits 137")
        turn = [c for c in calls if c["kind"] == "turn"][0]
        left = [p for p in (turn["home"], turn.get("stack"), turn["cwd"]) if p and os.path.exists(p)]
        self.assertEqual(left, [], "expected both temporary folders deleted after a failed run, found %r" % left)
        self.assertEqual(os.listdir(self.tool_tmp), [], "expected nothing left in the tool's TMPDIR, found %r" % os.listdir(self.tool_tmp))

    def test_the_request_is_the_first_turn_word_for_word_with_the_contracts_flags(self):
        calls, turn = self.run_once()
        doctor = [c for c in calls if c["kind"] == "doctor"]
        if not doctor:
            self.fail("expected the doctor call before the run, found calls %r" % [c["kind"] for c in calls])
        self.assertLess(calls.index(doctor[0]), calls.index(turn), "expected the doctor before the first skill turn")
        self.assertEqual(doctor[0]["cwd_listing"], [], "expected the doctor to run in an empty folder, found %r" % doctor[0]["cwd_listing"])
        argv = turn["argv"]
        request = case_section(os.path.join(self.folder(), "normal", "case.md"), "Request")
        problems = []
        if argv[argv.index("-p") + 1] != request:
            problems.append("prompt %r is not the request %r" % (argv[argv.index("-p") + 1], request))
        for flag, value in (("--output-format", "stream-json"), ("--permission-mode", "bypassPermissions"),
                            ("--settings", os.path.join(turn["home"], ".claude", "settings.json")), ("--model", "opus")):
            if flag not in argv or argv[argv.index(flag) + 1] != value:
                problems.append("%s %s missing" % (flag, value))
        if "--verbose" not in argv:
            problems.append("--verbose missing")
        if "--session-id" not in argv or not re.match(r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$",
                                                       argv[argv.index("--session-id") + 1]):
            problems.append("--session-id <uuid4> missing")
        if "notes.md" not in (turn["cwd_listing"] or []) or ".git" not in (turn["cwd_listing"] or []):
            problems.append("cwd %r is not a git copy of the sample project (listing %r)" % (turn["cwd"], turn["cwd_listing"]))
        self.assertEqual(problems, [], "expected the first turn as the contract fixes it, found: %r" % problems)

    def test_nothing_in_the_test_home_the_sample_or_the_request_says_it_is_a_test(self):
        standin = case_section(os.path.join(self.folder(), "normal", "case.md"), "Stand-in User")
        needles = ["Stand-in User", "Quality List", "skill-runs", "case.md", "this is a test", standin]
        calls, turn = self.run_once(needles=needles)
        hits = {}
        for call in calls:
            if call["kind"] in ("turn",):
                # The installed stack is the thing under test and may name these words (plan 37 Task 37.3 puts
                # them in the agent files), so only what the tool writes or brings in for this run is searched:
                # the test home's own files (not links into the stack copy), the sample copy and the request.
                # Quality List lines are searched everywhere, the stack copy included, by Non-negotiable 4's Check.
                for place in ("home_own", "cwd"):
                    for i, files in (call.get("needle_hits") or {}).get(place, {}).items():
                        hits.setdefault(needles[int(i)], set()).update(files)
                prompt = call["argv"][call["argv"].index("-p") + 1]
                for n in needles:
                    if n.lower() in prompt.lower():
                        hits.setdefault(n, set()).add("the request")
        self.assertEqual({k: sorted(v) for k, v in hits.items()}, {},
                         "expected nothing in the test home's own files, the sample copy or the request to say it is a "
                         "test, found these words: %r" % {k: sorted(v)[:5] for k, v in hits.items()})


# ---------------------------------------------------------------- Behaviors 2 and 3: reuse and what changed

class Reuse(Task1):
    """Behavior 2 and 3, and the Examples: reused while the fingerprint matches, run again and named when not."""

    def first(self, **script):
        if script:
            self.script(**script)
        code, out, err = self.run_kind("normal")
        self.expect_exit(code, 0, out, err, "the first run")
        short, _ = self.ran_line_hash(out)
        stub_claude.clear(self.stub)
        return short

    def again(self):
        code, out, err = self.run_kind("normal")
        self.save_calls()
        return code, out, err

    def expect_reused(self, short, what):
        code, out, err = self.again()
        self.expect_exit(code, 0, out, err, "the second run after %s" % what)
        self.expect_line(out, r"^reused normal · fingerprint %s still matches \(0 runs\)$" % short,
                         "`reused normal · fingerprint %s still matches (0 runs)` after %s" % (short, what))
        self.assertEqual(self.calls(), [], "expected no `claude` process when reused, found %r" % [c["kind"] for c in self.calls()])

    def expect_ran_naming(self, short, named, what):
        code, out, err = self.again()
        self.expect_exit(code, 0, out, err, "the run after %s" % what)
        line = self.expect_line(out, r"^ran normal in .+ · \d+ turns? · saved fingerprint [0-9a-f]{12} · .*changed since %s" % short,
                                "a `ran normal … · <what> changed since %s` line after %s" % (short, what))
        changed = line.split(" · ", 3)[3]
        self.assertIn(named, changed, "expected %r named as changed after %s, found %r" % (named, what, line))
        self.assertTrue(first_turns(self.calls()), "expected a new run after %s, found no skill turn" % what)
        return line

    def test_the_same_command_again_says_reused_and_starts_no_claude(self):
        self.expect_reused(self.first(), "nothing changed")

    def test_a_new_claude_code_version_alone_does_not_run_again(self):
        short = self.first()
        self.script(version="2.9.99 (Claude Code)")
        self.expect_reused(short, "only the Claude Code version changed")

    def test_a_stack_file_the_run_never_read_does_not_run_again(self):
        short = self.first()
        self.edit("skills/tdd/SKILL.md", append="\nA line no run of /echo-back read.\n")
        self.expect_reused(short, "a stack file the run never read changed")

    def test_a_changed_case_runs_again_and_names_it(self):
        short = self.first()
        self.edit(SKILL_FOLDERS + "/echo-back/normal/case.md", append="\n")
        self.expect_ran_naming(short, SKILL_FOLDERS + "/echo-back/normal/case.md", "the case changed")

    def test_a_line_added_to_the_skills_skill_md_runs_again_and_names_it(self):
        short = self.first()
        rel = SAMPLE + "/.claude/skills/echo-back/SKILL.md"
        self.edit(rel, append="\n* Keep the user's punctuation.\n")
        self.expect_ran_naming(short, rel, "a line was added to the skill's SKILL.md")

    def test_a_new_file_in_the_skills_folder_runs_again_and_names_it(self):
        short = self.first()
        rel = SAMPLE + "/.claude/skills/echo-back/examples.md"
        self.edit(rel, text="# Examples\n")
        self.expect_ran_naming(short, rel, "a file was added to the skill's folder")

    def test_a_stack_skill_changed_runs_again_and_names_skills_skill_md(self):
        """The Example row: after a line is added to a stack skill's SKILL.md, `ran normal … · skills/<skill>/SKILL.md
        changed since <old hash>` (a stack skill under test, here /grill-what)."""
        self.script(turns=[{"text": "What does nice mean?\n\n➡️ Recommended: easier to read."}], standin=["[done]"])
        self.write_case("normal", "/grill-what Make the notes nicer.", skill="grill-what")
        code, out, err = self.tool("run", self.folder("grill-what"), "--kind", "normal")
        self.expect_exit(code, 0, out, err, "the first run of /grill-what")
        short, _ = self.ran_line_hash(out)
        stub_claude.clear(self.stub)
        self.edit("skills/grill-what/SKILL.md", append="\nOne more line.\n")
        code, out, err = self.tool("run", self.folder("grill-what"), "--kind", "normal")
        self.expect_exit(code, 0, out, err, "the run after skills/grill-what/SKILL.md changed")
        line = self.expect_line(out, r"^ran normal in .+ · skills/grill-what/SKILL\.md.* changed since %s" % short,
                                "`ran normal … · skills/grill-what/SKILL.md changed since %s`" % short)

    def test_a_stack_file_the_last_run_read_runs_again_and_names_it(self):
        short = self.first(turns=[{"text": "The blue kettle is on the left shelf.",
                                   "tools": [{"name": "Read", "input": {"file_path": "{HOME}/.claude/skills/cross-plan/templates/plan.md"}}]}])
        run = self.run_json()
        self.assertIn("skills/cross-plan/templates/plan.md", run.get("read_files") or [],
                      "expected a Read through the test home's link mapped back to skills/cross-plan/templates/plan.md, found %r"
                      % run.get("read_files"))
        self.edit("skills/cross-plan/templates/plan.md", append="\nA new line.\n")
        self.expect_ran_naming(short, "skills/cross-plan/templates/plan.md", "a stack file the last run read changed")

    def test_a_skill_the_last_run_loaded_runs_again_and_names_its_skill_md(self):
        short = self.first(turns=[{"text": "The blue kettle is on the left shelf.",
                                   "tools": [{"name": "Skill", "input": {"skill": "grill-what"}}]}])
        self.assertIn("skills/grill-what/SKILL.md", self.run_json().get("read_files") or [],
                      "expected the Skill tool's grill-what mapped to skills/grill-what/SKILL.md in read_files")
        self.edit("skills/grill-what/SKILL.md", append="\nA new line.\n")
        self.expect_ran_naming(short, "skills/grill-what/SKILL.md", "a skill the last run loaded changed")

    def test_a_file_read_by_an_agent_the_run_started_runs_again_and_names_it(self):
        short = self.first(turns=[{"text": "The blue kettle is on the left shelf.",
                                   "tools": [{"name": "Task", "input": {"subagent_type": "cross-judge-chef", "prompt": "check"}},
                                             {"name": "Read", "input": {"file_path": "{STACK}/docs/plan-files.md"}}]}])
        read_files = self.run_json().get("read_files") or []
        self.assertIn("agents/cross-judge-chef/AGENT.md", read_files,
                      "expected the agent cross-judge-chef mapped to agents/cross-judge-chef/AGENT.md, found %r" % read_files)
        self.assertIn("docs/plan-files.md", read_files, "expected a Read in the stack copy mapped to docs/plan-files.md, found %r" % read_files)
        self.edit("docs/plan-files.md", append="\nA new line.\n")
        self.expect_ran_naming(short, "docs/plan-files.md", "a file an agent of the run read changed")

    def test_a_sample_file_the_last_run_read_is_mapped_back(self):
        self.first(turns=[{"text": "The blue kettle is on the left shelf.", "tools": [{"name": "Read", "input": {"file_path": "{CWD}/notes.md"}}]}])
        read_files = self.run_json().get("read_files") or []
        self.assertIn(SAMPLE + "/notes.md", read_files, "expected the sample copy's notes.md mapped to %s/notes.md, found %r" % (SAMPLE, read_files))

    def test_a_changed_file_in_rules_runs_again_and_names_it(self):
        short = self.first()
        self.edit("rules/cross-doors.md", append="\nA new line.\n")
        self.expect_ran_naming(short, "rules/cross-doors.md", "a file in rules/ changed")

    def test_a_changed_installed_agent_file_runs_again_and_names_it(self):
        short = self.first()
        self.edit("agents/cross-runner-chef/AGENT.md", append="\nA new line.\n")
        self.expect_ran_naming(short, "agents/cross-runner-chef/AGENT.md", "an installed agent file changed")

    def test_a_changed_file_in_the_sample_projects_claude_folder_runs_again_and_names_it(self):
        short = self.first()
        rel = SAMPLE + "/.claude/agents/note-keeper.md"
        self.edit(rel, text="---\nname: note-keeper\n---\nKeeps notes.\n")
        self.expect_ran_naming(short, rel, "a file in the sample project's .claude/ changed")

    def test_a_changed_model_runs_again_and_names_the_model(self):
        short = self.first()
        self.write_case("normal", REQUEST, standin=case_section(os.path.join(self.folder(), "normal", "case.md"), "Stand-in User"),
                        limits=["Model: sonnet"])
        line = self.expect_ran_naming(short, "the model", "the case's model changed to sonnet")
        turn = first_turns(self.calls())[0]
        self.assertEqual(turn["argv"][turn["argv"].index("--model") + 1], "sonnet", "expected the new run on --model sonnet")

    def test_a_saved_result_from_another_skill_runs_version_runs_again_and_names_it(self):
        short = self.first()
        path = os.path.join(self.saved("normal"), "run.json")
        run = json.load(open(path))
        run["skill_runs_version"] = "0.0.1-older"
        run["fingerprint"] = hashlib.sha256(b"made by an older skill-runs").hexdigest()
        json.dump(run, open(path, "w"))
        code, out, err = self.again()
        self.expect_exit(code, 0, out, err, "the run after a Saved Result made by an older skill-runs")
        self.expect_line(out, r"^ran normal in .+ · .*skill-runs version.* changed since [0-9a-f]{12}",
                         "`… · skill-runs version changed since <old hash>`")

    def test_a_new_run_moves_the_old_saved_result_to_earlier(self):
        self.first()
        old = self.run_json()["fingerprint"]
        self.edit(SKILL_FOLDERS + "/echo-back/normal/case.md", append="\n")
        code, out, err = self.again()
        self.expect_exit(code, 0, out, err, "the run after the case changed")
        earlier = os.path.join(self.saved("normal"), "earlier", "1", "run.json")
        self.assertTrue(os.path.isfile(earlier), "expected the replaced Saved Result under normal/earlier/1/, found none")
        self.assertEqual(json.load(open(earlier))["fingerprint"], old, "expected earlier/1/ to hold the old run")
        self.assertNotEqual(self.run_json()["fingerprint"], old, "expected the new run in normal/")


# ---------------------------------------------------------------- Behavior 4: the Stand-in User

class StandInUser(Task1):
    def test_a_turn_ending_with_a_question_starts_a_fresh_stand_in_user_whose_answer_is_resumed(self):
        self.script(turns=[{"text": "Noted.\n\n" + QUESTION}, {"text": "The blue kettle is on the left shelf."}],
                    standin=["Yes, the left one by the door.", "[done]"])
        code, out, err = self.run_kind("normal")
        calls = self.save_calls()
        self.expect_exit(code, 0, out, err, "a run whose first turn asks a question")
        standins = [c for c in calls if c["kind"] == "standin"]
        turns = [c for c in calls if c["kind"] == "turn"]
        if not standins or len(turns) < 2:
            self.fail("expected a Stand-in call and a second skill turn, found %r" % [c["kind"] for c in calls])
        s = standins[0]
        argv = s["argv"]
        problems = []
        for flag, value in (("--model", "sonnet"), ("--tools", ""), ("--output-format", "json")):
            if flag not in argv or argv[argv.index(flag) + 1] != value:
                problems.append("%s %r missing" % (flag, value))
        if s["cwd_listing"] != [] or os.path.realpath(s["cwd"]) == os.path.realpath(turns[0]["cwd"]):
            problems.append("the Stand-in User ran in %s (listing %r), not an empty folder" % (s["cwd"], s["cwd_listing"]))
        prompt = argv[argv.index("-p") + 1]
        template = open(os.path.join(self.proj, "skills/cross-verification/templates/stand-in-user.md"), encoding="utf-8").read() \
            if os.path.isfile(os.path.join(self.proj, "skills/cross-verification/templates/stand-in-user.md")) else None
        if template is None:
            problems.append("skills/cross-verification/templates/stand-in-user.md does not exist")
        elif not prompt.startswith(template.strip()[:200]):
            problems.append("the prompt does not start with templates/stand-in-user.md")
        script = case_section(os.path.join(self.folder(), "normal", "case.md"), "Stand-in User")
        for want in ("## Your script", script, "## The conversation so far", REQUEST, QUESTION):
            if want not in prompt:
                problems.append("the prompt lacks %r" % clip(want, 80))
        if prompt.find("## Your script") > prompt.find("## The conversation so far"):
            problems.append("`## Your script` comes after `## The conversation so far`")
        second = turns[1]["argv"]
        session = turns[0]["argv"][turns[0]["argv"].index("--session-id") + 1]
        if "--resume" not in second or second[second.index("--resume") + 1] != session or "--session-id" in second:
            problems.append("the second turn did not resume session %s: %r" % (session, second))
        elif second[second.index("-p") + 1] != "Yes, the left one by the door.":
            problems.append("the second turn's prompt is not the Stand-in answer")
        self.assertEqual(problems, [], "expected the Stand-in User as Behavior 4 says, found: %r" % problems)

    def test_done_from_the_stand_in_user_ends_the_run(self):
        self.script(turns=[{"text": QUESTION}, {"text": "should never be played"}], standin=["[done]"])
        code, out, err = self.run_kind("normal")
        self.save_calls()
        self.expect_exit(code, 0, out, err, "a run the Stand-in User ends with [done]")
        self.assertEqual(len(self.calls("turn")), 1, "expected no skill turn after [done], found %d turns" % len(self.calls("turn")))

    def test_only_a_question_in_the_last_paragraph_calls_the_stand_in_user(self):
        self.script(turns=[{"text": "Did you mean the kettle? I assumed so.\n\nThe blue kettle is on the left shelf."}],
                    standin=["should never be asked"])
        code, out, err = self.run_kind("normal")
        self.save_calls()
        self.expect_exit(code, 0, out, err, "a run whose last paragraph asks nothing")
        self.assertEqual(self.calls("standin"), [], "expected no Stand-in call when the last paragraph has no `?`")

    def test_finished_when_sends_a_turn_without_the_text_to_the_stand_in_user(self):
        self.write_case("normal", REQUEST, limits=["Finished when: ALL ECHOED"])
        self.script(turns=[{"text": "Working on it."}, {"text": "ALL ECHOED: The blue kettle is on the left shelf."}],
                    standin=["Go on.", "[done]"])
        code, out, err = self.run_kind("normal")
        self.save_calls()
        self.expect_exit(code, 0, out, err, "a run with `Finished when: ALL ECHOED`")
        self.assertEqual((len(self.calls("standin")), len(self.calls("turn"))), (1, 2),
                         "expected one Stand-in answer between a turn without the text and the turn with it, found %r"
                         % [c["kind"] for c in self.calls()])

    def test_the_skill_and_the_stand_in_user_never_see_the_quality_list(self):
        """Non-negotiable 4, the Stand-in half."""
        lines = quality_lines(self.folder())
        self.script(turns=[{"text": QUESTION}, {"text": "The blue kettle is on the left shelf."}],
                    standin=["The left one.", "[done]"], needles=lines)
        code, out, err = self.run_kind("normal")
        calls = self.save_calls()
        self.expect_exit(code, 0, out, err, "a run with a Stand-in turn")
        found = []
        for call in calls:
            if call["kind"] in ("turn", "standin", "doctor"):
                joined = "\n".join(call["argv"])
                found += ["%s argv: %s" % (call["kind"], l) for l in lines if l in joined]
                for place, hits in (call.get("needle_hits") or {}).items():
                    found += ["%s in %s: %s" % (lines[int(i)], place, files[:3]) for i, files in hits.items()]
        self.assertTrue(self.calls("standin"), "expected a Stand-in call to inspect")
        self.assertEqual(found, [], "expected no Quality List line in anything passed to the skill or the Stand-in User, nor in "
                                    "the test home, the stack copy or the sample copy, found: %r" % found)


# ---------------------------------------------------------------- Behaviors 5 to 10 and Non-negotiable 3

class FailsLoudly(Task1):
    """Non-negotiable 3: not logged in, a crash, the turn limit, a timeout and a missing sandbox each exit 1 with the
    reason, from `run` and from `check`, never 0 and never a skip."""

    def expect_fail(self, regex, what, kind="normal", via="run", **env_args):
        if via == "run":
            code, out, err = self.run_kind(kind, **env_args)
        else:
            code, out, err = self.tool("check", self.folder(), "--lines", "1", **env_args)
        self.save_calls()
        self.expect_exit(code, 1, out, err, "`skill-runs %s` when %s" % (via, what))
        line = self.expect_line(out, r"^FAIL .*" + regex, "a FAIL line for %s" % what)
        self.assertNotRegex(out.lower(), r"\bskip", "expected no skip, found %r" % clip(out))
        return line

    def test_no_token_fails_not_logged_in_without_calling_claude(self):
        self.expect_fail("normal: " + re.escape(NOT_LOGGED_IN), "no token is set", token=False)
        other = [c["kind"] for c in self.calls() if c["kind"] != "version"]
        self.assertEqual(other, [], "expected no `claude` call but --version without a token, found %r" % other)

    def test_no_token_fails_check_with_exit_1(self):
        self.expect_fail(re.escape(NOT_LOGGED_IN), "no token is set", via="check", token=False)

    def test_a_doctor_that_cannot_answer_fails_not_logged_in(self):
        for doctor in ({"exit": 1, "stdout": "Invalid API key · Please run /login\n"},
                       {"stdout": "Invalid API key · Please run /login\n"},
                       {"is_error": True, "result": "Invalid API key"},
                       {"result": ""}):
            with self.subTest(doctor=doctor):
                stub_claude.clear(self.stub)
                self.script(doctor=doctor)
                self.expect_fail(re.escape(NOT_LOGGED_IN), "the doctor answers %r" % doctor)
                self.assertEqual(self.calls("turn"), [], "expected no skill turn after the doctor failed")

    def test_a_missing_sandbox_refuses_to_run(self):
        line = self.expect_fail(r"normal: no command sandbox: ", "neither sandbox-exec nor bwrap is on PATH", sandbox=False)
        self.assertIn("refusing to run without it", line, "expected the reason in plain words, found %r" % line)
        self.assertEqual([c["kind"] for c in self.calls() if c["kind"] not in ("version",)], [],
                         "expected no doctor or skill turn without a sandbox, found %r" % [c["kind"] for c in self.calls()])

    def test_a_missing_sandbox_fails_check_with_exit_1(self):
        self.expect_fail(r"no command sandbox", "no sandbox", via="check", sandbox=False)

    def test_a_crash_fails_with_the_exit_code_the_time_and_the_transcript(self):
        self.script(turns=[{"text": "partial", "exit": 137}])
        line = self.expect_fail(r"normal: claude exited with 137 after \d+(\.\d+)?s · transcript (\S+)", "claude exits 137")
        path = re.search(r"transcript (\S+)", line).group(1)
        self.assertTrue(os.path.isfile(path), "expected the transcript the line names to exist, found none at %s" % path)
        failure = os.path.join(self.saved("normal"), "last-failure")
        self.assertTrue(os.path.isfile(os.path.join(failure, "transcript.jsonl")), "expected last-failure/transcript.jsonl")
        self.assertEqual(json.load(open(os.path.join(failure, "run.json"))).get("status"), "failed",
                         "expected last-failure/run.json with status failed")
        self.assertFalse(os.path.isfile(os.path.join(self.saved("normal"), "conversation.md")),
                         "expected no Saved Result marked current after a crash")

    def test_a_crash_fails_check_with_exit_1(self):
        self.script(turns=[{"text": "partial", "exit": 137}])
        self.expect_fail(r"claude exited with 137", "claude exits 137", via="check")

    def test_a_crash_never_replaces_the_saved_result(self):
        code, out, err = self.run_kind("normal")
        self.expect_exit(code, 0, out, err, "the first run")
        before = self.run_json()["fingerprint"]
        self.edit(SKILL_FOLDERS + "/echo-back/normal/case.md", append="\n")
        self.script(turns=[{"text": "partial", "exit": 137}])
        self.expect_fail(r"claude exited with 137", "claude exits 137 on the second run")
        self.assertEqual(self.run_json()["fingerprint"], before, "expected the old Saved Result kept after a failed run")

    def test_a_result_line_with_is_error_fails_the_run(self):
        self.script(turns=[{"text": "API Error: 500", "is_error": True}])
        self.expect_fail(r"normal: ", "the result line has is_error true")
        self.assertFalse(os.path.isfile(os.path.join(self.saved("normal"), "conversation.md")), "expected no Saved Result")

    def test_25_stand_in_turns_fail_did_not_finish(self):
        """The Example row: a stub `claude` that never stops asking."""
        self.write_case("hard", "/echo-back Which pot is it?")
        self.script(turns=[{"text": "Turn {N}: which pot do you mean?"}], standin=["The third one."])
        self.expect_fail(re.escape("hard: did not finish: 25 Stand-in turns reached"), "the skill never stops asking", kind="hard")
        self.assertEqual(len(self.calls("standin")), 25, "expected exactly 25 Stand-in turns, found %d" % len(self.calls("standin")))

    def test_25_stand_in_turns_fail_check_with_exit_1(self):
        for kind in ("normal", "hard", "hold-back"):
            self.write_case(kind, "/echo-back %s pot" % kind)
        self.script(turns=[{"text": "Turn {N}: which pot do you mean?"}], standin=["The third one."])
        self.expect_fail(r"did not finish: 25 Stand-in turns reached", "the skill never stops asking", via="check")

    def test_the_minutes_limit_fails_did_not_finish(self):
        """60 minutes, shortened to 1 by the case's `## Limits` (`- Minutes: 1`)."""
        self.write_case("hard", "/echo-back Slow one.", limits=["Minutes: 1"])
        self.script(turns=[{"text": "Turn {N}: still thinking, which pot?", "sleep": 25}], standin=["Go on."])
        start = time.time()
        self.expect_fail(r"hard: did not finish: 1 minutes? reached", "the run passes its minutes", kind="hard")
        self.assertLess(time.time() - start, 150, "expected the run stopped soon after 1 minute")

    def test_the_minutes_limit_fails_check_with_exit_1(self):
        for kind in ("normal", "hard", "hold-back"):
            self.write_case(kind, "/echo-back Slow %s." % kind, limits=["Minutes: 1"])
        self.script(turns=[{"text": "Turn {N}: still thinking, which pot?", "sleep": 25}], standin=["Go on."])
        self.expect_fail(r"did not finish: 1 minutes? reached", "the run passes its minutes", via="check")


class ResearchStaysShut(Task1):
    """Non-negotiable 2 and Behaviors 8 and 9: a run that opens research fails; a research skill is refused."""

    def expect_opened(self, tool, what):
        self.script(turns=[{"text": "The blue kettle is on the left shelf.", "tools": [tool]}])
        code, out, err = self.run_kind("normal")
        self.save_calls()
        self.expect_exit(code, 1, out, err, "a run that %s" % what)
        self.expect_line(out, r"^FAIL normal: " + re.escape(OPENED_RESEARCH), "`FAIL normal: %s`" % OPENED_RESEARCH)
        self.assertFalse(os.path.isfile(os.path.join(self.saved("normal"), "conversation.md")),
                         "expected no Saved Result from a run that opened research")

    def test_opening_cross_research_through_skill_fails(self):
        self.expect_opened({"name": "Skill", "input": {"skill": "cross-research"}}, "opens /cross-research through Skill")

    def test_opening_research_options_through_skill_fails(self):
        self.expect_opened({"name": "Skill", "input": {"skill": "research-options"}}, "opens /research-options through Skill")

    def test_reading_a_research_skill_fails(self):
        self.expect_opened({"name": "Read", "input": {"file_path": "{STACK}/skills/cross-research/SKILL.md"}},
                           "reads skills/cross-research/SKILL.md")

    def test_reading_find_best_practice_fails(self):
        self.expect_opened({"name": "Read", "input": {"file_path": "{STACK}/skills/find-best-practice/SKILL.md"}},
                           "reads find-best-practice")

    def test_starting_cross_research_chef_fails(self):
        self.expect_opened({"name": "Task", "input": {"subagent_type": "cross-research-chef", "prompt": "find"}},
                           "starts cross-research-chef through Task")

    def test_starting_cross_research_chef_through_agent_fails(self):
        self.expect_opened({"name": "Agent", "input": {"subagent_type": "cross-research-chef", "prompt": "find"}},
                           "starts cross-research-chef through Agent")

    def test_a_case_for_a_research_skill_is_refused_before_anything_else(self):
        for skill in RESEARCH + ("cross-research-chef",):
            with self.subTest(skill=skill):
                stub_claude.clear(self.stub)
                folder = self.folder(skill)
                shutil.copytree(self.folder("echo-back"), folder)
                code, out, err = self.tool("run", folder, "--kind", "normal")
                self.expect_exit(code, 1, out, err, "a run of /%s" % skill)
                self.expect_line(out, r"^FAIL /%s cannot be tested until research is ready$" % re.escape(skill),
                                 "`FAIL /%s cannot be tested until research is ready`" % skill)
                self.assertEqual(self.calls(), [], "expected no `claude` call at all, found %r" % [c["kind"] for c in self.calls()])

    def test_a_skill_that_does_not_exist_fails_with_no_run(self):
        folder = self.folder("tidy-notes")
        shutil.copytree(self.folder("echo-back"), folder)
        code, out, err = self.tool("run", folder, "--kind", "normal")
        self.save_calls()
        self.expect_exit(code, 1, out, err, "a run of a skill that does not exist")
        self.expect_line(out, r"^FAIL /tidy-notes does not exist yet$", "`FAIL /tidy-notes does not exist yet`")
        self.assertEqual([c["kind"] for c in self.calls() if c["kind"] != "version"], [],
                         "expected no doctor and no run, found %r" % [c["kind"] for c in self.calls()])


class TheLock(Task1):
    """Behavior 11: two Checks that start together share one run."""

    def test_two_runs_started_together_share_one_run(self):
        self.require_tool()          # a failure inside a thread would be lost; name the missing tool here
        self.script(turns=[{"text": "The blue kettle is on the left shelf.", "sleep": 4}])
        results = {}

        def go(name):
            results[name] = self.run_kind("normal")

        threads = [threading.Thread(target=go, args=(n,)) for n in ("a", "b")]
        for t in threads:
            t.start()
        for t in threads:
            t.join(600)
        self.save_calls()
        outs = [results[n][1] for n in ("a", "b") if n in results]
        codes = [results[n][0] for n in ("a", "b") if n in results]
        self.assertEqual(codes, [0, 0], "expected both runs to exit 0, found %r with %r" % (codes, [clip(o) for o in outs]))
        kinds = sorted("ran" if re.search(r"^ran normal", o, re.M) else "reused" if re.search(r"^reused normal", o, re.M) else "?"
                       for o in outs)
        self.assertEqual(kinds, ["ran", "reused"], "expected one `ran` and one `reused`, found %r" % kinds)
        self.assertEqual(len(first_turns(self.calls())), 1, "expected one skill run, found %d" % len(first_turns(self.calls())))


class BreakRuns(Task1):
    """Rule: `run --break <name>` saves under <evidence folder>/breaks/<name>/, never over the shared Saved Result."""

    def test_a_break_run_is_saved_apart_and_leaves_the_saved_result_and_its_history_alone(self):
        code, out, err = self.run_kind("normal")
        self.expect_exit(code, 0, out, err, "the shared run")
        shared = self.run_json()
        listing = sorted(os.listdir(self.saved("normal")))
        self.script(turns=[{"text": "Broken: the blue kettle."}])
        code, out, err = self.run_kind("normal", "--break", "nn9")
        self.expect_exit(code, 0, out, err, "`run --break nn9`")
        brk = os.path.join(self.evidence_root, "breaks", "nn9", "echo-back", "normal")
        self.assertTrue(os.path.isfile(os.path.join(brk, "conversation.md")), "expected the break run under breaks/nn9/echo-back/normal/")
        self.assertIn("Broken: the blue kettle.", open(os.path.join(brk, "conversation.md")).read())
        self.assertEqual(self.run_json(), shared, "expected the shared Saved Result untouched by the break run")
        self.assertEqual(sorted(os.listdir(self.saved("normal"))), listing, "expected no new file (no history) next to the shared result")


class TokenNeverWritten(Task1):
    """Non-negotiable 8, the stub half: the token's value is in no file of the test home (before deletion), the stack
    copy, the sample copy or its git history, the Saved Results, transcripts, or the tool's output."""

    def test_the_token_is_never_written_down(self):
        self.script(turns=[{"text": "Which shelf?", "tools": [{"name": "Bash", "input": {"command": "env"}}]},
                           {"text": "The blue kettle is on the left shelf."}],
                    standin=["Left.", "[done]"])
        code, out, err = self.run_kind("normal")
        calls = self.save_calls()
        self.expect_exit(code, 0, out, err, "a run with a token")
        code2, out2, err2 = self.run_kind("normal", "--break", "token")
        self.script(turns=[{"text": "partial", "exit": 137}])
        self.edit(SKILL_FOLDERS + "/echo-back/normal/case.md", append="\n")
        self.run_kind("normal")
        calls = self.save_calls()
        found = []
        for call in calls:
            for place, hits in (call.get("needle_hits") or {}).items():
                if "0" in hits:
                    found.append("%s call: %s %r" % (call["kind"], place, hits["0"][:3]))
        for path, data in self.all_text_under(self.evidence_root):
            if self.token.encode() in data:
                found.append(path)
        for cmd, c, o, e in self.outputs:
            if self.token in (o or "") + (e or ""):
                found.append("the tool's output")
        inspected = [c for c in calls if c["kind"] in ("turn", "standin", "doctor")]
        self.assertTrue(inspected, "expected calls whose folders were searched")
        self.assertEqual(found, [], "expected the token's value nowhere, found it in: %r" % found)


class StandardLibraryOnly(Plan37Check):
    """Rule: `skill-runs` uses the Python standard library only, and runs on Python 3.9."""
    GROUP = "task-1"

    def test_skill_runs_imports_only_the_standard_library_and_compiles_on_python_3_9(self):
        tool = os.path.join(ROOT, TOOL)
        if not os.path.isfile(tool):
            self.fail("expected %s to exist, found no file" % TOOL)
        probe = ("import ast,sys,importlib.util as u\n"
                 "tree=ast.parse(open(sys.argv[1],encoding='utf-8').read())\n"
                 "names=set()\n"
                 "for n in ast.walk(tree):\n"
                 "  if isinstance(n,ast.Import): names|={a.name.split('.')[0] for a in n.names}\n"
                 "  elif isinstance(n,ast.ImportFrom) and n.level==0 and n.module: names.add(n.module.split('.')[0])\n"
                 "bad=[m for m in sorted(names) if u.find_spec(m) is None]\n"
                 "print('imports',sorted(names)); print('not in the standard library',bad); sys.exit(1 if bad else 0)\n")
        py39 = shutil.which("python3.9") or sys.executable
        proc = subprocess.run([py39, "-I", "-S", "-c", probe, tool], capture_output=True, text=True)
        self.save("imports.txt", proc.stdout + proc.stderr)
        self.assertEqual(proc.returncode, 0, "expected only standard-library imports (checked with -I -S, no site-packages), "
                                             "found: %s" % clip(proc.stdout + proc.stderr))
        comp = subprocess.run([py39, "-c", "import sys;compile(open(sys.argv[1],encoding='utf-8').read(),sys.argv[1],'exec')", tool],
                              capture_output=True, text=True)
        version = subprocess.run([py39, "--version"], capture_output=True, text=True).stdout.strip()
        self.assertEqual(comp.returncode, 0, "expected skill-runs to compile on %s, found: %s" % (version, clip(comp.stderr)))


# ---------------------------------------------------------------- live smoke runs (need a login token)

REAL_CLAUDE = os.path.expanduser("~/.claude")
SESSION_WRITTEN = ("projects", "todos", "shell-snapshots", "statsig", "logs", "debug", "ide", "session-env",
                   "file-history", "history.jsonl", "plugins/marketplaces", "telemetry", "cache", ".DS_Store",
                   # Claude Code's own state, written by any session running on this machine (not the user's setup):
                   # session registry and keys, ~/.claude.json backups, housekeeping stamps, the daemon, background
                   # jobs, and the plugin directory's caches and sync state. skills/, agents/, hooks/, rules/,
                   # settings*.json, CLAUDE.md and installed plugins are still hashed.
                   "sessions", "backups", ".last-cleanup", ".last-update-result.json", "daemon", "daemon.log", "jobs",
                   "plugins/known_marketplaces.json", "plugins/store", "plugins/synced", "plugins/.last_inuse_sweep",
                   "plugins/plugin-directory-cache-v2.json")


def setup_fingerprint():
    """Non-negotiable 1: a hash of every file in ~/.claude, this project's checkout and its sibling folders (path,
    size and modification time of each, so any write shows). Left out: what the Claude sessions running these Checks
    write on their own (SESSION_WRITTEN inside ~/.claude), the shared Evidence folder (where Saved Results go by
    design), and the project's worktrees (other builds)."""
    digest = hashlib.sha256()
    counted = 0
    checkout = main_checkout()
    tops = [REAL_CLAUDE] + [os.path.join(os.path.dirname(checkout), n) for n in sorted(os.listdir(os.path.dirname(checkout)))]
    skip = {os.path.join(REAL_CLAUDE, s) for s in SESSION_WRITTEN} | {
        os.path.join(checkout, "test", "evidence"), os.path.join(checkout, ".claude", "worktrees"),
        os.path.join(checkout, ".cross-worktrees"), os.path.join(checkout, ".git")}
    for top in tops:
        if os.path.isfile(top):
            st = os.lstat(top)
            digest.update(("%s\t%d\t%d\n" % (top, st.st_size, st.st_mtime_ns)).encode())
            counted += 1
            continue
        for base, dirs, files in os.walk(top):
            dirs[:] = sorted(d for d in dirs if os.path.join(base, d) not in skip)
            for name in sorted(files):
                full = os.path.join(base, name)
                if full in skip:
                    continue
                try:
                    st = os.lstat(full)
                except OSError:
                    continue
                digest.update(("%s\t%d\t%d\n" % (full, st.st_size, st.st_mtime_ns)).encode())
                counted += 1
    return digest.hexdigest(), counted


class LiveSmokeRuns(Plan37Check):
    """The two live smoke runs of /echo-back, with a `reused` call between them (Task 37.1 Final Verification),
    Non-negotiable 1 around each, and Non-negotiable 8 over what they left. Needs CLAUDE_CODE_OAUTH_TOKEN."""
    GROUP = "task-1"

    def test_live_smoke_runs_write_reuse_and_rerun_without_touching_the_real_setup(self):
        tool = os.path.join(ROOT, TOOL)
        if not os.path.isfile(tool):
            self.fail("expected %s to exist, found no file" % TOOL)
        work = tempfile.mkdtemp(prefix="cross-check-plan-37-live-")
        self.addCleanup(shutil.rmtree, work, True)
        evidence = os.path.join(work, "evidence")
        copy = os.path.join(work, "proj")
        subprocess.run(["git", "worktree", "add", "-q", "--detach", copy], cwd=ROOT, check=True, capture_output=True)
        self.addCleanup(subprocess.run, ["git", "worktree", "remove", "--force", copy], cwd=ROOT, capture_output=True)
        folder = os.path.join(copy, SKILL_FOLDERS, "echo-back")
        shutil.copytree(os.path.join(FIX, "skill-runs", "echo-back"), folder)
        env = live_env(evidence=evidence)
        log = []

        def run(*args):
            before = setup_fingerprint()
            proc = subprocess.run([os.path.join(copy, TOOL)] + list(args), cwd=copy, env=env, capture_output=True, text=True,
                                  timeout=60 * 30)
            after = setup_fingerprint()
            log.append("$ skill-runs %s\n%s%s\nexit %d\nsetup before %s (%d files), after %s (%d files)\n"
                       % (" ".join(args), proc.stdout, proc.stderr, proc.returncode, before[0], before[1], after[0], after[1]))
            self.save("live-runs.txt", "\n".join(log))
            self.assertEqual(before[0], after[0], "expected ~/.claude, the checkout and its siblings unchanged by `skill-runs %s`, "
                                                  "found the hash changed (%d files before, %d after)" % (" ".join(args), before[1], after[1]))
            return proc

        first = run("run", folder, "--kind", "normal")
        self.assertEqual(first.returncode, 0, "expected the first live smoke run to finish, found exit %d: %s"
                         % (first.returncode, clip(first.stdout + first.stderr)))
        self.assertRegex(first.stdout, r"(?m)^ran normal in .+ · \d+ turns? · saved fingerprint [0-9a-f]{12}")
        saved = os.path.join(evidence, "skill-runs", "echo-back", "normal")
        conversation = open(os.path.join(saved, "conversation.md"), encoding="utf-8").read()
        self.save("conversation-1.md", conversation)
        self.assertIn(REQUEST, conversation, "expected the request in conversation.md")
        self.assertIn("The blue kettle is on the left shelf.", conversation.replace(REQUEST, ""), "expected the skill's reply in conversation.md")
        short = re.search(r"saved fingerprint ([0-9a-f]{12})", first.stdout).group(1)
        reused = run("run", folder, "--kind", "normal")
        self.assertRegex(reused.stdout, r"(?m)^reused normal · fingerprint %s still matches \(0 runs\)$" % short,
                         "expected the third call to say reused")
        rel = SAMPLE + "/.claude/skills/echo-back/SKILL.md"
        with open(os.path.join(copy, rel), "a", encoding="utf-8") as handle:
            handle.write("* Keep the user's punctuation.\n")
        second = run("run", folder, "--kind", "normal")
        self.assertEqual(second.returncode, 0, "expected the second live smoke run to finish, found %s" % clip(second.stdout + second.stderr))
        self.assertRegex(second.stdout, r"(?m)^ran normal in .+ · %s.* changed since %s" % (re.escape(rel), short),
                         "expected the second run to name the changed SKILL.md")
        token = os.environ.get("CLAUDE_CODE_OAUTH_TOKEN") or os.environ.get("ANTHROPIC_API_KEY")
        if token:
            leaked = []
            for base, _, files in os.walk(evidence):
                for name in files:
                    if token.encode() in open(os.path.join(base, name), "rb").read():
                        leaked.append(os.path.join(base, name))
            self.assertEqual(leaked, [], "expected the token's value in no Saved Result or transcript, found it in %r" % leaked)
            self.assertNotIn(token, "\n".join(log), "expected the token's value in no output of the tool")


if __name__ == "__main__":
    unittest.main()
