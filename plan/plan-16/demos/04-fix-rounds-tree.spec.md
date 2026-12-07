# Spec: /cross-critique · 3. Fix rounds and when they stop

## Behaviors
- **Given** fix mode is on, **when** a fix weakens or deletes a test, **then** the fix is rejected, the code is left without it, and the break is listed as left for you.
- **Given** a round's fixes kept every test intact, **when** fresh attackers find no new proven breaks, **then** fix mode stops and the report marks every fixed break as holding.
- **Given** round 3 has just finished, **when** fresh attackers still find new proven breaks, **then** fix mode stops at the cap and lists every remaining break for you.
- **Given** round 1 or 2 has just finished, **when** fresh attackers find new proven breaks, **then** a new round starts to fix them.

## Rules
- At most 3 rounds. The one exception: a held break the user says yes to at the end is fixed and attacked again, even after round 3.
- Each round's attackers are fresh: they did not write the fixes.
- No test is weakened or deleted; a fix that does so is rejected.

## Examples
| Input | Expected output |
|-------|-----------------|
| Round 1 fixes 4 breaks; round 2 finds 0 new | Stop after round 2; all 4 marked holding |
| Round 2 finds 1 new break caused by a fix | Round 3 fixes it, then re-attacks |
| Round 3 still finds 2 new breaks | Stop at cap; the 2 are listed for you |

## Not shown in the demo
- How "a test was weakened" is detected.
- Round 1 starts after the first attack; see `03-finding-tree.html` for how breaks get sent to fixing.
