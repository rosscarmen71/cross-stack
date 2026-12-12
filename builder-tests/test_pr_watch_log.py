import importlib.machinery
import importlib.util
from pathlib import Path

PATH = str(Path(__file__).resolve().parent.parent / "tools" / "pr-watch")
spec = importlib.util.spec_from_loader("pr_watch", importlib.machinery.SourceFileLoader("pr_watch", PATH))
pr_watch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr_watch)

SHA = "225b80acdbfbfdd065cee442e8613d1dd3ed2b9c"


def test_id_first_line_counts():
    assert "merged:202" in pr_watch.log_ids("- merged:202 · 2026-12-11 · done\n")


def test_date_first_line_counts():
    assert "merged:202" in pr_watch.log_ids("- 2026-12-11 · merged:202 · #202 a → b · done\n")


def test_printed_push_id_counts_as_pushed():
    log = pr_watch.log_ids("- 2026-12-11 · push:205:%s · the run's own push\n" % SHA)
    assert pr_watch.seen_sha(log, ("pushed",), SHA)


def test_short_sha_counts():
    log = pr_watch.log_ids("- pushed:225b80a · 2026-12-11 · own push\n- base:79d1edc · 2026-12-11 · start\n")
    assert pr_watch.seen_sha(log, ("pushed",), SHA)
    assert pr_watch.seen_sha(log, ("base", "main"), "79d1edc62f0d5448a0a01f547d635f26af9375b7")


def test_too_short_sha_and_other_text_do_not_count():
    log = pr_watch.log_ids("- pushed:225b · own push\n- see merged:202 later · note\nmerged:203 not a list line\n")
    assert not pr_watch.seen_sha(log, ("pushed",), SHA)
    assert "merged:202" not in log and "merged:203" not in log
