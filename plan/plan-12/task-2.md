# Sub-plan: Map page

**plan-id:** 12  ·  **task-id:** 12.2  ·  **Date:** 2026-12-06  ·  **Status:** writing in progress

**depends-on:** 12.1


## Goal
Build `map-view.html`, the page that shows a live map in the browser as the Plan View demo does.

## Why
- **Why the user wants this:** Inherited from the plan. The user's ideas are too big for one plan.
- **Why this result:** No reason given.
- **Why this approach:** A separate page leaves the plans' page untouched, and a copy inside the map's folder is served by the existing server without changing `/cross-plan`.

## Out of scope
- The demo's `Walk the map` bar and chat strip: they are demo controls.
- Editing a map from the page. It only shows.

## Permissions
- (From the plan.) Never install the new skill, agent or hook into `~/.claude`. The README explains how, and the user runs it when ready.
- (From the plan.) Every test uses a throwaway project. Never test on the real `plan/` folder, because the "too-big plan" path sets a plan to `discarded`.


## Final State
`skills/cross-map/tools/map-view.html` exists. Copied to `plan/map-<id>/index.html` and opened through the existing Plan View server, it shows that map and updates by itself.

### Final Verification
- **Demo:** `plan/plan-12/demos/04-cross-map-plan-view.html` (made with the `interactive-prototype` playbook). Everything above its bottom bar is the target look and behavior.
- **Spec:** `plan/plan-12/task-2-demos/01-map-page.spec.md`. What the prototype cannot show: real files, live updates and errors.
- **Non-negotiable:** nothing to install and no internet. **Verify by:** the page makes no request outside its own server.
- **Non-negotiable:** no change under `skills/cross-plan/`. **Verify by:** `git diff`.


## Current Delta
- No page shows a map. `skills/cross-plan/tools/plan-view.html` renders one Markdown file as text.
- `skills/cross-plan/tools/serve-plan.py` already serves any file under `plan/`, an `index.html` in a map's folder included (tested 2026-12-06).


## How
- One self-contained HTML file. It reads `map.md` and the ticket files next to it.
- Match the colors, fonts and layout of `plan-view.html`, in light and dark.
- Poll every 2 seconds, as the Plan View does.

### How out of scope
- Changing `serve-plan.py` or `plan-view.html`.


## Context
- None specific to this `Task`.


## Other Specs
- `plan/plan-12/demos/04-cross-map-plan-view.spec.md`, `plan/plan-12/demos/05-cross-map-walk.spec.md`.
