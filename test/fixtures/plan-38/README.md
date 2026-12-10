# Fixtures of plan 38 (Merges)

All three were made with `git show 7c112aa:<path>` (the Plan Branch's base, `stack/base-36`: plans 31, 32, 34, 35 and
36 built), never from a working tree.

* `baseline/`: every product file of plan 38's Road Map file scopes that existed at `7c112aa`, byte for byte, except
  the drawings `docs/images/journey.svg`, `plan-status.svg`, `asks-when.svg` and `task-pr.svg`, which `build.py` makes
  again (the plan's How, Guides). Must-have 8 (`test/plan_38/test_plan_level.py`) compares with it.
  `agents/hooks/guard-main.py`, `tools/pr-watch` and `skills/cross-execute/playbooks/pr-events.md` did not exist then.
* `other-files.sha256`: the sha256 and path of every file tracked at `7c112aa` outside the Road Map file scopes and
  outside `plan/`, `test/`, `.claude/` and `GLOSSARY.md` (the words entry changes it on purpose; `docs/adr/` is held,
  since the plan adds no decision record), compiled `.pyc` files left out. Must-have 8 reads the old text of any of them that changed from that commit.
* `old-layer.sha256`: the sha256 and path of every committed file under `test/` outside the Road Map's file scopes
  (`test/plan_31/`, `test/plan_36/`, `test/plan_38/`, `test/plan-38-coverage.md`, `test/fixtures/plan-38/`) at
  `7c112aa`, compiled `.pyc` files and `test/evidence/` left out. The guard for "No other old Check may be loosened"
  compares with it.
