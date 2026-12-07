# Spec: /cross-prototype files

## Behaviors
- **Given** `/cross-prototype` with no `Request:`, **when** step 1 runs, **then** it stops and says `Request:` is required.
- **Given** a request that names no approach, **when** step 3 runs, **then** it looks in the project's code, makes at most 5 web searches, and shows the best 3–4 approaches and one "also considered" line.
- **Given** the approaches, **when** step 4 runs, **then** the message shows each option, REAL/DUMMY, size estimate, why N, any new dependency, the one-sentence what when there is no demo, and yes / no / change.
- **Given** an option that won't fit 600 lines and 5 files, **when** step 5 or 6 finds out, **then** it stops and asks: cut it down, allow more, or drop it.
- **Given** built or revised options, **when** step 6 runs, **then** every option with a page is opened in its own tab, and each run command, an output excerpt and the REAL/DUMMY parts are shown.
- **Given** an approval and a save answer other than "don't save", **when** step 7 runs, **then** the README and the picked option's folder, and no other option, are copied to `<target>/prototypes/<nn>-<slug>/`.
- **Given** a prototype saved into a plan, **when** step 8 runs, **then** one old → new list is shown, and nothing in the plan changes before a yes.
- **Given** the run ends, **when** step 9 runs, **then** `$TMPDIR/cross-prototype/<slug>/` is deleted.

## Rules
- `SKILL.md` has Non-Negotiables at the top, then steps 1–9 as on slide 2, each with GOALS and STEPS, the same shape as `skills/cross-research/SKILL.md`.
- `SKILL.md` names and announces 📖 the five principles in plan `how` Q20.
- No file mentions `cross-prototype-chef`, and `agents/cross-prototype-chef/` does not exist.
- The deeper look with `/cross-research` is written in step 3 and marked off.
- 🟡 (unsure) The README template has exactly the lines on slide 5, in that order.
- Each plan non-negotiable N1–N9 and N12–N17 is stated in at least one of the four files:

| N | File(s) |
|---|---|
| N1, N2, N3, N4, N6, N8, N9, N12, N14, N15, N17 | SKILL.md |
| N5, N7 | SKILL.md, both playbooks |
| N13 | SKILL.md |
| N16 | both playbooks |

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-prototype` with an empty `Request:` | "Request: is required" and nothing else runs |
| A speed question ("which diff algorithm is fastest for plan versions?") | `shape-logic.md`, terminal output on one shared sample input |
| A behavior question ("what happens if the file changes twice in a second?") | `shape-logic.md`, a page with a "change file" button |
| A layout question ("where does the 'what changed' panel go in the Plan View?") | `shape-visual.md`, 3 options on copies of the Plan View page |

## Not shown in the demo
- The exact wording of each file. The slides show structure and rules only.
