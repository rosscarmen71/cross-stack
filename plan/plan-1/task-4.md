# Sub-plan: Diagrams

**plan-id:** 1  ·  **task-id:** 1.4  ·  **Date:** 2026-12-01  ·  **Status:** done

**depends-on:** none


## Goal
Show `/cross-research` and the Research Agent in the two diagrams that draw the skill and agent line-up, `pick-a-skill.svg` and `agents.svg`, by editing their functions in `docs/images/build.py` and regenerating.

## Why
- **Why the user wants this:** The docs must reflect every change made (plan `why`), and these two diagrams are the pictures the README and docs lean on for "which skill do I type" and "who starts whom".
- **Why this result:** Only these two diagrams show the line-up; the rest describe a `/cross-execute` run and would change for no reason.
- **Why this approach:** The repo's rule (`docs/README.md`) is that every SVG is drawn by `build.py`; hand-editing an SVG would be overwritten on the next run.

## Out of scope
- Every other diagram and function in `build.py`.
- Any new drawing primitive or node kind in `build.py`.
- Text in README or docs (Task 1.3).

## Permissions
- Inherited from the plan. Only `docs/images/build.py`, `docs/images/pick-a-skill.svg` and `docs/images/agents.svg` change.
- Task 1.4: if regenerating with `python3 docs/images/build.py` changes any SVG other than `pick-a-skill.svg` and `agents.svg`, restore those other SVGs to their previous content and say so in the report; never keep an unplanned diagram change.
- No new import, class or helper in `build.py`.


## Final State
`pick-a-skill.svg` has a fourth question, "Need findings with sources?", leading to a `/cross-research` command node. `agents.svg` shows a Research Agent node beside the Execution Agent, both started from "Claude in your session". Running `python3 docs/images/build.py` reproduces both files exactly; no other SVG differs.

### Final Verification
- `plan/plan-1/task-4-demos/01-diagrams.slides.html` (slides playbook): before/after sketches of both diagrams with the new nodes highlighted.
- `plan/plan-1/task-4-demos/01-diagrams.spec.md` (spec playbook): node texts, kinds and edges to add, and the checks.
- In `pick()`: a new `judge` node "Need findings with sources?" placed after "Just thinking: what is unclear?" in the question row, reached from `q3` with label "no"; a new `cmd` node `/cross-research` below it; edge from the question with label "yes". Existing nodes and edges unchanged.
- In `agents()`: a new `step` node "Research Agent\nanswers a Research Request" to the right of "Execution Agent", with a two-way edge from "Claude in your session". Existing nodes and edges unchanged.
- `python3 docs/images/build.py` runs with exit code 0 and `git diff --stat docs/images/` lists exactly `build.py`, `pick-a-skill.svg`, `agents.svg`.
- `git diff docs/images/build.py` adds no `import` line.
- Both SVGs open in a browser with no overlapping nodes or labels.


## Current Delta
- `docs/images/build.py` `pick()` (lines ~405–420): three questions `q1`–`q3`, commands `x`, `p`, `v`, `c`, `g1`–`g4`, muted notes `n1`, `n2`. No research node.
- `agents()` (lines ~254–271): nodes `you`, `chat`, `ea`, `vh`, `s1`, `s2`, `fj`, `j1`, `rn`, `j2`. No research node.
- The SVGs are the current output of those functions.


## How
- Edit only the two functions; use existing `d.n(...)` and `d.e(...)` calls and existing node kinds (`judge`, `cmd`, `step`).
- Shift grid columns only as needed to make room; keep the 11.5 / 12 font sizes.
- Regenerate with `python3 docs/images/build.py` from the repo root.

### How out of scope
- Any change to the `Diagram` class or to other diagram functions.


## Other Specs
- Plan non-negotiable: no new dependency; `build.py` keeps importing only `os` and `html.escape`.
