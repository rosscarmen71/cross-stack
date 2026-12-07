# Sub-plan: Map and ticket formats

**plan-id:** 12  ·  **task-id:** 12.1  ·  **Date:** 2026-12-06  ·  **Status:** in progress

**depends-on:** none


## Goal
Create the map and ticket templates, and one instruction file per tracker (GitHub Issues, local Markdown files) that says how to store, read and change a map there.

## Why
- **Why the user wants this:** Inherited from the plan. The user's ideas are too big for one plan.
- **Why this result:** No reason given.
- **Why this approach:** The user wants it to follow how Wayfinder works as much as possible, and Wayfinder keeps maps in the issue tracker.

## Out of scope
- A page of its own for showing a map: the issue tracker shows it.
- Deciding what the tickets are: charting belongs to Task 12.5.

## Permissions
- (From the plan.) Never install the new skill or hook into `~/.claude`. The README explains how, and the user runs it when ready.
- (From the plan.) Every test uses a throwaway project. Never test on the real `plan/` folder, because making a map from an existing plan sets that plan to `discarded`.


## Final State
`skills/cross-map/templates/map.md`, `skills/cross-map/templates/ticket.md`, `skills/cross-map/trackers/github.md` and `skills/cross-map/trackers/local.md` exist. An agent that follows one tracker file can do everything in the Task's spec, in any project.

### Final Verification
- **Spec (the demo):** `plan/plan-12/task-1-demos/01-map-and-ticket-formats.spec.md` (made with the `spec` playbook). What each tracker file must let an agent do. The result is text, so a spec is its demo.
- **Non-negotiable:** nothing is deleted. **Verify by:** reopen and re-decide a ticket; the first answer is still in it.


## Current Delta
- `skills/cross-map/` is an empty folder, and the project has no tracker instructions.


## How
- On GitHub, the map is an issue, its tickets are sub-issues, blocking uses GitHub's own dependencies, and a claim assigns the ticket to the user.
- Whether a ticket is ready is worked out from its state, its blockers and its claim, never stored.
- The user accepts that two chats starting at the same instant could claim the same ticket.

### How out of scope
- Any script, database, server or package.


## Context
- None specific to this `Task`.


## Other Specs
- `plan/plan-12/demos/08-cross-map-map-file.spec.md` (the file format).
