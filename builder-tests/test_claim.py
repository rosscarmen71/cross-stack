import importlib.machinery
import importlib.util
import multiprocessing
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(os.path.dirname(HERE), "tools", "claim")
TRIES = 100


def load_claim():
    loader = importlib.machinery.SourceFileLoader("claim", TOOL)
    spec = importlib.util.spec_from_loader("claim", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


claim = load_claim()
FRESH = claim.parse_time("2026-12-13T10:00:00Z")


@pytest.fixture
def root(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    return claim.claims_dir(str(tmp_path))


def run_tool(project, *args, now="2026-12-13T10:00:00Z"):
    env = dict(os.environ, CLAIM_NOW=now)
    env.pop("CROSS_PLAN", None)
    done = subprocess.run([sys.executable, TOOL, *args], capture_output=True, text=True, cwd=str(project), env=env, timeout=30)
    return done.returncode, done.stdout.strip()


def at_once(root, job, plans, now):
    """Every plan calls take() at the same moment, in its own process; returns {plan: outcome}."""
    context = multiprocessing.get_context("fork")
    barrier = context.Barrier(len(plans))
    results = context.Queue()

    def attempt(plan):
        barrier.wait()
        outcome, _ = claim.take(root, job, plan, now)
        results.put((plan, outcome))

    workers = [context.Process(target=attempt, args=(plan,)) for plan in plans]
    for worker in workers:
        worker.start()
    got = dict(results.get(timeout=30) for _ in plans)
    for worker in workers:
        worker.join(timeout=30)
    return got


def test_two_processes_taking_at_once_give_exactly_one_winner_each_try(root):
    for attempt in range(TRIES):
        got = at_once(root, "move-checks-%d" % attempt, ["6", "7"], FRESH)
        assert sorted(got.values()) == [claim.OWNED, claim.WON], "try %d: %s" % (attempt, got)


def test_the_claim_folder_holds_the_winners_owner_md(root):
    assert claim.take(root, "move-checks", "6", FRESH)[0] == claim.WON
    text = open(os.path.join(root, "move-checks", "owner.md"), encoding="utf-8").read()
    assert "- plan: 6" in text and "- job: move-checks" in text
    assert "- run started: 2026-12-13T10:00:00Z" in text and "- last written: 2026-12-13T10:00:00Z" in text


def test_the_loser_is_told_who_owns_it_and_since_when(root, tmp_path):
    project = tmp_path
    assert run_tool(project, "take", "move-checks", "--plan", "6") == (0, "took move-checks")
    code, out = run_tool(project, "take", "move-checks", "--plan", "7")
    assert (code, out) == (1, "move-checks owned by plan 6 (since 2026-12-13T10:00:00Z), waiting for it to be proven")


def test_the_owner_taking_again_keeps_it_and_renews(root):
    claim.take(root, "move-checks", "6", FRESH)
    later = claim.parse_time("2026-12-13T11:00:00Z")
    assert claim.take(root, "move-checks", "6", later)[0] == claim.WON
    assert claim.read_owner(os.path.join(root, "move-checks"), "move-checks").last_written == "2026-12-13T11:00:00Z"


def test_a_claim_over_two_hours_old_and_unproven_is_taken_over_with_one_line(root, tmp_path):
    assert run_tool(tmp_path, "take", "move-checks", "--plan", "6")[0] == 0
    code, out = run_tool(tmp_path, "take", "move-checks", "--plan", "7", now="2026-12-13T12:00:01Z")
    assert code == 0
    assert out.splitlines() == ["plan 6's move-checks claim was stale; plan 7 took it over", "took move-checks"]
    assert claim.read_owner(os.path.join(root, "move-checks"), "move-checks").plan == "7"


def test_a_claim_written_within_two_hours_is_never_taken_over(root):
    claim.take(root, "move-checks", "6", FRESH)
    for now in ("2026-12-13T10:30:00Z", "2026-12-13T11:59:59Z", "2026-12-13T12:00:00Z"):
        outcome, owner = claim.take(root, "move-checks", "7", claim.parse_time(now))
        assert (outcome, owner.plan) == (claim.OWNED, "6"), now


def test_renewing_pushes_the_two_hours_forward(root):
    claim.take(root, "move-checks", "6", FRESH)
    assert claim.renew(root, "move-checks", "6", claim.parse_time("2026-12-13T11:30:00Z"))[0]
    outcome, _ = claim.take(root, "move-checks", "7", claim.parse_time("2026-12-13T13:00:00Z"))
    assert outcome == claim.OWNED


def test_only_the_owner_renews(root):
    claim.take(root, "move-checks", "6", FRESH)
    assert not claim.renew(root, "move-checks", "7", FRESH)[0]
    assert not claim.renew(root, "never-taken", "7", FRESH)[0]


def test_a_proven_job_is_never_taken_over_however_old(root):
    claim.take(root, "move-checks", "6", FRESH)
    assert claim.release(root, "move-checks", "6", FRESH, proven=True, result="PR #12")[0]
    outcome, owner = claim.take(root, "move-checks", "7", claim.parse_time("2026-12-20T10:00:00Z"))
    assert (outcome, owner.plan, owner.result) == (claim.PROVEN, "6", "PR #12")


def test_the_cli_reports_a_proven_job_with_its_result(root, tmp_path):
    run_tool(tmp_path, "take", "move-checks", "--plan", "6")
    run_tool(tmp_path, "release", "move-checks", "--plan", "6", "--proven", "--result", "PR #12")
    code, out = run_tool(tmp_path, "take", "move-checks", "--plan", "7")
    assert code == 3 and out.splitlines() == ["move-checks proven by plan 6", "result: PR #12"]


def test_release_lets_the_job_be_taken_again(root):
    claim.take(root, "old-problems", "6", FRESH)
    assert not claim.release(root, "old-problems", "7", FRESH, proven=False, result="")[0]
    assert claim.release(root, "old-problems", "6", FRESH, proven=False, result="")[0]
    assert claim.take(root, "old-problems", "7", FRESH)[0] == claim.WON


def test_two_waiters_never_both_take_over_a_stale_claim(root):
    later = claim.parse_time("2026-12-13T13:00:00Z")
    for attempt in range(TRIES):
        job = "move-checks-%d" % attempt
        claim.take(root, job, "6", FRESH)
        got = at_once(root, job, ["7", "8"], later)
        assert sorted(got.values()) == [claim.OWNED, claim.TOOK_OVER], "try %d: %s" % (attempt, got)


def test_show_prints_owner_md_or_says_there_is_none(root, tmp_path):
    assert run_tool(tmp_path, "show", "move-checks")[0] == 1
    run_tool(tmp_path, "take", "move-checks", "--plan", "6")
    code, out = run_tool(tmp_path, "show", "move-checks")
    assert code == 0 and "- plan: 6" in out


def test_a_job_name_that_could_leave_the_claims_folder_is_refused(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    code, _ = run_tool(tmp_path, "take", "../x", "--plan", "6")
    assert code != 0
