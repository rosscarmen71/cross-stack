import importlib.machinery
import importlib.util
import json
import os
import shlex
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
TOOL = os.path.join(REPO, "skills", "cross-verification", "tools", "judge-catch-proof")
JUDGE_MODEL = os.path.join(REPO, "tools", "judge-model")
PLAYBOOKS = {
    "agents/cross-judge-chef/AGENT.md": "---\nname: cross-judge-chef\n---\nthe judge's instructions\n",
    "skills/cross-execute/playbooks/handle-verification.md": "verification playbook\n",
    "skills/cross-execute/playbooks/old-problems.md": "old problems playbook\n",
    "skills/cross-execute/playbooks/handle-task.md": "task playbook\n",
    "skills/cross-verification/SKILL.md": "coverage playbook\n",
}
FAKE_RUNNER = '''
import json, os, subprocess, sys
model, effort, folder, name = sys.argv[1:5]
plan_path = os.environ["FAKE_PLAN"]
plan = json.load(open(plan_path))
counts_path = plan_path + ".counts"
counts = json.load(open(counts_path)) if os.path.exists(counts_path) else {}
key = model + "|" + name
n = counts.get(key, 0)
counts[key] = n + 1
json.dump(counts, open(counts_path, "w"))
run = subprocess.run(["git", "-C", folder, "rev-list", "--all"], capture_output=True, text=True).stdout.split()
seen = {"commits": len(run), "original": subprocess.run(["git", "-C", folder, "cat-file", "-e", plan["original"]],
        capture_output=True).returncode == 0, "alternates": os.path.exists(os.path.join(folder, ".git", "objects", "info", "alternates")),
        "effort": effort, "brief": sys.stdin.read()}
json.dump(seen, open(plan_path + ".seen", "w"))
caught = plan["verdicts"][model][name][n]
check = plan["checks"][name]
line = "- **Failures:** %s · requirement · Task 1 · `problem` · fails" if caught else "- **Checks:** %s · Target · pass"
print(json.dumps({"result": line % check, "total_cost_usd": plan["cost"][model]}))
'''


