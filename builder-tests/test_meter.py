import glob
import importlib.machinery
import importlib.util
import os
import re
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(os.path.dirname(HERE), "tools", "meter")
LOGS = os.path.join(HERE, "fixtures", "meter", "logs")
PROJECT_LOGS = os.path.join(LOGS, "-tmp-meter-fixture-project")


def load_meter():
    loader = importlib.machinery.SourceFileLoader("meter", TOOL)
    spec = importlib.util.spec_from_loader("meter", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


meter = load_meter()


def measure(tmp_path, *args, sessions=("normal",), logs=LOGS, cwd=None):
    out = tmp_path / "cost.md"
    cmd = [sys.executable, TOOL, "measure", "9"]
    for s in sessions:
        cmd += ["--session", s]
    cmd += ["--logs", str(logs), "--out", str(out)] + list(args)
    done = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd or str(tmp_path), timeout=60)
    return done, (out.read_text() if out.exists() else None)


def agents_of(*sessions):
    agents, _, _ = meter.load_run(LOGS, list(sessions))
    return {a.name(): a for a in agents}


def table(text, heading):
    part = text.split(heading, 1)[1].split("\n## ", 1)[0]
    return [line for line in part.splitlines() if line.startswith("| ") and not line.startswith("| Agent")
            and not line.startswith("| Run ")]


def test_every_agent_is_counted_once(tmp_path):
    done, text = measure(tmp_path)
    assert done.returncode == 0
    transcripts = glob.glob(os.path.join(PROJECT_LOGS, "normal", "subagents", "**", "agent-*.jsonl"),
                            recursive=True)
    rows = [r for r in table(text, "## Every agent") if not r.startswith("| **Total**")]
    assert len(transcripts) == 7
    assert len(rows) == 1 + len(transcripts)
    assert "· 8 agents ·" in done.stdout


def test_a_message_logged_in_three_pieces_counts_once():
    judge = agents_of("normal")["Judge: Judge Task 9.1, first run"]
    assert judge.usage.out == 10 + 20 + 5 + 30 + 5 + 15
    assert judge.usage.cache_w5 == 1000 + 50 + 1200 + 20


def test_total_matches_claude_codes_own_total_and_says_so(tmp_path):
    done, text = measure(tmp_path)
    assert re.search(r"Claude Code's own total: \$0\.05 \(the meter's total is [+-]0\.00%, within 1%\)", done.stdout)
    assert "Claude Code's own total" in text
    priced = sum(a.dollars for a in agents_of("normal").values())
    assert "**Total $%.2f**" % priced in done.stdout


def test_every_agent_has_a_group_and_a_task():
    a = agents_of("normal")
    expected = {
        "Main chat": ("running the run", None, False),
        "Execution Agent: Execute plan 9": ("running the run", None, False),
        "Judge: Judge Task 9.1, first run": ("verification", "9.1", False),
        "Builder: T1: build Task 9.1": ("building", "9.1", False),
        "Helper: Look up the parser": ("building", "9.1", False),
        "Sub-agent, git step: Merge Task branches": ("running the run", None, False),
        "Sub-agent, verification: PR review of Task 9.1": ("verification", "9.1", False),
        "general-purpose: Look up docs": ("running the run", None, True),
    }
    assert {n: (x.group, x.task, x.guessed) for n, x in a.items()} == expected


def test_group_guessed_and_task_dash_show_in_the_table(tmp_path):
    _, text = measure(tmp_path)
    assert "| general-purpose: Look up docs | running the run · group guessed | — |" in text


def test_working_plus_waiting_is_first_to_last_and_waits_are_counted():
    for agent in agents_of("normal").values():
        times = [meter.parse_time(r.get("timestamp")) for r in agent.records
                 if r.get("type") in ("user", "attachment", "assistant")]
        last_answer = max(meter.parse_time(r["timestamp"]) for r in agent.records if r.get("type") == "assistant")
        span = last_answer - min(t for t in times if t is not None)
        assert abs(agent.working + agent.waiting - span) < 60
    judge = agents_of("normal")["Judge: Judge Task 9.1, first run"]
    assert judge.waiting >= 41 * 60
    main = agents_of("normal")["Main chat"]
    assert main.waiting >= 58 * 60 and main.working < 2 * 60


def test_reloaded_is_the_cache_write_after_a_gap_of_more_than_five_minutes():
    judge = agents_of("normal")["Judge: Judge Task 9.1, first run"]
    assert judge.reload == pytest.approx(1200 * 5 / 1e6)
    assert agents_of("normal")["Builder: T1: build Task 9.1"].reload == 0


def test_test_runs_are_timed_with_asker_and_checks(tmp_path):
    _, text = measure(tmp_path)
    rows = table(text, "## Every test run")
    assert rows[0] == "| 1 | Judge: Judge Task 9.1, first run | all | 3.0 |"
    assert rows[1] == "| 2 | Judge: Judge Task 9.1, first run | --task 9.1 | 2.0 (background) |"
    assert rows[2] == "| 3 | Judge: Judge Task 9.1, first run | test/docs | background, minutes not measured |"
    assert rows[3].startswith("| | **3 test runs** |")
    assert len(rows) == 4


