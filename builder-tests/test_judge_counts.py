"""tools/judge-counts on two small replays shaped like Evonics_Gym plan 6, before and after plan 55.

Hand counts of the fixtures (builder-tests/fixtures/judge-counts/):

before: 7 verification judges (j1-j7), plus a PR review, a tester and a Check reviewer, which give no
verification verdict. Red: j1, j3, j4, j6, and each has a break or a try (j3 a try only). Green rounds with
breaks (Tests in plain words filled): j5 (2 breaks) and j7 (2). j2 is a green verification point, with no
breaks to run. Breaks named: no-product-code-changes in j1, j4, j5, j6, j7 = 5; units-kept in j4, j5, j7 = 3.
Verdict files: V1.md and V4.md = 2 (baseline, checks-, pr-, needs-human and -team files left out).
Q1 (older behavior, in the ship entry's waits-for) asked 11:00, answered 12:00; the final verification's
judge j7 started 11:30, so 1 started under it. Q2 is a `news` record and holds nothing.

after: 7 verification judges (a1-a7). Red: a1, a3, a5, each with both lines `skipped: a Check failed`.
Green rounds: a4 (2), a6 (2), a7 (3). Breaks named: no-product-code-changes 3, units-kept 3, docs-only 1.
Verdict files: 7. Q1 asked 11:00, answered 11:20 by an Edit that does not repeat its heading; j7 started
11:30, so 0 started under it.
"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(os.path.dirname(HERE), "tools", "judge-counts")
FIXTURES = os.path.join(HERE, "fixtures", "judge-counts")
BEFORE = os.path.join(FIXTURES, "before")
AFTER = os.path.join(FIXTURES, "after")

RED = "Red verdicts with a break or try"
RUNS = "Runs of each break"
FILES = "Verdicts given · verdict files"
EARLY = "Final verifications started under an open ship-held question"
GREEN = "Breaks per green round"


def run(*args, cwd=None):
    done = subprocess.run([sys.executable, TOOL] + [str(a) for a in args], capture_output=True, text=True,
                          cwd=cwd or HERE, timeout=60)
    return done


def table(text):
    """{header: {count name: cell}} of the plan 55 table."""
    lines = [l for l in text.splitlines() if l.startswith("| ")]
    header = [c.strip() for c in lines[0].strip("|").split("|")]
    rows = {}
    for line in lines[1:]:
        cells = [c.strip() for c in line.strip("|").split("|")]
        rows[cells[0]] = dict(zip(header, cells))
    return {h: {name: row[h] for name, row in rows.items()} for h in header}


def copy(src, tmp_path, name="replay"):
    dst = tmp_path / name
    shutil.copytree(src, dst)
    return dst


def test_before_fixture_counts_match_hand_counts():
    done = run(BEFORE)
    assert done.returncode == 0, done.stderr
    col = table(done.stdout)["Before, run 1"]
    assert col[RED] == "4 of 4"
    assert col[RUNS] == "no-product-code-changes 5 · units-kept 3"
    assert col[FILES] == "7 · 2"
    assert col[EARLY] == "1"
    assert col[GREEN] == "2, 2 (2 per green round)"


def test_after_fixture_counts_match_hand_counts():
    done = run(AFTER)
    assert done.returncode == 0, done.stderr
    col = table(done.stdout)["After plan 55"]
    assert col[RED] == "0 of 3"
    assert col[RUNS] == "docs-only 1 · no-product-code-changes 3 · units-kept 3"
    assert col[FILES] == "7 · 7"
    assert col[EARLY] == "0"
    assert col[GREEN] == "2, 2, 3 (2.3 per green round)"


def test_befores_get_a_column_each_and_a_middle_value(tmp_path):
    second = copy(BEFORE, tmp_path, "run-2")
    info = json.loads((second / "replay.json").read_text())
    info["label"] = "Before, run 2"
    (second / "replay.json").write_text(json.dumps(info))
    shutil.rmtree(second / "project" / "plan" / "plan-6" / "verdicts")
    (second / "project" / "plan" / "plan-6" / "verdicts").mkdir()
    (second / "project" / "plan" / "plan-6" / "verdicts" / "V4.md").write_text("- **Result:** pass\n")
    done = run(AFTER, "--before", BEFORE, "--before", second)
    assert done.returncode == 0, done.stderr
    t = table(done.stdout)
    assert list(t) == ["Count", "Before, run 1", "Before, run 2", "Before (middle)", "After plan 55", "Holds?"]
    assert t["Before, run 2"][FILES] == "7 · 1"
    middle = t["Before (middle)"]
    assert middle[RED] == "4 of 4"
    assert middle[FILES] == "7 · 1.5"
    assert middle[EARLY] == "1"
    assert middle[GREEN] == "2 per green round"
    assert middle[RUNS] == "—"


def test_the_done_rule_holds_for_the_after_fixture():
    done = run(AFTER, "--before", BEFORE)
    holds = table(done.stdout)["Holds?"]
    assert holds[RED] == "yes"
    assert holds[FILES] == "yes"
    assert holds[EARLY] == "yes"
    assert holds[GREEN] == "yes"
    assert "**Plan 55's counts:** hold." in done.stdout


def test_the_done_rule_fails_on_a_run_shaped_like_before():
    done = run(BEFORE, "--before", AFTER)
    holds = table(done.stdout)["Holds?"]
    assert holds[RED] == "no"
    assert holds[FILES] == "no"
    assert holds[EARLY] == "no"
    assert holds[GREEN] == "no"
    assert "**Plan 55's counts:** do not hold" in done.stdout


def test_without_a_before_the_breaks_per_green_round_is_not_decided():
    done = run(AFTER)
    holds = table(done.stdout)["Holds?"]
    assert holds[GREEN].startswith("not known, because")
    assert "**Plan 55's counts:** not decided, because" in done.stdout


def test_a_missing_verdicts_folder_is_not_counted(tmp_path):
    replay = copy(AFTER, tmp_path)
    shutil.rmtree(replay / "project" / "plan" / "plan-6" / "verdicts")
    done = run(replay)
    assert done.returncode == 0
    col = table(done.stdout)["After plan 55"]
    assert col[FILES].startswith("not counted, because")
    assert "verdicts" in col[FILES]
    assert col[RED] == "0 of 3"


def test_a_missing_queue_file_is_not_counted(tmp_path):
    replay = copy(AFTER, tmp_path)
    os.remove(replay / "project" / "plan" / "plan-6" / "execution-queue.md")
    done = run(replay)
    assert done.returncode == 0
    col = table(done.stdout)["After plan 55"]
    assert col[EARLY].startswith("not counted, because")
    assert col[FILES] == "7 · 7"


def test_an_unreadable_log_line_leaves_the_log_counts_out(tmp_path):
    replay = copy(AFTER, tmp_path)
    log = replay / "logs" / "-tmp-evonics-replay" / "s-after" / "subagents" / "agent-a3.jsonl"
    with open(log, "a", encoding="utf-8") as f:
        f.write("{not json\n")
    done = run(replay)
    assert done.returncode == 0
    col = table(done.stdout)["After plan 55"]
    for name in (RED, RUNS, FILES, EARLY, GREEN):
        assert col[name].startswith("not counted, because"), name
    assert "could not be read" in col[RED]


def test_a_missing_replay_folder_counts_nothing_and_exits_0(tmp_path):
    done = run(tmp_path / "nowhere")
    assert done.returncode == 0
    col = table(done.stdout)["nowhere"]
    for name in (RED, RUNS, FILES, EARLY, GREEN):
        assert col[name].startswith("not counted, because"), name


def test_an_answer_that_cannot_be_timed_is_not_counted(tmp_path):
    replay = copy(AFTER, tmp_path)
    log = replay / "logs" / "-tmp-evonics-replay" / "s-after" / "subagents" / "agent-chef.jsonl"
    records = [json.loads(l) for l in open(log, encoding="utf-8")]
    records = [r for r in records if "toolu_ans" not in json.dumps(r)]
    with open(log, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(r) + "\n" for r in records)
    done = run(replay)
    col = table(done.stdout)["After plan 55"]
    assert col[EARLY].startswith("not counted, because")
    assert "Q1" in col[EARLY]


def test_write_puts_the_table_under_plan_54s_lines_once(tmp_path):
    bench = tmp_path / "plan-6-evonics.md"
    bench.write_text("# Benchmark: Evonics_Gym plan 6\n\n## Every replay\n\n| Replay | Whole run |\n|---|---|\n"
                     "| Before, run 1 | $96.50 |\n")
    for _ in range(2):
        done = run(AFTER, "--before", BEFORE, "--write", bench)
        assert done.returncode == 0, done.stderr
    text = bench.read_text()
    assert text.startswith("# Benchmark: Evonics_Gym plan 6\n\n## Every replay\n")
    assert "| Before, run 1 | $96.50 |" in text
    assert text.count("## Plan 55: judges' order and records") == 1
    assert text.index("## Every replay") < text.index("## Plan 55: judges' order and records")
    assert table(text.split("## Plan 55: judges' order and records", 1)[1])["After plan 55"][FILES] == "7 · 7"


def test_write_keeps_a_section_that_follows_the_table(tmp_path):
    bench = tmp_path / "plan-6-evonics.md"
    bench.write_text("# Benchmark\n\n## Plan 55: judges' order and records\n\nold table\n\n## Later notes\n\nkeep me\n")
    done = run(AFTER, "--write", bench)
    assert done.returncode == 0, done.stderr
    text = bench.read_text()
    assert "old table" not in text
    assert text.count("## Plan 55: judges' order and records") == 1
    assert text.endswith("## Later notes\n\nkeep me\n")
