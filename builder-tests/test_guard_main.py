import json
import os
import subprocess
import sys

import pytest

HOOK = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "agents", "hooks", "guard-main.py")
AGENTS = ("cross-execute-chef", "cross-execute-sub-chef", "cross-runner-chef")
REASON = "Only the user merges into main (ADR 0039). Task PRs are merged by moving the Plan Branch, never with gh pr merge."


def git(folder, *args):
    subprocess.run(["git", "-C", str(folder), *args], check=True, capture_output=True, text=True)


@pytest.fixture
def repo(tmp_path):
    origin = tmp_path / "origin.git"
    subprocess.run(["git", "init", "--bare", "-b", "trunk", str(origin)], check=True, capture_output=True)
    work = tmp_path / "work"
    subprocess.run(["git", "clone", str(origin), str(work)], check=True, capture_output=True)
    git(work, "-c", "user.email=a@b", "-c", "user.name=a", "commit", "--allow-empty", "-m", "first")
    git(work, "push", "origin", "trunk")
    git(work, "remote", "set-head", "origin", "trunk")
    git(work, "switch", "-c", "cross/plan-7")
    return work


def run(command, cwd, agent="cross-execute-sub-chef", tool="Bash"):
    data = {"tool_name": tool, "tool_input": {"command": command}, "cwd": str(cwd), "agent_type": agent}
    return subprocess.run([sys.executable, HOOK, agent], input=json.dumps(data), capture_output=True, text=True)


REFUSED = [
    "gh pr merge 44 --merge",
    "gh pr merge --squash 44",
    "gh -R o/r pr merge 44",
    "gh api -X PUT repos/o/r/pulls/44/merge",
    "gh api --method PUT /repos/o/r/pulls/44/merge",
    "git push origin main",
    "git push origin master",
    "git push origin HEAD:main",
    "git push origin cross/plan-7:refs/heads/main",
    "git push origin +cross/plan-7:main",
    "git push origin :main",
    "git push --delete origin main",
    "git push origin --delete main",
    "git push -d origin master",
    "git push origin trunk",
    "git push --all origin",
    "git push --mirror origin",
    "git push origin 'refs/heads/*:refs/heads/*'",
    "cd /tmp && git push origin main",
    "env FOO=1 git push origin main",
    "bash -c 'gh pr merge 44'",
    "sh -c \"git push origin HEAD:main\"",
    "eval gh pr merge 44",
    "echo hi; gh pr merge 44 --merge",
    "echo $(gh pr merge 44)",
    "git -c core.x=1 push origin main",
    "gh api graphql -f query='mutation { mergePullRequest(input: {pullRequestId: \"x\"}) { clientMutationId } }'",
    "gh api -X POST repos/o/r/merges -f base=main -f head=cross/plan-7",
    "gh api -X PATCH repos/o/r/git/refs/heads/main -f sha=abc",
]

ALLOWED = [
    "git push -u origin cross/plan-7-task-2",
    "git -C .cross-worktrees/cross-plan-7 push origin cross/plan-7",
    "git push origin --delete cross/plan-7-task-2",
    "git push origin cross/plan-7",
    "git push origin main:cross/plan-7",
    "gh pr create --base main --head cross/plan-7 --title x --body-file pr.md",
    "gh pr ready 43 --undo",
    "gh pr edit 43 --base cross/plan-7",
    "gh pr view 44 --json state,headRefOid",
    "gh api repos/o/r/pulls/44",
    "gh api repos/o/r/git/refs/heads/main",
    "git merge --ff-only cross/plan-7-task-2",
    "git status",
    "echo 'gh pr merge 44'",
    "git commit -m 'never gh pr merge'",
    "git push",
    "git push origin",
    "git push -u origin HEAD",
    "echo \"unterminated",
]


@pytest.mark.parametrize("agent", AGENTS)
@pytest.mark.parametrize("command", REFUSED)
def test_refused(repo, agent, command):
    result = run(command, repo, agent)
    assert result.returncode == 2, command
    assert REASON in result.stderr


@pytest.mark.parametrize("agent", AGENTS)
@pytest.mark.parametrize("command", ALLOWED)
def test_allowed(repo, agent, command):
    result = run(command, repo, agent)
    assert result.returncode == 0, (command, result.stderr)


@pytest.mark.parametrize("command", ["git push", "git push origin", "git push -u origin HEAD", "git push origin @"])
def test_push_with_no_destination_on_main_is_refused(repo, command):
    git(repo, "switch", "-c", "main")
    result = run(command, repo)
    assert result.returncode == 2
    assert REASON in result.stderr


def test_push_with_no_destination_on_origin_head_branch_is_refused(repo):
    git(repo, "switch", "trunk")
    result = run("git push", repo)
    assert result.returncode == 2
    assert REASON in result.stderr


def test_git_dash_c_follows_the_folder(repo, tmp_path):
    git(repo, "switch", "-c", "main")
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    for command in (f"git -C {repo} push", f"cd {repo} && git push"):
        result = run(command, elsewhere)
        assert result.returncode == 2, command
        assert REASON in result.stderr, command


def test_other_tools_are_allowed(repo):
    assert run("gh pr merge 44", repo, tool="Read").returncode == 0


def test_bad_input_is_allowed(repo):
    result = subprocess.run([sys.executable, HOOK, "cross-execute-chef"], input="not json", capture_output=True, text=True)
    assert result.returncode == 0