def test_guard_a_grep_or_a_heredoc_that_names_the_runner_is_not_a_test_run():
    assert not any(meter.runs_layer(c, None) for c in meter.simple_commands(
        'ps ax | grep "pytest -p record_run"; cat > run.sh <<\'EOF\'\npython3 -m pytest -p record_run test\nEOF'))
    assert not any(meter.runs_layer(c, None) for c in meter.simple_commands(
        "git show HEAD:test/record_run.py | head; diff test/record_run.py other.py"))


def test_the_layer_files_run_all_command_is_a_test_run(tmp_path):
    home = tmp_path / "proj" / "spec" / "coverage"
    home.mkdir(parents=True)
    (home / "layer.md").write_text("# Verification Layer\n\n**Framework:** node:test\n"
                                   "**Run all:** `node --test spec/ && tools/check-coverage-maps spec`\n")
    run_all = meter.run_all_command(str(tmp_path / "proj"))
    assert run_all == ["node", "--test", "spec/"]
    words = meter.simple_commands("cd /x && node --test spec/ 2>&1 | tail -3")
    assert [meter.runs_layer(c, run_all) for c in words] == [False, True, False]
    assert not any(meter.runs_layer(c, None) for c in words)


def test_a_second_chat_is_added_in(tmp_path):
    done, text = measure(tmp_path, sessions=("normal", "second"))
    assert "carried on in 2 chats" in done.stdout
    assert "| Main chat (chat 2, carried on) |" in text
    assert "| Execution Agent: Execute plan 9, carried on |" in text
    assert "· 10 agents ·" in done.stdout
    assert "within 1%" in done.stdout


def test_an_agent_still_running_says_so(tmp_path):
    done, text = measure(tmp_path, sessions=("live",))
    assert "1 agent was still running when this was written: Judge: Final verification." in done.stdout
    assert "| Judge: Final verification · still running |" in text
    assert "still running" not in text.split("Execution Agent: Execute plan 32", 1)[1].split("\n", 1)[0]


def test_a_model_with_no_known_price_is_left_out_and_said(tmp_path):
    done, text = measure(tmp_path, sessions=("haiku",))
    assert "ran on Haiku 5.5, whose price is unknown" in done.stdout
    assert "The total leaves it out." in done.stdout
    assert "+ 1 agent not priced**" in done.stdout
    assert re.search(r"\| web-fetch: Fetch a page \| .* \| Haiku 5\.5 \| .* \| price unknown \|", text)


def test_a_run_that_built_nothing_still_gets_a_table(tmp_path):
    done, text = measure(tmp_path, sessions=("nothing",))
    assert done.returncode == 0
    assert "This run built nothing" in done.stdout
    assert "| Main chat | running the run |" in text
    assert "No test runs" in text


def test_bad_lines_are_counted_in_the_total(tmp_path):
    done, text = measure(tmp_path, sessions=("badline",))
    assert "1 line could not be read" in done.stdout
    assert "**Total $" in done.stdout and "1 line could not be read**" in done.stdout


def test_missing_logs_folder_is_not_measured_and_exits_0(tmp_path):
    missing = tmp_path / "no-such-folder"
    done, text = measure(tmp_path, logs=missing)
    assert done.returncode == 0
    reason = "Cost: not measured, because the saved chat logs for this run could not be read (%s not found)." % missing
    assert reason in done.stdout
    assert reason in text
    assert "$" not in done.stdout


def test_a_session_with_no_log_is_not_measured_and_exits_0(tmp_path):
    done, text = measure(tmp_path, sessions=("normal", "nope"))
    assert done.returncode == 0
    assert "Cost: not measured, because session nope has no saved log." in done.stdout
    assert "$" not in done.stdout and "$" not in text


def test_sessions_txt_is_read_and_titles_the_section_this_run(tmp_path):
    plan = tmp_path / "plan" / "plan-9"
    plan.mkdir(parents=True)
    (plan / "sessions.txt").write_text("normal\nsecond\n")
    done = subprocess.run([sys.executable, TOOL, "measure", "9", "--logs", LOGS], capture_output=True, text=True,
                          cwd=str(tmp_path), timeout=60)
    assert done.returncode == 0
    assert done.stdout.startswith("## Cost of this run\n")
    assert "Full table: `plan/plan-9/cost.md`" in done.stdout
    assert (plan / "cost.md").read_text().startswith("# Cost of plan 9\n\nMeasured on ")
    assert sorted(os.listdir(str(plan))) == ["cost.md", "sessions.txt"]


def test_with_no_sessions_given_or_listed_it_says_why(tmp_path):
    done = subprocess.run([sys.executable, TOOL, "measure", "9", "--logs", LOGS], capture_output=True, text=True,
                          cwd=str(tmp_path), timeout=60)
    assert done.returncode == 0
    assert "Cost: not measured, because no chat was given and plan/plan-9/sessions.txt was not found." in done.stdout


