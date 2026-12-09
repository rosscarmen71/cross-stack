# Spec: The new steps of /cross-verification

## Behaviors
- **Given** a plan with three `final verification` items, **when** `/cross-verification` lists its Checks, **then** each item has exactly one Check marked `person`, which drives the real app or skill.
- **Given** a plan that names the module `notes`, **when** the detailed cases of an item are written, **then** they call `notes` only through its public entry, and no Check imports a file inside `notes`.
- **Given** a plan that names no module, **when** the detailed cases are written, **then** they test the whole app from outside.
- **Given** a Check that crashes, one marked skip and one whose tool is missing, **when** step 6.1 runs the layer, **then** all three are reported as failed, the third with what is missing.
- **Given** a Check that passes in order and fails in reverse order, **when** step 6.1 runs the layer twice, **then** it is reported as a flaky Check and repaired before the judge starts.
- **Given** a plan with two Non-negotiables, **when** step 6.2 runs, **then** each is broken in a throwaway copy, its Checks fail, the break and failure are saved under `<evidence folder>/breaks/<non-negotiable>/`, the copy is removed, and the project's files are unchanged.
- **Given** a guard Check that still passes when its Non-negotiable is broken, **when** step 6.2 runs, **then** 3 ways are compared, the Check is made stricter, the break is tried again, and the Check now fails.
- **Given** an item marked 🟡, **when** its Check runs, **then** it saves a picture next to the demo's name and reports `needs-human`, and step 7 lists it with its picture and demo.
- **Given** a project's first Checks, **when** they are written, **then** one line "chose X over Y and Z because …" is left for them.
- **Given** an existing Check changed in a whole run, **when** the judge in step 6.4 rejects it on any of the three questions, **then** the change is undone, a fresh Verification Handler redoes it, and a new judge looks again.

## Rules
- Lines of `SKILL.md`, `from-scratch.md` and `principle-never-weaken-a-check` that this Task does not name stay word for word.
- Every changed step names the principle it now follows.

## Examples
| Input | Expected output |
|-------|-----------------|
| `final verification`: "Save stores the note", "Delete asks first", 🟡 "the page feels calm" | 2 `person` Checks, detailed cases through `notes`, 1 `needs-human` Check |
| Non-negotiable "no file outside `docs/` changes", guard looks only at `src/` | fooled by `scripts/b.sh`; made stricter; fails on the second break |

## Not shown in the demo
n/a
