# Sub-plan: The "after" replay, counted

**plan-id:** 55  ·  **task-id:** 55.4  ·  **Date:** 2026-12-12  ·  **Status:** in progress


**depends-on:** 55.3

**After this you can:** Open `benchmark/plan-6-evonics.md` and see the plan 55 counts and the money, before and after.


## Goal
`tools/judge-counts` counts each fix in a replay, and one "after" replay of Evonics_Gym plan 6 with Tasks 55.1–55.3 is measured and counted beside plan 54's 3 "before" replays.

## Why
- **Why the user wants this:** Inherited from plan 55: the map "Faster, cheaper verification" wants to cut verification time and tokens with no lost catch; this Task removes work that is thrown away.
- **Why this result:** The user chose: done when the counts show each fix happening (Q3 A), one replay (Q4 A); the money is shown, never decides.
- **Why this approach:** Reading the files a replay leaves, as plan 54's meter does, so no agent counts its own work.


## Out of scope
- Any change to `tools/replay` or `tools/meter` (plan 54).
- More than one "after" replay.

## Permissions
- Inherited from plan 55's Permissions.


## Final State
`benchmark/plan-6-evonics.md` has an "after plan 55" line and a plan 55 counts table for the after and the 3 befores, and plan 55's done-rule holds.

### Final Verification
- `plan/plan-55/task-4-demos/01-counts.spec.md`: the behaviors, rules and examples of this Task. Playbook: spec.
- `plan/plan-55/demos/02-after-replay.html` and its spec.
- `tools/judge-counts <replay folder> [--before <folder> …] --write <benchmark file>` writes the plan 55 table: red verdicts with a break or try, runs of each break, verdicts given vs. verdict files, final verifications started under an open ship-held question, breaks per green round.
- On fixture replay folders in `builder-tests/fixtures/judge-counts/` (one shaped like plan 6 before, one after), its counts match hand counts.
- With a folder missing or a log unreadable it exits 0 and writes `not counted, because <reason>` for that count; it never prints a count that silently leaves something out.
- One replay ran with `tools/replay` at the Plan Branch tip with 55.1–55.3 merged, in `evonics-gym-replay`, and its `cost.md` is under `benchmark/plan-6-evonics/`. (skill run: /cross-execute)
- For that replay: red verdicts with a break or try = 0; verdicts given = verdict files; final verifications started under an open ship-held question = 0; breaks per green round ≥ the before middle value.
- The real Evonics_Gym repo and folder are unchanged (branches, PRs, issues, `git status`).


## Current Delta
- Nothing counts these things today; `benchmark/plan-6-evonics.md` holds plan 54's befores only.


## How 
- Python 3 standard library only, like `tools/meter`.
- Verdicts given: judge agents (`cross-judge-chef`) whose brief asks for a verification, from the session logs `tools/meter` reads. A before replay's files are counted by their old names (`<entry id>.md`, `V2-1.md`).
- Early final verifications: the start time of each final-verification judge against the answer times of the ship-held `## Needs human` records.
- Run the replay once; if it costs over $150, stop and ask (Permissions).

### How out of scope
- Changing how replays answer questions (plan 54).


## Context
- [what] User chose one replay and "counts decide, money is shown".


## Other Specs
- The counts table sits under plan 54's lines, headed `## Plan 55: judges' order and records`.
