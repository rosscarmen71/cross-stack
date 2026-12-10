# Coverage Map: edge

**Area:** one Check per outcome the runner records

**Run:** `python3 -m unittest discover -s test/edge -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/edge/test_edge.py::Outcomes.test_assert_equal_with_a_message | assert equal with a message | python3 -m unittest test.edge.test_edge.Outcomes.test_assert_equal_with_a_message | test/evidence/edge/test_assert_equal_with_a_message/ | plan 1 · 1.1 |
| test/edge/test_edge.py::Outcomes.test_expected_failure | expected failure | python3 -m unittest test.edge.test_edge.Outcomes.test_expected_failure | test/evidence/edge/test_expected_failure/ | plan 1 · 1.1 |
| test/edge/test_edge.py::Outcomes.test_file_named_in_a_failure | file named in a failure | python3 -m unittest test.edge.test_edge.Outcomes.test_file_named_in_a_failure | test/evidence/edge/test_file_named_in_a_failure/ | plan 1 · 1.1 |
| test/edge/test_edge.py::Outcomes.test_key_error | key error | python3 -m unittest test.edge.test_edge.Outcomes.test_key_error | test/evidence/edge/test_key_error/ | plan 1 · 1.1 |
| test/edge/test_edge.py::Outcomes.test_long_message | long message | python3 -m unittest test.edge.test_edge.Outcomes.test_long_message | test/evidence/edge/test_long_message/ | plan 1 · 1.1 |
| test/edge/test_edge.py::Outcomes.test_script_by_its_path | script by its path | python3 -m unittest test.edge.test_edge.Outcomes.test_script_by_its_path | test/evidence/edge/test_script_by_its_path/ | plan 1 · 1.1 |
| test/edge/test_edge.py::Outcomes.test_skipped_for_a_missing_tool | skipped for a missing tool | python3 -m unittest test.edge.test_edge.Outcomes.test_skipped_for_a_missing_tool | test/evidence/edge/test_skipped_for_a_missing_tool/ | plan 1 · 1.1 |
| test/edge/test_edge.py::Outcomes.test_subtests | subtests | python3 -m unittest test.edge.test_edge.Outcomes.test_subtests | test/evidence/edge/test_subtests/ | plan 1 · 1.1 |
| test/edge/test_edge.py::Outcomes.test_unexpected_success | unexpected success | python3 -m unittest test.edge.test_edge.Outcomes.test_unexpected_success | test/evidence/edge/test_unexpected_success/ | plan 1 · 1.1 |
| test/edge/test_edge.py::Outcomes.test_value_error | value error | python3 -m unittest test.edge.test_edge.Outcomes.test_value_error | test/evidence/edge/test_value_error/ | plan 1 · 1.1 |
| test/edge/test_edge.py::BrokenFixture.test_first | first | python3 -m unittest test.edge.test_edge.BrokenFixture.test_first | test/evidence/edge/test_first/ | plan 1 · 1.1 |
| test/edge/test_edge.py::BrokenFixture.test_second | second | python3 -m unittest test.edge.test_edge.BrokenFixture.test_second | test/evidence/edge/test_second/ | plan 1 · 1.1 |
| test/edge/test_module_fixture.py::Served.test_page | page | python3 -m unittest test.edge.test_module_fixture.Served.test_page | test/evidence/edge/test_page/ | plan 1 · 1.1 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-01 | test/edge/test_edge.py::Outcomes.test_key_error | added | plan 1 · 1.1 | Task 1.1 |
