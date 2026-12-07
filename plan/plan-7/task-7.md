# Sub-plan: The fix ladder

**plan-id:** 7  ·  **task-id:** 7.7  ·  **Date:** 2026-12-02  ·  **Status:** approved

**depends-on:** 7.3, 7.6

## Goal
Judge-found failures are fixed along the Fix Ladder by a fresh sub-agent per attempt, with every verdict saved, the Judge marking reshaping, re-breaks reverted, a ❌ PR when the ladder runs out, and `correct` with a `.C` PR for repeated mistakes.

## Why
- **Why the user wants this:** Inherited from plan 7: the user loves how pstack corrects problems and makes clean, minimal, non-sloppy decisions, and cross-execute doesn't reach that quality.
- **Why this result:** Inherited from plan 7. Past fixes reworded or reshaped work to fit Checks (`7ccb077`, `b9f836b`, `74342c2`, `e1a5d3a`).
- **Why this approach:** A fresh sub-agent per attempt doesn't defend its own earlier fix; the Judge already reads each diff, so checking for reshaping is one more verdict line.

## Out of scope
- How decisions inside a fix are recorded (Task 7.8).
- Docs (Task 7.9).

## Permissions
- None beyond plan 7's `permissions`.

## Final State
`bug-fix.md`, `handle-task.md` and `handle-verification.md` describe the ladder of global demo 03; `cross-judge-chef` adds the re-broken and reshaped lines; `SKILL.md` adds the end-of-run `correct` entry.

### Final Verification
- Demo `plan/plan-7/task-7-demos/01-fix-ladder-in-the-skill.slides.html` (+ `.spec.md`): today vs after, the verdict trail, `correct` and `.C`. Playbook: `slides`.
- Global demo `plan/plan-7/demos/03-fix-ladder.html` (+ spec): every path walked by a sample Task with planted faults.
- **NN · No Check weakened**, **NN · No reshaping to fit** (plan 7).
- The `Fix attempts` Run Setting still sets the number of attempts.

## Current Delta
- Gap 8: `handle-task.md:66-73` has the Task's own sub-agent fix with `why` and `architect` only, keeps a fix that causes a different failure (`:70`), and saves no failing verdicts; `bug-fix.md` lacks pstack's legitimacy question, fix-every-copy, no-reshaping and premise-test rules; no `correct`.

## How
- `bug-fix.md` takes pstack's missing rules (`poteto-mode/playbooks/bug-fix.md`, `principle-fix-root-causes`, `principle-attack-the-premise`) and the three rungs.
- `handle-task.md` and `handle-verification.md` spawn a fresh Execution Sub-agent per attempt and save every verdict as `verdicts/<task-id>-attempt-<n>.md`.
- `agents/cross-judge-chef/AGENT.md`: the verdict gains `Re-broken:` and `Reshaped only to fit a Check?` lines.
- `interrogate` adversaries run as `cross-runner-chef`; `blast-radius` from `skills/blast-radius`.

### How out of scope
- `swarm` and `figure-it-out` (not used).

## Context
- [fixes] Research found the real risk is fixes reshaped to match string Checks; no past fix weakened a Check.

## Other Specs
- Plan 7's non-negotiables apply.
