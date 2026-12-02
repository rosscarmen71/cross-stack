# Sub-plan: Plan View tool

**plan-id:** 2  ·  **task-id:** 2.2  ·  **Date:** 2026-12-01  ·  **Status:** done

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none


## Goal
A shared renderer and server that show any plan or Sub-plan file rendered GitHub-style, demos inline, refreshing within 2 s, with Python 3 only.

## Why
- **Why the user wants this:** Plan mode keeps failing the user: they must elaborate constantly and rant to be understood; cross-plan claims to apply principles but does not act like it; demos and visuals are the user's preferred way to understand.
- **Why this result:** The user sees raw Markdown today and cannot see the demos or read the plan comfortably. The demo at `plan/plan-2/demos/02-rendered-plan.html` was approved as the target.
- **Why this approach:** One shared renderer so fixes reach every plan; a small custom server because `http.server` cannot serve a file outside the project; Python 3 is already required by the hook and `build.py`.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Opening it from cross-plan step 0 (Task 2.4).
- Highlighting changes, history, or a template pane.
- Non-macOS `open` support.

## Permissions
- Inherited from the plan: `build.py` must leave existing SVGs byte-identical (stop and ask otherwise); in `README.md`, `GLOSSARY.md` and `skills/cross-plan/SKILL.md`, add lines only, never delete or reword without asking.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`skills/cross-plan/tools/plan-view.html` renders the Markdown file named by its `?plan=` URL parameter (a path relative to the project root, e.g. `plan/plan-2.md` or `plan/plan-2/task-1.md`) with GitHub-style headings, lists, tables, blockquotes, inline code, links; embeds linked `.html` demos in iframes and images/videos inline; greys `<placeholders>`; polls the file every 2 s and re-renders on change. `skills/cross-plan/tools/serve-plan.py <project-root> [--port N]` serves the renderer from the skill folder and everything under `<project-root>/plan/`, reuses the port if already serving, and prints the URL to open.

### Final Verification
- `plan/plan-2/demos/02-rendered-plan.html` + spec (global demo, reused): the look and the refresh behavior.
- `plan/plan-2/task-2-demos/01-plan-view.spec.md` (spec playbook): the URL parameter, server behavior, and the Markdown constructs that must render.
- Rule: `python3 skills/cross-plan/tools/serve-plan.py . --port 8765` then editing `plan/plan-2.md` shows the change in the browser within 2 s without a reload.
- Rule: `?plan=plan/plan-2/task-1.md` renders a Sub-plan.
- Rule: no dependency beyond the Python 3 standard library; no Node or npm.



## Current Delta
- No renderer or server exists in `skills/cross-plan/`. The demo `02-rendered-plan.html` has a working renderer with the plan text embedded and a hard-coded fetch of `../../plan-2.md`; it must become path-parameterised and move to `tools/`.



## How 
- Seed `plan-view.html` from `plan/plan-2/demos/02-rendered-plan.html`; replace the embedded snapshot with the `?plan=` fetch.
- `serve-plan.py`: `http.server`-based handler that maps `/plan-view.html` to the skill folder and `/plan/...` to the project; standard library only.

### How out of scope
- Everything in the plan's `out of scope`.



## Other Specs
- Non-negotiables from the plan apply in full.