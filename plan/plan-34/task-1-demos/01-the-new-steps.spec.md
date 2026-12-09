# Spec: The new steps of /cross-verification

## Behaviors
- **Given** a plan with three `final verification` items, **when** `/cross-verification` lists its Checks, **then** each item has exactly one Check marked `person`, which drives the real app or skill.
- **Given** a plan that names the module `notes`, **when** the detailed cases of an item are written, **then** they call `notes` only through its public entry, and no Check imports a file inside `notes`.
- **Given** a plan that names no module, **when** the detailed cases are written, **then** they test the whole app from outside.
- **Given** a plan that names the module `notes` and an item about the file `notes/store.py` itself, **when** that item's cases are written, **then** they may read `notes/store.py`, and no other Check reads inside `notes`.
- **Given** a Check that crashes, one marked skip and one whose tool is missing, **when** the red-first run runs the layer, **then** all three are called `red for the wrong reason`, the third with what is missing, and each is fixed before the judge starts.
- **Given** a Check that passes in order and fails in reverse order, **when** step 6.1 runs the layer twice, **then** it is reported as a flaky Check and repaired before the judge starts.
- **Given** a failing Check, **when** it reports, **then** its message says "expected …, found …".
- **Given** a guard Check, **when** it is written in step 5.4, **then** it is still broken once on purpose, as today.
- **Given** an item marked 🟡, **when** its Check runs, **then** it saves a picture next to the demo's name and reports `needs-human`, and step 7 lists it with its picture and demo.
- **Given** a one-set project's first Checks, **when** they are written, **then** one line "chose X over Y and Z because …" is left in their history `Why`, and nobody is asked.
- **Given** a project filed by plan and an item with no clear way to test, **when** its Check is written, **then** the "chose X over Y and Z because …" line is a comment at the top of the Check.
- **Given** an item with a clear way to test, in a project that already has Checks, **when** its Check is written, **then** no ways are compared and no line is left.
- **Given** an existing Check changed in a whole run, **when** the judge in step 6.3 rejects it on any of the three questions (asked for or a repair that still demands the same thing; checks less; still fails on every break the old version failed on), **then** the change is undone, a fresh Verification Handler redoes it, and a new judge looks again.

## Rules
- Lines of `SKILL.md`, `from-scratch.md`, `from-existing.md`, `principle-never-weaken-a-check` and `docs/skill-catalogue.md` that this Task does not name stay word for word.
- `/cross-verification`'s steps keep their numbers.
- The principle, `from-existing.md` and the skill catalogue allow a repair that still demands the same thing, once a second fresh agent has said yes.
- Every changed step names the principle it now follows.

## Examples
| Input | Expected output |
|-------|-----------------|
| `final verification`: "Save stores the note", "Delete asks first", 🟡 "the page feels calm" | 2 `person` Checks, detailed cases through `notes`, 1 `needs-human` Check |
| A sample Check marked skip | `red for the wrong reason`, fixed before the judge |
| Check expects 3 notes, finds 2 | "expected 3 notes, found 2" |

## Not shown in the demo
- Breaking a Non-negotiable once the code is built is 34.2's (`task-2-demos/01-the-review.spec.md`).
