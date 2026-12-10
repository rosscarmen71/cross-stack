# Spec: Which sign each approved thing gets

The full text behind `04-which-sign.html`. One behavior per path of the tree, copied from it.

## Behaviors

- **Given** an approved thing listed under Not tested in its Area's Coverage Map, **when** the Layer View draws it, **then** it shows **? Don't know** with the words "no Check" and the reason the map gives.
- **Given** a Check in the latest Run Record whose result is `could-not-run`, **when** the Layer View draws it, **then** it shows **? Don't know** with the words "couldn't run" and the recorded reason, such as "crashed: KeyError: 'h1'".
- **Given** a needs-human Check whose item the user said yes to, on a commit with no later change to that item's files, **when** the Layer View draws it, **then** it shows **✓ Works** with "you said yes on <date>".
- **Given** a needs-human Check with no yes from the user, or a yes on an older version, **when** the Layer View draws it, **then** it shows **◉ Needs your eye** with the picture the Check saved, and never counts it as passed.
- **Given** a Check that was run twice in one recorded run and gave two different results, **when** the Layer View draws it, **then** it shows **? Don't know** with the words "can't be trusted" and both results.
- **Given** a Check that ran to the end and passed, **when** the Layer View draws it, **then** it shows **✓ Works**.
- **Given** a Check that ran to the end and failed, **when** the Layer View draws it, **then** it shows **✗ Broken** with the first line of its message, such as "expected …, found …".

## Rules

- There are exactly four signs, each with its own color, shape and word, and the shape and word always appear together: `✓ Works` (green), `✗ Broken` (red), `? Don't know` (amber), `◉ Needs your eye` (purple). Color never carries the meaning alone.
- Only `✓ Works` counts as passed, in every count, total and snapshot.
- `? Don't know` always has its reason written beside it: `no Check`, `couldn't run`, `can't be trusted` or `not run yet`, plus the recorded detail.
- An Area takes the sign of its worst thing, in this order: broken, then don't know, then needs your eye, then works. An Area with no approved things shows `? Don't know · nothing listed`.
- The whole layer's headline sign follows the same order over all Areas.
- A Check listed in a Coverage Map that is missing from the Run Record (added after the last run) shows `? Don't know · not run yet`.
- A Check in the Run Record that no Coverage Map lists is not drawn as an approved thing. It is counted in one line under the problems: `<n> tests ran that no map lists. check-coverage-maps will name them.`
- One approved thing is one row of a Coverage Map's `Checks` table, or one row of its `Not tested` table.

## Examples

| Input | Expected output |
|-------|-----------------|
| Part `cross-plan` on 2026-12-09: 63 working, 65 broken, 8 don't know, 5 needs your eye | Part sign `✗ Broken` |
| Part `guides` on 2026-12-09: 30 working, 9 don't know, 1 needs your eye | Part sign `? Don't know` |
| Area `cross-prototype`, every Check passed | Area sign `✓ Works` |
| A `Not tested` row "works in current Safari on macOS", reason "needs a person to switch on Safari automation" | `? Don't know · no Check: needs a person to switch on Safari automation` |
| A Check skipped as a run-scoped guard of a finished plan | `? Don't know · couldn't run: skipped` |

## Not shown in the demo

- Where each input comes from: the Run Record (demo 05), the Coverage Maps' `Checks` and `Not tested` tables, and `plan/*/verdicts/needs-human.md` through the Run Record.
- The tree shows one thing at a time. The Area order and headline rules above are shown in demo 01.
