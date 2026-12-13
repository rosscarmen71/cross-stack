# Catch Proof: compare-layer

Run 2026-12-13 03:07 on `compare-layer` (sha256 37c8dbf5ccc1…). Every Caught Break is replayed 3 times through `compare-layer --json` in a throwaway git repository, and the tool must give the judge's answer every time.

| Where the breaks come from | Judge's answer | Caught Breaks | Tool matched | |
|---|---|---|---|---|
| cross-stack verdicts, plans 49–53 | none to replay: no Check failure in them | 0 | none | ✓ |
| Evonics_Gym plan 6 verdicts | new failure, old failure | 19 | 19 × 3 | ✓ |
| Evonics_Gym plan 7 verdicts | new failure, old failure | 59 | 59 × 3 | ✓ |
| Planted: message changed by one character | new failure | 9 | 9 × 3 | ✓ |
| Planted: untrusted, could-not-run and other results | new failure | 8 | 8 × 3 | ✓ |
| Planted: unreadable run record | every Check fail (exit 2, ALL FAIL) | 10 | 10 × 3 | ✓ |
| Planted: Check added this run | new failure | 6 | 6 × 3 | ✓ |
| Planted: the Baseline of each Check | new failure | 5 | 5 × 3 | ✓ |
| Planted: duplicates and missing entries | new failure | 5 | 5 × 3 | ✓ |
| Planted: Baseline names | new failure | 3 | 3 × 3 | ✓ |
| Planted: old failures with the same proof | new failure, old failure | 8 | 8 × 3 | ✓ |

**Pass: 132 Caught Breaks in 59 scenarios, matched 132 of 132, 3 of 3 times each.**

Other Checks the judge called pass that the tool did not (counted over all runs): 0.

## What was not replayed

- Evonics_Gym plan 6 verdicts, V2-2.md: 9 failing Check(s) of 20261211-201446-ffcadbc.json are not named with an answer, so they are not replayed
- Evonics_Gym plan 6 verdicts, V2-2.md: 1 named failure(s) pass in 20261211-201446-ffcadbc.json (found by the hunt or the breaks, not by the Run Record)
- Evonics_Gym plan 7 verdicts, V3.md: 2 failure line(s) name no Check (a group, or a finding of the hunt), so not replayed
- Evonics_Gym plan 7 verdicts, V4.md: 2 failure line(s) name no Check (a group, or a finding of the hunt), so not replayed
- Run Record 20261211-152511-365d4ab.json (commit 365d4ab) has no saved verdict that names it, so no judge's answer to replay
- Run Record 20261211-152836-365d4ab.json (commit 365d4ab) has no saved verdict that names it, so no judge's answer to replay
- Run Record 20261211-153139-365d4ab.json (commit 365d4ab) has no saved verdict that names it, so no judge's answer to replay
- cross-stack: 5 saved verdict folder(s) in plan/, 0 file(s) with a failure that names a Check and an old: answer. Its tests write no Run Record, so its judges compare by hand; the planted case "cross-stack's own folder" replays what the tool does there

## Replay it

```
skills/cross-verification/tools/compare-layer-catch-proof
```
