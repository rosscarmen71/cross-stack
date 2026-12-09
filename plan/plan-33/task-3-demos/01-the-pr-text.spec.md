# Spec: the move's PR text

## Behaviors
- **Given** the move is done, **when** the PR text is written, **then** it has, in this order: **Real bugs** (stay red, not fixed here), **Removed** (with reasons, and "ask for any one back in this PR"), **Kept, but unclear**, **Moved, not run**, **Numbers**, **Fresh check**, **Plans to correct before they are built**.
- **Given** a section with nothing in it, **when** the text is written, **then** the section says "none".

## Rules
- Numbers: `<old count> before = <n> moved + <n> sorted in + <n> moved, not run + <n> repaired and moved + <n> last result + <n> removed + <n> real bugs + <n> unclear`, one term per leaf of demo 01, then `0 missing · every Check that passed before passes after`.
- Every Check is named by its old id, with its new place or its reason.
- No PR is made unless `check-move` passes.

## Examples
See demo 02, slide 4.

## Not shown in the demo
n/a
