# Spec: What compare-layer prints

## Behaviors
- **Given** a Run Record and the plan's verdict files, **when** `compare-layer verification --plan 6` runs, **then** it prints, in this order: `Baseline: <commit7> (<file it came from>)`, `Ran <n> of <total>`, `pass <a> · old <b> · new <c>`, one line per Check that is not `pass` (`NEW|OLD  <check id>  <result>  "<message>"  <why>`), and the Layer Snapshot line.
- **Given** `--json`, **when** it runs, **then** it prints `[{"id", "state", "why"}]` for every Check, and nothing else.
- **Given** a failing Check whose id, Baseline commit and full message equal a file in `plan/plan-<id>/layer/proofs/`, **when** it sorts, **then** it is `old` and names that file; one character of difference makes it `new`.
- **Given** `--save-proof <check id>` in the Baseline worktree, **when** that Check is `fail` with a message at the Baseline commit, **then** it writes `proofs/<check>@<baseline7>@<message8>.md`; otherwise it refuses and says why.
- **Given** a Check in the Coverage Map with no entry in the Run Record, **when** it sorts, **then** that Check is `new` with why `no entry`.

## Rules
- `could-not-run`, `untrusted`, `needs-human` and any unknown result are `new` and count as `fail`.
- An unreadable Run Record prints `ALL FAIL: <reason>` and exits 2.
- Duplicate ids: the worst result wins.
- An unmatched Baseline name is printed as `? unmatched Baseline name: <name>` and never makes a Check `old`.

## Examples
| Input | Expected output |
|-------|-----------------|
| 175 entries, 163 pass, 12 fail, none failing at the Baseline | `pass 163 · old 0 · new 12`, exit 1 |
| `test_week_total` is `could-not-run` | `NEW  …::test_week_total  could-not-run  "crashed: KeyError: 'week'"` |
| `run-record.json` cut off mid-file | `ALL FAIL: run-record.json is not valid JSON`, exit 2 |
| Two entries for one id, `pass` and `fail` | one `NEW` line, result `fail` |
| Baseline row `verification/docs · test_x[task-2]`, two ids match | `? unmatched Baseline name: …`; the Check stays `new` |
| Saved proof says "got 412", Run Record says "got 415" | `NEW … message differs from proof` |
| cross-stack's layer (no Run Record) | `ALL FAIL: no Run Record at …`, exit 2 |

## Not shown in the demo
- All numbers are made up.
