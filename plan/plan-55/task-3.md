# Sub-plan: The final verification waits for your answer

**plan-id:** 55  ·  **task-id:** 55.3  ·  **Date:** 2026-12-12  ·  **Status:** in progress


**depends-on:** 55.2

**After this you can:** See the final verification wait in the queue while a question the PR waits for is open.


## Goal
Every `needs-human` record that the ship entry waits for also holds the final verification, unless it is already running or done; `news` holds nothing.

## Why
- **Why the user wants this:** Inherited from plan 55: the map "Faster, cheaper verification" wants to cut verification time and tokens with no lost catch; this Task removes work that is thrown away.
- **Why this result:** Plan 6's final verification ran 19 minutes on a result decided by Q2; the user chose every question the PR waits for (option B), not only `older behavior`.
- **Why this approach:** One rule on the existing `waits-for` mechanism (plan 55 How).


## Out of scope
- The judge (55.1, 55.2).
- Questions the final verification itself raises: it becomes `needs-human` as today.

## Permissions
- Inherited from plan 55's Permissions.


## Final State
`SKILL.md` step 3.2 has one rule putting every ship-held `Q<k>` into the final verification's `waits-for`, and the three places that write such records point to it.

### Final Verification
- `plan/plan-55/task-3-demos/01-final-waits.spec.md`: the behaviors, rules and examples of this Task. Playbook: spec.
- `plan/plan-55/demos/01-a-run-before-and-after.html`, moment 5.
- `SKILL.md` step 3.2 says: whenever a `needs-human` record goes into the ship entry's `waits-for`, its `Q<k>` goes into the final verification's `waits-for` too, unless the final verification is already `running` or `done`.
- The `older behavior` sentence (`SKILL.md:230`), "A Check of something the project no longer has" (`old-problems.md:81`) and "Can't run, needed" (`old-problems.md:85`) each send their record to that rule.
- A `news` record is put in no `waits-for`.


## Current Delta
- `SKILL.md:131,183,230`: the final verification waits for entries only; `older behavior` holds the ship entry only.
- `old-problems.md:81,85`: `dead end` and `only you` records go to the ship entry's (and Tasks') `waits-for` only.


## How 
- Add the rule next to the `older behavior` sentence in step 3.2, and change the three places to name both entries by pointing to it. No new mechanism.

### How out of scope
- Holding Tasks or other entries for questions (unchanged).


## Context
- [what] User chose B in round 1: every question the PR waits for.


## Other Specs
- Step 3.2.1's "The final verification starts only when every entry it waits for is `done`" now also covers its `Q<k>`s being answered.