def test_measured_afterwards_is_titled_so_and_writes_only_the_out_file(tmp_path):
    done, text = measure(tmp_path)
    assert done.stdout.startswith("## Cost of plan 9 (measured afterwards from saved logs)\n")
    assert text.startswith("# Cost of plan 9\n\nMeasured on ")
    assert ", afterwards, from saved logs" in text
    assert os.listdir(str(tmp_path)) == ["cost.md"]


def test_find_lists_the_chats_of_one_plan(tmp_path):
    done = subprocess.run([sys.executable, TOOL, "find", "9", "--logs", PROJECT_LOGS], capture_output=True,
                          text=True, timeout=60)
    assert done.returncode == 0
    lines = done.stdout.splitlines()
    assert [line.split()[0] for line in lines] == ["normal", "second"]
    assert lines[0] == "normal  2026-01-01 10:00:00  /cross-execute plan 9"
    none = subprocess.run([sys.executable, TOOL, "find", "99", "--logs", PROJECT_LOGS], capture_output=True,
                          text=True, timeout=60)
    assert none.returncode == 0 and none.stdout.startswith("No saved chat looks like plan 99's run")


WARNING = "1-hour memory did not apply (usage credits, an older Claude Code, or a 5-minute override)"


def test_one_hour_extra_is_one_hour_writes_times_the_price_difference_per_model(tmp_path):
    chef = agents_of("hour")["Execution Agent: Execute plan 77"]
    assert chef.extra_1h == pytest.approx(1200000 * (8.0 - 5.0) / 1e6)
    handler = agents_of("hour")["Verification Handler: Write Checks for Task 77.1"]
    assert handler.extra_1h == pytest.approx(200000 * (4.0 - 2.5) / 1e6)
    done, text = measure(tmp_path, sessions=("hour",))
    assert "\n1-hour memory extra $4.20 + price unknown\n" in done.stdout
    assert "1-hour memory extra $4.20 + price unknown" in text


def test_the_main_chats_one_hour_writes_are_not_in_the_extra():
    assert agents_of("hour")["Main chat"].usage.cache_w1 == 100000
    assert agents_of("hour")["Main chat"].extra_1h == pytest.approx(0.3)
    run = list(agents_of("hour").values())
    assert meter.one_hour_extra(run)[0] == pytest.approx(3.60 + 0.30 + 0.30)


def test_one_hour_extra_follows_the_reloaded_line(tmp_path):
    done, _ = measure(tmp_path, sessions=("hour",))
    lines = [line for line in done.stdout.splitlines() if line]
    at = next(i for i, line in enumerate(lines) if line.startswith("Re-loaded after waits:"))
    assert lines[at + 1].startswith("1-hour memory extra $")


def test_did_not_apply_when_none_of_the_three_agent_types_made_a_one_hour_write(tmp_path):
    done, text = measure(tmp_path, sessions=("normal",))
    assert "\n1-hour memory extra $0.00\n" in done.stdout
    assert WARNING in done.stdout and WARNING in text


def test_guard_no_warning_when_one_of_the_three_made_a_one_hour_write(tmp_path):
    done, _ = measure(tmp_path, sessions=("hour",))
    assert "did not apply" not in done.stdout


def test_no_warning_when_the_run_started_none_of_the_three(tmp_path):
    done, _ = measure(tmp_path, sessions=("nothing",))
    assert "1-hour memory extra $0.00" in done.stdout
    assert "did not apply" not in done.stdout


WOKE_PLAN = os.path.join(HERE, "fixtures", "meter", "plans", "woke.md")


def with_plan(tmp_path, source):
    plan = tmp_path / "plan"
    plan.mkdir(exist_ok=True)
    (plan / "plan-9.md").write_text(open(source, encoding="utf-8").read())


def test_wake_ups_are_counted_from_the_road_map_evolution(tmp_path):
    with_plan(tmp_path, WOKE_PLAN)
    done, text = measure(tmp_path)
    assert "\nWoke from a note: 2 · woke with no note: 1\n" in done.stdout
    assert "Woke from a note: 2 · woke with no note: 1" in text


def test_wake_ups_follow_the_one_hour_lines(tmp_path):
    with_plan(tmp_path, WOKE_PLAN)
    done, _ = measure(tmp_path)
    lines = [line for line in done.stdout.splitlines() if line]
    at = next(i for i, line in enumerate(lines) if line.startswith("1-hour memory extra $"))
    after = lines[at + 2] if lines[at + 1].startswith("1-hour memory did not apply") else lines[at + 1]
    assert after.startswith("Woke from a note: ")


def test_a_road_map_with_no_wake_up_counts_zero(tmp_path):
    plan = tmp_path / "plan"
    plan.mkdir()
    (plan / "plan-9.md").write_text("# Plan\n\n### Road map evolution\n- 2026-01-01: started.\n")
    done, _ = measure(tmp_path)
    assert "\nWoke from a note: 0 · woke with no note: 0\n" in done.stdout


def test_wake_ups_not_counted_when_the_plan_file_is_missing(tmp_path):
    done, text = measure(tmp_path)
    assert done.returncode == 0
    assert "\nWake-ups: not counted, because plan/plan-9.md was not found.\n" in done.stdout
    assert "Woke from a note" not in done.stdout
