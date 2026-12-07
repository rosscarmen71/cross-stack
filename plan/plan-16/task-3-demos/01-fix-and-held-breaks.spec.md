# Spec: Fixes and held breaks

## Behaviors
- **Given** `fix` and no installed pstack agent, **when** the command runs, **then** the chat says so before any attack and offers a report-only run.
- **Given** Held Breaks, **when** the rounds have ended, **then** the user is asked about each one, once, at the end of the run.
- **Given** the user answers `yes`, **when** the break is fixed, **then** fresh attackers attack it, the report shows the result, and this happens even when 3 rounds are used up.
- **Given** the user answers `no`, **when** the run ends, **then** the break stays in the report as "left" and no code changes for it.
- **Given** the user answers `show me`, **when** the planned fix is shown, **then** nothing has changed yet and the user is asked again.
- **Given** a fix that deletes a test, removes an assertion or loosens one, **when** the judge reads the round's test changes, **then** the fix is removed from the branch and the break is listed as "left".
- **Given** a fix run has ended, **when** the user looks at their own branch and files, **then** they are unchanged except for the new report file.
- **Given** uncommitted work, **when** the fix branch is made, **then** its first commit is a snapshot of that work.

## Rules
- The fix branch is named `critique/<nn>-<slug>`, the same as the report file.
- For each fixed break, the commit with the failing test comes before the commit with the fix.
- Nothing is pushed or merged, and no pull request is opened.
- Every path of `plan/plan-16/demos/03-finding-tree.html` and `04-fix-rounds-tree.html` holds.

## Examples
| Input | Expected output |
|-------|-----------------|
| `yes` to a Held Break after round 3 | It is fixed, attacked by fresh attackers, and the report is updated |
| A fix changes "exactly 6 cells" to "at least 6 cells" in an existing test | Rejected; the break is "left" |
| `fix` with no pstack agent | Offers a report-only run before attacking |

## Not shown in the demo
- The breaks, fixes and commits are made up.
- The fix rounds themselves: see `plan/plan-16/demos/07-fix-mode-run.gif`.
