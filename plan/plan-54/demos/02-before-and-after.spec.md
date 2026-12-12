# Spec: Before and after on plan 6

## Behaviors
- **Given** plan 54 is built, **when** the benchmark is set up, **then** Evonics_Gym plan 6 has been replayed 3 times with cross-stack's skills as they are once plan 54 is built, each from the Evonics_Gym commit before plan 6 was built, and `benchmark/plan-6-evonics.md` in cross-stack lists each replay: date, which skills (cross-stack commit), whole-run dollars, verification dollars, test-run minutes, and a link to its full cost table.
- **Given** the 3 "before" replays, **when** the benchmark file is read, **then** it shows, for verification dollars, test-run minutes and whole-run dollars, the middle value and the range from lowest to highest, and the map's target (half the middle value).
- **Given** a later plan on the map has been built, **when** plan 6 is replayed with its skills, **then** an "after" line is added to the same file, and the file says whether the after value falls below the whole "before" range (a saving) or inside it (could be luck, not shown as a saving).
- **Given** any replay, **when** it runs, **then** it does every step a real `/cross-execute` run of plan 6 does, PR reviews included, and its cost is measured by the meter like any other run.

## Rules
- A replay never touches the user's real Evonics_Gym folder, its branches, its issues or its PRs.
- Every replay of the benchmark starts from the same Evonics_Gym commit and the same plan 6 text.
- A saving counts only when it falls outside the "before" range.
- The 3 "before" replays cost about $180–$400 in total (a guess from plans 1, 6 and 7, which cost $63–$133 each).

## Examples
| Input | Expected output |
|-------|-----------------|
| 3 before replays costing $96.40, $104.20, $88.90 | Whole run: middle $96.50, range $88.90–$104.20 |
| After plan 3: verification $38.20, before range $57.30–$68.00 | Shown as a saving: below every "before" run |
| After plan 3: verification $56.00, before range $57.30–$68.00 | Still shown as a saving? No: $56.00 is below $57.30, so it counts. At $60.00 it would say "could be luck" |

## Not shown in the demo
- All numbers are made up.
- How a replay is kept away from the real repo and its PRs is decided in the `how`.
- How many replays a later plan runs for its "after" is that plan's choice.
