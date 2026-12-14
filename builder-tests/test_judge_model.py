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


def run(root, *args):
    done = subprocess.run([sys.executable, TOOL, *args, "--root", str(root)], capture_output=True, text=True, timeout=30)
    return done.returncode, done.stdout.strip(), done.stderr.strip()


def record(root, job="task", check="check_board_step", at="7a1c9e2"):
    return run(root, "miss", job, "--check", check, "--at", at)


def prove_with_break(root, job="task", check="check_board_step", result="sonnet high"):
    prove(root, job, result=result)
    path = root / PROOF
    path.write_text(path.read_text().replace("| a | 3/3 | 3/3 |", "| %s | 3/3 | 3/3 |" % check))
    return str(path)


def test_a_recorded_miss_prints_opus_with_the_missed_check_and_commit(root):
    prove(root, "task", "coverage")
    assert record(root) == (0, "recorded: task missed check_board_step at 7a1c9e2", "")
    assert ask(root, "task") == (0, "opus medium · missed check_board_step at 7a1c9e2", "")
    assert ask(root, "coverage")[1] == "sonnet high"
    assert (root / ".git/cross/judge-misses/task.md").read_text() == (
        "# Judge Miss: task\n\n- missed: check_board_step at 7a1c9e2\n")


def test_the_same_miss_twice_is_one_entry_and_another_check_adds_one(root):
    prove(root, "task")
    record(root)
    assert record(root)[1] == "already recorded: task missed check_board_step at 7a1c9e2"
    record(root, check="check_other", at="9b8d7e6")
    text = (root / ".git/cross/judge-misses/task.md").read_text()
    assert text.count("- missed: ") == 2 and text.count("check_board_step") == 1
    assert ask(root, "task")[1] == "opus medium · missed check_board_step at 7a1c9e2, check_other at 9b8d7e6"


def test_misses_lists_every_open_miss_and_says_so_when_there_is_none(root):
    assert run(root, "misses") == (0, "no open Judge Miss", "")
    record(root)
    record(root, job="coverage", check="check_weak", at="abcdef1")
    assert run(root, "misses")[1].splitlines() == [
        "coverage · missed check_weak at abcdef1", "task · missed check_board_step at 7a1c9e2"]


@pytest.mark.parametrize("args", [
    ["miss", "hunt", "--check", "c", "--at", "7a1c9e2"],
    ["miss", "task", "--check", "c", "--at", "not-a-commit"],
    ["miss", "task", "--at", "7a1c9e2"],
])
def test_a_miss_that_is_not_well_formed_is_refused_and_writes_nothing(root, args):
    code, out, _ = run(root, *args)
    assert code == 2 and out == ""
    assert not (root / ".git/cross/judge-misses").exists()


def test_close_with_a_proof_that_lacks_the_missed_break_is_refused_and_the_miss_stays(root):
    proof = prove_with_break(root, check="check_other")
    record(root)
    code, out, err = run(root, "close", "task", "--proof", proof)
    assert (code, out) == (1, "")
    assert "no break row naming check_board_step" in err
    assert ask(root, "task")[1] == "opus medium · missed check_board_step at 7a1c9e2"


def test_close_is_not_fooled_by_a_check_id_that_only_contains_the_missed_one(root):
    proof = prove_with_break(root, check="check_board_step_two")
    record(root)
    assert run(root, "close", "task", "--proof", proof)[0] == 1


@pytest.mark.parametrize("damage", [
    lambda root: prove_with_break(root, result="opus medium · saved 10%"),
    lambda root: (prove_with_break(root), (root / "agents/cross-judge-chef/AGENT.md").write_text("changed\n"))[0],
])
def test_close_is_refused_when_the_proof_does_not_pass_or_is_stale(root, damage):
    prove(root, "task")
    record(root)
    code, _, err = run(root, "close", "task", "--proof", damage(root))
    assert code == 1 and "judge-model close: refused, the miss stays open" in err
    assert ask(root, "task")[1].startswith("opus medium")
    assert (root / ".git/cross/judge-misses/task.md").exists()


def test_close_is_refused_for_a_proof_that_is_not_the_newest_of_the_job(root):
    prove_with_break(root)
    record(root)
    other = root / "other-proof.md"
    other.write_text((root / PROOF).read_text())
    assert run(root, "close", "task", "--proof", str(other))[0] == 1
    assert run(root, "close", "task", "--proof", str(root / "missing.md"))[0] == 1
    assert (root / ".git/cross/judge-misses/task.md").exists()


def test_close_with_a_passing_proof_that_names_the_break_closes_the_miss(root):
    proof = prove_with_break(root)
    record(root)
    assert ask(root, "task")[1].startswith("opus medium · missed")
    assert run(root, "close", "task", "--proof", proof) == (0, "closed: task is judged by its proof again", "")
    assert ask(root, "task") == (0, "sonnet high", "")
    assert run(root, "misses")[1] == "no open Judge Miss"
    assert run(root, "close", "task", "--proof", proof) == (0, "no open Judge Miss for task", "")
