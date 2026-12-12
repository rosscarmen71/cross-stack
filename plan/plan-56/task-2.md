# Sub-plan: A Handover before a long wait on you

**plan-id:** 56  ·  **task-id:** 56.2  ·  **Date:** 2026-12-12  ·  **Status:** in progress


**depends-on:** 56.1

**After this you can:** Answer a run's question an hour later and see `woke from the Handover note` in the road map, with the run carrying on.

## Goal
Before the Execution Agent ends to wait for the user, it writes a Handover note while its memory is warm; an answer or PR event 55 minutes or more later starts a fresh Execution Agent from it, which re-checks the branch and carries on; the cost section counts the wake-ups.

## Why
- **Why the user wants this:** Inherited from plan 56: the map "Faster, cheaper verification" wants verification cost and time cut with no lost catch; a third of the spend was agents re-reading their memory after waits.
- **Why this result:** waits over an hour cost $12.04 in plans 6–11, mostly the Execution Agent waiting for the user; even the 1-hour cache has expired by then.
- **Why this approach:** written before expiry, because a summary written after pays for everything again; structured and re-checked, because summaries can turn "unresolved issues into apparent conclusions"; reusing `continue` and the Handover word keeps one way to start a fresh Execution Agent.

## Out of scope
- Builders and Verification Handlers: they are already continued by a fresh agent after a wait on the user.
- Waits on child agents longer than an hour; the user's chat.

## Permissions
- Inherited from plan 56's Permissions.

## Final State
`agents/cross-execute-chef/AGENT.md` has the agent write `plan/plan-<id>/handover.md` last before every report that waits for the user, and, with `wake up` in its brief, read it, re-check and log the wake-up; `skills/cross-execute/SKILL.md` step 1.4 and step 3.2's "Continuing a run", and `playbooks/pr-events.md` "Noticing", pick resume or fresh by the 55-minute rule; `docs/plan-files.md` lists `handover.md`; the meter's cost section shows `Woke from a note: <n> · woke with no note: <m>`.

### Final Verification
- `plan/plan-56/task-2-demos/01-handover-note.spec.md`: an example `handover.md`, and the four paths: answer at 20 minutes (resume), at 3 hours (fresh, woke from the note), note missing (fresh, woke with no note), note disagrees with the queue file (records win). Playbook: spec.
- Moments 4, 6 and 7 of `plan/plan-56/demos/01-a-runs-waits.html`.
- The plan's items "The Handover note is written while warm", "55 minutes decides resume or fresh" and "A fresh agent re-checks before going on", word for word.
- Builder Tests on fixtures: the meter counts `woke from the Handover note` and `woke with no note` lines in `road map evolution`.
- The user's answer is in the queue file's `## Needs human` record before any resume or fresh start, as today.

## Current Delta
- `AGENT.md:31` and `SKILL.md:65`, `:255`, `pr-events.md:12` always resume the ended Execution Agent; no note is written before a wait, and no fresh agent re-checks the branch.

## How 
- Plan 56 How: "Handover note", "55 minutes", "Re-check on waking", "Meter lines" (wake-ups), "Non-negotiables".

### How out of scope
- A new tool for the 55-minute check: the main agent reads `written:` and runs `date`.

## Context
- [design] Designed twice; an Execution Agent that always ends and starts fresh after each batch was dropped (loses warm memory on short waits, pays a start-up each time).

## Other Specs
- The Glossary entry "Handover (changed)" in plan 56's New Words And Decisions.
