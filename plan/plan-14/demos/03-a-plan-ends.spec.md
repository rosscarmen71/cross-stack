# Spec: What happens to a plan's Checks when the plan ends or stops

## Behaviors
- **Given** a plan about to be marked done, **when** any Check for its own items is still red, expected red or quarantined (Q32), or any Check could not run (Q50), **then** it is not marked done and stays in progress; quarantined Checks of other plans do not block it but are listed.
- **Given** a plan whose own Checks are all green, **when** it is marked done, **then** its run-scoped guards are removed with their result kept in its history (Q30), its other Checks join the one suite on main when the plan merges, nothing in the suite is skipped forever, and its final record is written (Q33).
- **Given** a plan that changed or added Checks, **when** it is paused (Q28), **then** its Checks wait on its own branch, and when it resumes they are compared with main as it is then: changes that fit are combined and contradictions come to you.
- **Given** a discarded plan none of whose work was merged to main, **when** it is discarded, **then** main was never touched, so nothing needs undoing, and the plan's Checks never reach it.
- **Given** a discarded plan some of whose Tasks were already merged to main, **when** you leave that code in (Q31), **then** the Checks for the merged work stay as they are, because the behavior they check is still there.
- **Given** a discarded plan some of whose Tasks were already merged to main, **when** you also take that code out and no later plan built on its Checks, **then** the older Checks it changed or retired are restored and its new Checks are removed, each with a recorded reason.
- **Given** a discarded plan some of whose Tasks were already merged to main, **when** you also take that code out but a later plan already built on one of its Checks (Q31), **then** you are asked what that Check should say now.

## Rules
- The permanent suite has zero forever-skipped Checks.
- While a plan runs, its new and changed Checks live on the plan's own branch (Q29). `main` never holds a Check for work that is not built, and never holds a run-scoped guard.
- The Checks follow the code (E2, Q31): a plan's Check changes reach `main` together with the work they check, and leave with it.
- Every done plan has a final record:
  ```
  Plan A — done 2026-12-14
    Items: 12 → all proven by green Checks
    Changed older Checks: 2 (plan 2 ×2) — approved in plan review
    Retired: 1 (plan 3: "Plan View polls every 2 s")
    Missed impacts: 1 (plan 2 ≥2-ideas)
    Guards: 3, passed throughout, removed
    Quarantined (other plans'): 0
  ```

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan 2's guard "no other files change" when plan 2 is done | Leaves the suite; plan 2's record says "passed throughout, removed" (today it stays and skips forever: 25 such Checks on 2026-12-03) |
| Plan A edits plan 2's demo-loop Check, pauses 3 weeks; plan B changes the same Check and finishes | On resume plan A's edit is re-checked against main: fits → combined; contradicts → you are asked |
| Plan A is discarded after editing 3 old Checks, nothing merged | The 3 Checks on main were never changed |
| Only Task A.1 was run and merged, then plan A is discarded | A.1's Checks stay on main; Checks for A.2 and A.3 never reached it |
| As above, and A.1's code is taken out too | The older Check A.1 changed is restored |
| Plan A's own Check is quarantined as flaky | Plan A cannot be marked done |
| Chrome does not start, so some Checks could not run | Plan A cannot be marked done until they have run |
