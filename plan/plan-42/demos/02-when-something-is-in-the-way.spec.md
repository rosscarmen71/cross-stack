# Spec: When something is in the build's way

The behaviors are copied word for word from the `tree-data` block of the attached tree, one per root-to-leaf path.

## Behaviors
- **Given** a repair in the way of something fixed, **when** another way keeps it, **then** the builder takes that way and lists it under `## Choices made for you`, with no question.
- **Given** a repair in the way of something fixed, **when** the builder can prove no other way keeps it, **then** it reports `needs-human` of kind `dead end` naming what is fixed, in either Mode, and the rest keeps building.
- **Given** a step that touches nothing fixed, **when** it cannot be undone, such as deleting data, **then** the builder asks first with kind `can't be undone`, in either Mode.
- **Given** a Major Change the plan did not settle, in `Hands-on`, **when** seeing versions run would help the user choose, **then** the record says `offer /cross-prototype`, the main agent offers it in one line, and its verdict is the answer.
- **Given** a Major Change the plan did not settle, in `Hands-on`, **when** seeing versions run would not help, **then** the builder reports `needs-human` of kind `major change` with the pick a top professional would make, and the rest keeps building.
- **Given** a Major Change the plan did not settle, **when** the Mode is `Hands-off`, **then** the builder makes the pick a top professional would make, and the first line of the Task PR's `## Bad news` is `Major change made without you: what · why · how to undo it`.
- **Given** an open choice that is not major, **when** it is a design choice other parts depend on, **then** the builder follows `/cross-design`'s `when-an-agent-asks.md` itself, builds the answer, and lists it with its one line why.
- **Given** an open choice that is not major and not a design choice, **when** a saved prototype's note already answers it, **then** the builder reuses that decision, and reuses only real parts that pass the normal tests.
- **Given** an open choice that is not major and not a design choice, **when** no saved prototype answers it, **then** the builder picks what a top professional would, as long as it fits the plan, and lists it under `## Choices made for you` with one line why.

## Rules
- The order of the questions is the order a builder asks them: what is fixed first, then whether it can be undone, then whether it is major, then whether it is a design choice, then whether a saved prototype answers it.
- "Fixed" is rule 13 of `01-a-build-that-solves-problems.spec.md`: everything the plan specifies (its demos, `Final Verification`, must-haves, `How`, the design choices the user made, `Out of scope` and `Permissions`) and everything that works today that the plan does not say to change. A `/cross-design` answer flagged "different from what you approved" counts as touching something fixed.
- A Major Change is hard to go back on, or would surprise the user when there was a real alternative. The number of files it touches does not matter. The builder judges it, guided by the glossary entry.
- "Can't be undone" covers deleting data, a migration on real data, sending something outside the project, and spending money. It is asked in both Modes even when it is not major.
- Every path that goes ahead without asking lists the choice under `Choices made` in the builder's report, and the Task PR shows it under `## Choices made for you`.
- Every path that asks writes a `## Needs human` record in the format of `01-a-build-that-solves-problems.spec.md`, shown to the user right away (rule 11), while every entry that does not wait for it keeps building.
- The `Mode` is the one in the builder's brief. A switch the user makes in the middle of a run (plan 38) applies to every choice reached after the switch.

## Examples
| Situation | Path |
|---|---|
| A repair would make the calendar's week start on Sunday, and keeping Monday is possible | 1 |
| A repair needs a different storage format, and the plan's demo shows the old export file the user approved | 2 (if no other way keeps the export) |
| The work would delete the test users in the real database | 3 |
| How event colors are saved, Hands-on, and two ways can be shown side by side | 4 |
| Whether to add a paid map service, Hands-on | 5 |
| How event colors are saved, Hands-off | 6 |
| Where the rule for deleting old sketches lives, which other parts will call | 7 |
| Which date picker to use, and `prototype/date-picker` picked version B | 8 |
| Which file a small helper goes in | 9 |

## Not shown in the demo
- The chat messages and PR text are shown in `01-a-build-that-solves-problems.slides.html`, slides 3 and 6.
- How the main agent offers `/cross-prototype` and passes its verdict back (rule 28 of demo 01's spec).
