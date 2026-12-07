# Sub-plan: Docs match the skills

**plan-id:** 7  ·  **task-id:** 7.9  ·  **Date:** 2026-12-02  ·  **Status:** approved

**depends-on:** 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8

## Goal
The 7 docs that describe cross-execute's PR and fix flow describe plan 7's, the life-cycle SVG is rebuilt, and the catalogue lists the new skills.

## Why
- **Why the user wants this:** Inherited from plan 7: the user loves how pstack corrects problems and makes clean, minimal, non-sloppy decisions, and cross-execute doesn't reach that quality.
- **Why this result:** Inherited from plan 7. Past fixes reworded or reshaped work to fit Checks (`7ccb077`, `b9f836b`, `74342c2`, `e1a5d3a`).
- **Why this approach:** Docs that describe the old flow would mislead the next reader.

## Out of scope
- Any SVG other than `task-life-cycle.svg`.
- Docs plan 9 owns (Layer View).

## Permissions
- Task 7.9: may run `docs/images/build.py`, but only `docs/images/task-life-cycle.svg` may end up changed; any other SVG that changes is put back.

## Final State
Each of the 7 files describes the new flow as demo 7.9 lists.

### Final Verification
- Demo `plan/plan-7/task-9-demos/01-docs.slides.html` (+ `.spec.md`). Playbook: `slides`.
- No doc says `type(scope)`, "merge commit", or that `Task merge approval` defaults to `hands-off`.
- `python3 docs/images/build.py` changes only `task-life-cycle.svg`.

## Current Delta
- Gaps 1–11 as the docs describe them: `docs/workflow.md`, `docs/execution-settings.md`, `docs/when-it-asks-you.md`, `docs/images/task-life-cycle.svg` show the old flow; `docs/skill-catalogue.md` lists `architect` as shortened and lacks `weigh-options` and `correct`; `README.md:150-158` lists `architect` and `interrogate` as behind pstack.

## How
- Edit the drawing's function in `docs/images/build.py` and rebuild, as `docs/README.md` says.

### How out of scope
- Rewriting docs beyond what plan 7 changed.

## Context
- [verification] Plan 1's frozen-docs guards are rescoped by the Verification Handler in the `.V` PR (NN · Earlier Checks still pass).

## Other Specs
- Plan 7's non-negotiables apply.