def load_tool(path, name):
    loader = importlib.machinery.SourceFileLoader(name, path)
    spec = importlib.util.spec_from_loader(name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


proof_tool = load_tool(TOOL, "judge_catch_proof")
judge_model = load_tool(JUDGE_MODEL, "judge_model")


def git(folder, *args):
    return subprocess.run(["git", "-C", str(folder), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                          capture_output=True, text=True, check=True).stdout.strip()


class World:
    def __init__(self, tmp_path, slugs):
        self.tmp = tmp_path
        self.root = tmp_path / "root"
        for rel, text in PLAYBOOKS.items():
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.root / rel).write_text(text)
        (self.root / "test/break-collection/judges").mkdir(parents=True)
        (self.root / "test/break-collection/judges/proofs.md").write_text("- plan/plan-59/catch-proof.md\n")
        git(tmp_path, "init", "-q", str(self.root))
        self.project = tmp_path / "project"
        git(tmp_path, "init", "-q", str(self.project))
        tests = "".join("def test_%s():\n    pass\n" % s.replace("-", "_") for s in slugs)
        (self.project / "test_a.py").write_text(tests)
        git(self.project, "add", "-A")
        git(self.project, "commit", "-q", "-m", "first")
        (self.project / "note.txt").write_text("the fix\n")
        git(self.project, "add", "-A")
        git(self.project, "commit", "-q", "-m", "the fix")
        self.fix = git(self.project, "rev-parse", "HEAD")
        self.collection = tmp_path / "collection"
        self.checks = {}
        for slug in slugs:
            folder = self.collection / "task" / slug
            folder.mkdir(parents=True)
            check = "test_a.py::test_%s" % slug.replace("-", "_")
            self.checks["task/" + slug] = check
            (folder / "break.json").write_text(json.dumps({
                "title": slug, "project": "Evonics_Gym", "source": "planted", "past": False, "base": self.fix,
                "put_back": "revert " + self.fix, "baseline": "base",
                "expect": {"kind": "check", "id": check, "as": "failing", "says": []}, "rules": [],
                "brief": "Judge {folder} at {commit}, Baseline {baseline}.",
            }))
        (self.tmp / "runner.py").write_text(FAKE_RUNNER)
        self.plan_path = tmp_path / "plan.json"
        self.state = tmp_path / "state.json"
        self.out = self.root / "plan/plan-59/catch-proof.md"

    def set(self, verdicts, cost=None):
        self.plan_path.write_text(json.dumps({
            "original": self.fix, "checks": self.checks, "cost": cost or {"opus": 1.0, "sonnet": 0.5},
            "verdicts": {m: {"task/" + s: v for s, v in per.items()} for m, per in verdicts.items()}}))

    def run(self, *extra, capsys):
        os.environ["FAKE_PLAN"] = str(self.plan_path)
        argv = ["task", "--root", str(self.root), "--repo", str(self.project), "--collection", str(self.collection),
                "--state", str(self.state), "--runner", shlex.join([sys.executable, str(self.tmp / "runner.py")]), *extra]
        code = proof_tool.main(argv)
        out = capsys.readouterr()
        assert code in (0, 3), out.err
        return code, out

    def counts(self):
        path = str(self.plan_path) + ".counts"
        return json.load(open(path)) if os.path.exists(path) else {}

    def section(self):
        return self.out.read_text()

    def model(self, job="task"):
        return judge_model.choose(str(self.root), job)


ALL = [True] * 5
NONE = [False] * 5


def both(opus, sonnet, slug="a"):
    return {"opus": {slug: opus}, "sonnet": {slug: sonnet}}


def test_each_break_runs_3_times_per_model_and_5_when_the_six_runs_disagree(tmp_path, capsys):
    world = World(tmp_path, ["a", "b"])
    world.set({"opus": {"a": [True] * 5, "b": [True, True, False, True, False]},
               "sonnet": {"a": [True] * 5, "b": [True, True, True, False, True]}})
    assert world.run(capsys=capsys)[0] == 0
    assert world.counts() == {"opus|task/a": 3, "sonnet|task/a": 3, "opus|task/b": 5, "sonnet|task/b": 5}


def test_44_percent_cheaper_with_every_break_caught_as_often_gives_sonnet_high(tmp_path, capsys):
    world = World(tmp_path, ["a"])
    world.set(both([True] * 5, [True] * 5), cost={"opus": 1.31, "sonnet": 0.74})
    assert world.run(capsys=capsys)[0] == 0
    assert "Cost per answer: Opus $1.31 · Sonnet $0.74 (44% less)" in world.section()
    assert "- result: sonnet high" in world.section()
    assert world.model() == "sonnet high"


def test_15_percent_cheaper_stays_on_opus_with_the_percentage(tmp_path, capsys):
    world = World(tmp_path, ["a"])
    world.set(both([True] * 5, [True] * 5), cost={"opus": 1.00, "sonnet": 0.85})
    world.run(capsys=capsys)
    assert world.model() == "opus medium · not 25% cheaper (15%)"


def test_a_break_opus_never_catches_is_not_counted_and_decides_nothing(tmp_path, capsys):
    world = World(tmp_path, ["a", "b"])
    world.set({"opus": {"a": [True] * 5, "b": [False] * 5}, "sonnet": {"a": [True] * 5, "b": [False] * 5}},
              cost={"opus": 1.0, "sonnet": 0.5})
    world.run(capsys=capsys)
    row = [line for line in world.section().splitlines() if "task/b" in line][0]
    assert "0/3 | 0/3" in row and "not counted: Opus never caught it" in row
    assert world.model() == "sonnet high"


def test_fooled_boards_at_3_of_5_each_counts_as_at_least_as_often(tmp_path, capsys):
    world = World(tmp_path, ["fooled-boards"])
    world.set(both([True, True, False, False, True], [False, True, True, True, False], "fooled-boards"))
    world.run(capsys=capsys)
    row = [line for line in world.section().splitlines() if "task/fooled-boards" in line][0]
    assert "| 3/5 | 3/5 |" in row and "✓ at least as often" in row
    assert world.model() == "sonnet high"


def test_a_break_sonnet_catches_less_often_keeps_the_job_on_opus_naming_it(tmp_path, capsys):
    world = World(tmp_path, ["a", "b"])
    world.set({"opus": {"a": [True] * 5, "b": [True] * 5}, "sonnet": {"a": [True] * 5, "b": [True, True, False, False, True]}},
              cost={"opus": 1.0, "sonnet": 0.2})
    world.run(capsys=capsys)
    assert world.model() == "opus medium · missed task/b"


def test_a_running_total_of_380_and_a_next_run_of_25_stops_and_asks_before_the_run(tmp_path, capsys):
    world = World(tmp_path, ["a"])
    world.set(both([True] * 5, [True] * 5))
    world.state.write_text(json.dumps({"total": 380.0}))
    code, out = world.run("--estimate", "25", capsys=capsys)
    assert code == 3
    assert world.counts() == {}
    for text in ("$380.00", "$25.00", "$400.00", "--limit", "--keep-opus"):
        assert text in out.err
    assert not world.out.exists()


def test_after_a_stop_keep_opus_writes_the_job_as_not_finished_and_costs_nothing(tmp_path, capsys):
    world = World(tmp_path, ["a"])
    world.set(both([True] * 5, [True] * 5))
    world.state.write_text(json.dumps({"total": 380.0}))
    world.run("--estimate", "25", capsys=capsys)
    assert world.run("--keep-opus", capsys=capsys)[0] == 0
    assert world.counts() == {}
    assert world.model().startswith("opus medium · Catch Proof not finished")
    assert "Running total of all proof runs: $380.00 (limit $400)" in world.section()


def test_going_on_with_a_new_limit_runs_and_adds_every_cost_to_the_total(tmp_path, capsys):
    world = World(tmp_path, ["a"])
    world.set(both([True] * 5, [True] * 5), cost={"opus": 1.0, "sonnet": 0.5})
    world.state.write_text(json.dumps({"total": 380.0}))
    assert world.run("--estimate", "25", capsys=capsys)[0] == 3
    assert world.run("--limit", "600", capsys=capsys)[0] == 0
    assert json.loads(world.state.read_text())["total"] == pytest.approx(384.5)
    assert "Running total of all proof runs: $384.50 (limit $600)" in world.section()


def test_a_stopped_proof_does_not_run_again_what_it_already_ran(tmp_path, capsys):
    world = World(tmp_path, ["a", "b"])
    world.set({"opus": {"a": [True] * 5, "b": [True] * 5}, "sonnet": {"a": [True] * 5, "b": [True] * 5}},
              cost={"opus": 1.0, "sonnet": 0.5})
    world.state.write_text(json.dumps({"total": 396.0}))
    assert world.run("--estimate", "1", capsys=capsys)[0] == 3
    first = dict(world.counts())
    assert world.run("--limit", "500", "--estimate", "1", capsys=capsys)[0] == 0
    assert all(world.counts()[k] == 3 for k in first) and sum(first.values()) < 12


def test_the_judge_works_in_a_copy_with_no_history_of_the_project(tmp_path, capsys):
    world = World(tmp_path, ["a"])
    world.set(both([True] * 5, [True] * 5))
    world.run(capsys=capsys)
    seen = json.loads(open(str(world.plan_path) + ".seen").read())
    assert seen["commits"] == 2 and not seen["original"] and not seen["alternates"]
    assert "Judge " in seen["brief"] and world.fix not in seen["brief"]


def test_the_judge_files_the_break_put_back_and_the_project_is_unchanged(tmp_path, capsys):
    world = World(tmp_path, ["a"])
    world.set(both([True] * 5, [True] * 5))
    head = git(world.project, "rev-parse", "HEAD")
    world.run(capsys=capsys)
    assert git(world.project, "rev-parse", "HEAD") == head
    assert git(world.project, "status", "--porcelain") == ""


def test_the_section_holds_both_sha256s_and_the_source_and_costs_of_every_break(tmp_path, capsys):
    world = World(tmp_path, ["a"])
    world.set(both([True] * 5, [True] * 5), cost={"opus": 1.31, "sonnet": 0.74})
    world.run(capsys=capsys)
    text = world.section()
    for rel in ("agents/cross-judge-chef/AGENT.md", "skills/cross-execute/playbooks/handle-verification.md"):
        assert judge_model.sha256_of(str(world.root), rel) in text
    assert "| `task/a` `test_a.py::test_a` | planted | 3/3 | 3/3 | $1.31 | $0.74 |" in text


def test_a_changed_judge_file_puts_the_proved_job_back_on_opus(tmp_path, capsys):
    world = World(tmp_path, ["a"])
    world.set(both([True] * 5, [True] * 5), cost={"opus": 1.31, "sonnet": 0.74})
    world.run(capsys=capsys)
    (world.root / "agents/cross-judge-chef/AGENT.md").write_text("changed\n")
    assert world.model() == "opus medium · proof stale: judge instructions changed"


def test_cost_is_priced_with_the_meter_table_from_the_token_counts():
    data = {"modelUsage": {"claude-opus-5-5": {"inputTokens": 1_000_000, "outputTokens": 100_000}}, "total_cost_usd": 99}
    assert proof_tool.cost_of(data, "opus") == pytest.approx(6.0)
    assert proof_tool.cost_of({"total_cost_usd": 0.74}, "sonnet") == pytest.approx(0.74)


@pytest.mark.parametrize("verdict,caught", [
    ("- **Checks:** a.py::test_x · Target · pass", False),
    ("- **Checks:** a.py::test_x · Target · fail", True),
    ("- **Failures:**\n  - a.py::test_x · requirement · `problem`\n    - cause: x", True),
    ("- **Checks:**\n  - a.py::test_other · Target · fail\n  - a.py::test_x · Target · pass", False),
    ("- **Checks:** test_weak_x · pass", False),
])
def test_a_verdict_catches_only_when_it_names_the_break_as_not_passing(verdict, caught):
    expect = {"kind": "check", "id": "a.py::test_x", "as": "failing", "says": []}
    if "weak" in verdict:
        expect["id"] = "a.py::test_weak_x"
    assert proof_tool.names_as_not_passing(verdict, expect) is caught


def test_a_verdict_must_hold_every_word_the_break_says():
    expect = {"kind": "check", "id": "a.py::test_x", "as": "failing", "says": ["fooled Check"]}
    assert not proof_tool.names_as_not_passing("- a.py::test_x · problem", expect)
    assert proof_tool.names_as_not_passing("- a.py::test_x · problem · fooled Check", expect)


def test_without_a_runner_the_judge_is_claude_p_on_the_model_and_effort_with_the_judge_instructions(tmp_path, monkeypatch):
    world = World(tmp_path, ["a"])
    started = []

    def fake_call(cmd, cwd, stdin=None):
        started.append((cmd, cwd, stdin))
        return 0, json.dumps({"result": "x", "total_cost_usd": 1}), False

    monkeypatch.setattr(proof_tool, "call", fake_call)
    proof_tool.run_judge(None, world.root, "sonnet", "high", tmp_path, "task/a", "the brief")
    cmd, cwd, stdin = started[0]
    assert cmd[:2] == ["claude", "-p"] and cmd[2] == "the brief" and stdin is None and cwd == tmp_path
    assert cmd[cmd.index("--model") + 1] == "sonnet" and cmd[cmd.index("--effort") + 1] == "high"
    assert cmd[cmd.index("--append-system-prompt") + 1] == "the judge's instructions"


def test_a_job_whose_every_break_is_not_counted_proves_nothing(tmp_path, capsys):
    world = World(tmp_path, ["a"])
    world.set(both([False] * 5, [False] * 5), cost={"opus": 1.31, "sonnet": 0.74})
    world.run(capsys=capsys)
    assert world.model() == "opus medium · no break counted: Opus never caught any"


def test_a_proof_replaces_only_the_section_of_its_job_in_a_file_of_not_run_sections(tmp_path, capsys):
    world = World(tmp_path, ["a"])
    world.out.parent.mkdir(parents=True)
    world.out.write_text("# Catch Proof\n\nRunning total of all proof runs: $0.00 (limit $400)\n" + "".join(
        "\n## Judge Job: %s\n\n- result: opus medium · Catch Proof not run\n" % job for job in judge_model.PLAYBOOKS))
    world.set(both([True] * 5, [True] * 5), cost={"opus": 1.31, "sonnet": 0.74})
    world.run(capsys=capsys)
    assert world.model("task") == "sonnet high"
    assert world.model("final") == "opus medium · Catch Proof not run"
    text = world.section()
    assert text.count("Running total of all proof runs") == 1 and text.count("## Judge Job:") == 6
    assert text.index("## Judge Job: coverage") < text.index("## Judge Job: task") < text.index("## Judge Job: final")
