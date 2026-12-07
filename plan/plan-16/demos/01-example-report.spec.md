# Spec: /cross-critique example report

## Behaviors
- **Given** a scope, **when** `/cross-critique <scope>` runs without fix mode, **then** no file in the project changes except the new report file, and the run ends with a summary table in chat plus a report file.
- **Given** a finished run, **when** the user reads the chat summary, **then** it shows the scope, the number of proven breaks per severity (Critical, High, Medium, Low), the number of unproven items, one row per proven break (id, severity, area, what breaks) and the report file's path.
- **Given** a finished run, **when** the user opens the report file, **then** it has, in this order: a header (date, playbook, scope, mode, parts × areas), "Proven breaks", "Unproven: suspected risks and weak spots", and "Coverage grid". In fix mode, a "Fix rounds" section comes before the unproven list.
- **Given** a proven break, **when** it is listed, **then** it shows its severity, id, one-line title, attack area, "What breaks", a "Proof" (the exact command(s) and their output) and "Where" (file:line and the part of the scope).
- **Given** any break listed as proven, **when** the user runs its proof command themselves, **then** the break reproduces.
- **Given** a finding that no run reproduces, **when** the report is written, **then** it appears only under "Unproven", tagged `suspected` or `weak spot`, with a line saying what was tried or why it was not run.
- **Given** the coverage grid, **when** it is written, **then** it has one row per part of the scope and one column per attack area (the 12 areas plus "Other"), and every cell is exactly one of: `✅ 0` (attacked, no proven break), `❌ n` (n proven breaks), `–` (does not apply, with a one-line reason), `⚠` (could not attack, with the reason).
- **Given** any blank cell or any part of the scope missing from the grid, **when** the run ends, **then** the chat and the report both say "Run incomplete" and that it is not a pass.
- **Given** a run that finds no proven breaks, **when** it ends, **then** the chat says "0 proven breaks" and the report still shows the full grid and the unproven list.
- **Given** `fix`, **when** the run ends, **then** each proven break shows its status (fixed in round n and "holds" after re-attack, waiting for the user, or left at the cap). The "Fix rounds" section shows, for each round: what was proven, what was sent to pstack's bug-fix route, what was held for the user, and any new break the fixes caused.
- **Given** `fix` and a security, data or product-behaviour break, **when** round 1 runs, **then** that break is not fixed. The chat asks the user (yes / no / show me), and the report marks it "waiting for you".

## Rules
- Severity meanings: Critical = data loss, a security hole, or the main feature unusable; High = a main feature gives wrong results or crashes in normal use; Medium = breaks only in an unusual but realistic situation; Low = cosmetic or needs a very odd input.
- Markdown files in the scope get `–` in every column, with the reason "code review attacks only runnable code".
- The "Other" column is always present; a break that fits no area goes there and is never dropped.
- Fix mode stops when a fresh round finds 0 new proven breaks, or after 3 rounds; anything left is listed as "left at the cap".
- The report states, for fix mode, that no test was weakened or deleted and that the only files added or changed outside the scope are new tests.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-critique skills/cross-plan/tools`, 5 breaks found | Chat: "5 proven breaks (Critical 1 · High 1 · Medium 2 · Low 1) + 4 unproven", a 5-row table and the report path. Report: 5 break entries, 4 unproven items, and a 5 × 13 grid with no blank cells. |
| Same scope, nothing breaks | Chat: "0 proven breaks". Report: an empty "Proven breaks" section ("None."), the unproven list, and the full grid. |
| Same scope, one attacker times out on one slice | Grid cells for that slice are blank. Chat and report: "Run incomplete … not a pass". |
| Same scope with `fix`, a Critical security break among 5 | Round 1 fixes 4 and holds the security one for the user. Round 2 re-attacks, finds a new break caused by a fix, and fixes it. Round 3 finds 0 new breaks and stops. Chat asks the user about the held break. |

## Not shown in the demo
- The demo shortens its proofs. In a real report, every script a proof uses is written out, and a proof that writes files does so in a temporary folder, never in the project.
- The breaks, commands, outputs, file:line references and parts are invented. The demo shows only the shape of the report.
- How the scope is split into parts or slices, how many attackers run, and which models they use.
- How the proof is checked to reproduce before a break is listed as proven.
- What pstack's bug-fix route does inside each fix, and how "no test was weakened" is checked.
- The scope modes "whole codebase" and "focused on what was just built" (the demo shows only a named section).
- How long a run takes on a large scope.
