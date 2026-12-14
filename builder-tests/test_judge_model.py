import hashlib
import importlib.machinery
import importlib.util
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(os.path.dirname(HERE), "tools", "judge-model")
JOBS = ("check-in", "old-problems", "check-review", "coverage", "task", "final")
INDEX = "test/break-collection/judges/proofs.md"
PROOF = "plan/plan-59/catch-proof.md"
SOURCES = {
    "agents/cross-judge-chef/AGENT.md": "the judge's instructions\n",
    "skills/cross-execute/playbooks/handle-verification.md": "verification playbook\n",
    "skills/cross-execute/playbooks/old-problems.md": "old problems playbook\n",
    "skills/cross-execute/playbooks/handle-task.md": "task playbook\n",
    "skills/cross-verification/SKILL.md": "coverage playbook\n",
}


def load_tool():
    loader = importlib.machinery.SourceFileLoader("judge_model", TOOL)
    spec = importlib.util.spec_from_loader("judge_model", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


judge_model = load_tool()


def sha(root, rel):
    return hashlib.sha256((root / rel).read_bytes()).hexdigest()


def section(root, job, result="sonnet high"):
    return "## Judge Job: %s\n\n| Break | Opus | Sonnet |\n|---|---|---|\n| a | 3/3 | 3/3 |\n\n- judge file sha256: %s\n- briefing playbook sha256: %s\n- result: %s\n" % (
        job, sha(root, judge_model.JUDGE_FILE), sha(root, judge_model.PLAYBOOKS[job]), result)


@pytest.fixture
def root(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    for rel, text in SOURCES.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text)
    return tmp_path


def prove(root, *jobs, result="sonnet high", plan=59):
    proof = "plan/plan-%d/catch-proof.md" % plan
    (root / proof).parent.mkdir(parents=True, exist_ok=True)
    (root / proof).write_text("# Catch Proof\n\n" + "\n".join(section(root, j, result) for j in jobs))
    (root / INDEX).parent.mkdir(parents=True, exist_ok=True)
    (root / INDEX).write_text("# Proofs\n\n- %s\n" % proof)


def ask(root, job):
    done = subprocess.run([sys.executable, TOOL, job, "--root", str(root)], capture_output=True, text=True, timeout=30)
    return done.returncode, done.stdout.strip(), done.stderr.strip()


@pytest.mark.parametrize("job", JOBS)
def test_with_no_proof_index_every_job_prints_opus_and_why(root, job):
    assert ask(root, job) == (0, "opus medium · no Catch Proof", "")


def test_a_proof_for_other_jobs_leaves_this_one_on_opus(root):
    prove(root, "coverage")
    assert ask(root, "task")[1] == "opus medium · no Catch Proof"


@pytest.mark.parametrize("job", JOBS)
def test_a_current_proof_saying_sonnet_high_prints_sonnet_high_alone(root, job):
    prove(root, job)
    assert ask(root, job) == (0, "sonnet high", "")


@pytest.mark.parametrize("rel", ["agents/cross-judge-chef/AGENT.md", "skills/cross-verification/SKILL.md"])
def test_one_byte_added_to_a_hashed_file_makes_the_proof_stale(root, rel):
    prove(root, "coverage")
    with open(root / rel, "ab") as handle:
        handle.write(b" ")
    assert ask(root, "coverage") == (0, "opus medium · proof stale: judge instructions changed", "")


def test_a_changed_playbook_of_another_job_leaves_this_job_proven(root):
    prove(root, "coverage")
    with open(root / "skills/cross-execute/playbooks/old-problems.md", "ab") as handle:
        handle.write(b" ")
    assert ask(root, "coverage")[1] == "sonnet high"


def test_an_open_miss_file_forces_opus(root):
    prove(root, "task")
    misses = root / ".git" / "cross" / "judge-misses"
    misses.mkdir(parents=True)
    (misses / "task.md").write_text("miss\n")
    assert ask(root, "task")[1] == "opus medium · open Judge Miss"
    assert ask(root, "final")[1] == "opus medium · no Catch Proof"


def test_a_proof_that_failed_prints_its_own_reason(root):
    prove(root, "final", result="opus medium · missed the fooled boards Check 2/3")
    assert ask(root, "final")[1] == "opus medium · missed the fooled boards Check 2/3"


def test_the_newest_section_wins(root):
    prove(root, "task", result="opus medium · saved 10%")
    (root / "plan/plan-60").mkdir()
    (root / "plan/plan-60/catch-proof.md").write_text(section(root, "task"))
    (root / INDEX).write_text("- plan/plan-59/catch-proof.md\n- plan/plan-60/catch-proof.md\n")
    assert ask(root, "task")[1] == "sonnet high"
    (root / "plan/plan-60/catch-proof.md").write_text(section(root, "task", "opus medium · saved 5%"))
    assert ask(root, "task")[1] == "opus medium · saved 5%"


@pytest.mark.parametrize("damage", [
    lambda root, text: text.replace("- result: sonnet high", "- result: sonnet maybe"),
    lambda root, text: text.replace("- judge file sha256: ", "- judge file sha256: zz"),
    lambda root, text: text.replace("- result: sonnet high", "- result: sonnet high\n- result: sonnet high"),
    lambda root, text: "\n".join(l for l in text.splitlines() if "briefing playbook" not in l),
])
def test_a_proof_that_cannot_be_read_fails_closed(root, damage):
    prove(root, "coverage")
    path = root / PROOF
    path.write_text(damage(root, path.read_text()))
    code, out, _ = ask(root, "coverage")
    assert (code, out.startswith("opus medium · proof unreadable: ")) == (0, True)


def test_an_index_that_names_a_missing_proof_fails_closed(root):
    (root / INDEX).parent.mkdir(parents=True)
    (root / INDEX).write_text("- plan/plan-59/catch-proof.md\n")
    assert ask(root, "task")[1].startswith("opus medium · proof unreadable: ")


def test_an_index_line_that_is_not_a_proof_path_fails_closed(root):
    (root / INDEX).parent.mkdir(parents=True)
    (root / INDEX).write_text("plan 59 passed\n")
    assert ask(root, "task")[1].startswith("opus medium · proof unreadable: ")


def test_a_proof_with_no_git_to_read_misses_from_fails_closed(tmp_path):
    for rel, text in SOURCES.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text)
    prove(tmp_path, "task")
    env = dict(os.environ, GIT_CEILING_DIRECTORIES=str(tmp_path.parent))
    done = subprocess.run([sys.executable, TOOL, "task", "--root", str(tmp_path)], capture_output=True, text=True,
                          env=env, timeout=30)
    assert done.stdout.startswith("opus medium · proof unreadable: ")


def test_an_unknown_job_is_an_error_with_exit_2(root):
    code, out, err = ask(root, "hunt")
    assert (code, out) == (2, "")
    assert "unknown Judge Job" in err


@pytest.mark.parametrize("command", ["miss", "misses", "close"])
def test_the_miss_commands_are_stubs_for_task_59_4(root, command):
    code, out, err = ask(root, command)
    assert code != 0 and out == ""
    assert "not built yet: Task 59.4" in err

