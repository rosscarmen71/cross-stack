"""A helper worktree `<name>-h<k>` with no file list of its own uses the list of `<name>`."""
import json
import os
import subprocess
import sys

HOOK = os.path.join(os.path.dirname(__file__), "..", "agents", "hooks", "guard-verification-layer.py")


def run_hook(root, agent, tool, target):
    data = {"tool_name": tool, "tool_input": {"file_path": target}, "cwd": root}
    return subprocess.run(
        [sys.executable, HOOK, agent], input=json.dumps(data), capture_output=True, text=True,
        env={k: v for k, v in os.environ.items() if k != "CLAUDE_PROJECT_DIR"},
    )


def make_project(tmp_path, *, helper_list=None):
    scopes = tmp_path / "plan" / "plan-7" / "file-scopes"
    scopes.mkdir(parents=True)
    (scopes / "cross-plan-7-task-1.txt").write_text("reports/\nbuilder-tests/\n")
    if helper_list is not None:
        (scopes / "cross-plan-7-task-1-h1.txt").write_text(helper_list)
    (tmp_path / "plan" / "plan-7" / "verification-layer-paths.txt").write_text("test/\n")
    for name in ("cross-plan-7-task-1-h1", "cross-plan-7-task-1-hx", "scratch-cross-plan-7-task-1"):
        (tmp_path / ".cross-worktrees" / name).mkdir(parents=True)
    return str(tmp_path)


def target(root, worktree, rel):
    return os.path.join(root, ".cross-worktrees", worktree, rel)


def test_helper_worktree_allows_a_file_on_the_task_list(tmp_path):
    root = make_project(tmp_path)
    result = run_hook(root, "cross-runner-chef", "Edit", target(root, "cross-plan-7-task-1-h1", "reports/sales.py"))
    assert result.returncode == 0, result.stderr


def test_helper_worktree_refuses_a_file_off_the_task_list(tmp_path):
    root = make_project(tmp_path)
    result = run_hook(root, "cross-runner-chef", "Edit", target(root, "cross-plan-7-task-1-h1", "billing/tax.py"))
    assert result.returncode == 2
    assert "file list" in result.stderr


def test_helper_worktree_with_its_own_list_keeps_it(tmp_path):
    root = make_project(tmp_path, helper_list="billing/\n")
    allowed = run_hook(root, "cross-runner-chef", "Edit", target(root, "cross-plan-7-task-1-h1", "billing/tax.py"))
    refused = run_hook(root, "cross-runner-chef", "Edit", target(root, "cross-plan-7-task-1-h1", "reports/sales.py"))
    assert allowed.returncode == 0, allowed.stderr
    assert refused.returncode == 2


def test_guard_a_name_not_ending_in_h_and_a_number_stays_unlimited(tmp_path):
    root = make_project(tmp_path)
    for worktree in ("cross-plan-7-task-1-hx", "scratch-cross-plan-7-task-1"):
        result = run_hook(root, "cross-runner-chef", "Edit", target(root, worktree, "billing/tax.py"))
        assert result.returncode == 0, result.stderr
