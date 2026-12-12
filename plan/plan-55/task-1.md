# Sub-plan: Extra work only on green rounds

**plan-id:** 55  ·  **task-id:** 55.1  ·  **Date:** 2026-12-12  ·  **Status:** in progress


**depends-on:** none

**After this you can:** Open a red verdict and see `skipped: a Check failed` for the breaks and the hunt, with the judge's steps in that order.


## Goal
The judge starts no Non-negotiable break and no try beyond the Checks until its whole-layer run has ended and every failure is classified, and runs them only on a green round, defined once.

## Why
- **Why the user wants this:** Inherited from plan 55: the map "Faster, cheaper verification" wants to cut verification time and tokens with no lost catch; this Task removes work that is thrown away.
- **Why this result:** Plan 6 ran the same break 6 times because red rounds did it as "information only"; a project with old red tests needs a definition of green.
- **Why this approach:** The step order is the gate (plan 55 How).


## Out of scope
- Saving verdicts (55.2), the final verification's waits (55.3), the counts (55.4).
- Reusing a break from an earlier round.

## Permissions
- Inherited from plan 55's Permissions.


## Final State
In `agents/cross-judge-chef/AGENT.md`, the breaks are their own step after "Investigate every failure", step 4 waits for the layer's end, both the breaks step and the hunt's **When** use the one definition of green, and a red round's verdict reads `skipped: a Check failed` on both lines, as the Verdict Format in `handle-verification.md` and the example in `docs/plan-files.md` allow.

### Final Verification
- `plan/plan-55/task-1-demos/01-judge-order.spec.md`: the behaviors, rules and examples of this Task. Playbook: spec.
- `plan/plan-55/demos/01-a-run-before-and-after.html`, moments 1, 2 and 3.
- The judge's `## Steps`, read in order, put "Run the whole layer" (with "wait for its completion notice before any later step; start no break and no try while it runs"), Compare, Run every failing Check once more, Classify, Investigate, then "Break every Non-negotiable", then "Look beyond the Checks".
- The "Break every Non-negotiable" item keeps every phrase `test/cross_execute/test_plan_34_task_2_review.py` reads, and that Check passes.
- Green is defined once and both the breaks and the hunt point to it: no failure left except proven old problems with `needed: no`; a Check open only as `needs-human` counts as passed.
- The Verdict Format's `Breaks` line allows `skipped: a Check failed`, and its `Beyond the Checks` line names that reason; `docs/plan-files.md`'s verdict example matches.
- On a green round the steps ask for every break and try they ask for today (the same minimums: every Non-negotiable covered, at least two tries, one new).


## Current Delta
- `AGENT.md:47`: breaks inside step 6, before classify (7) and investigate (8), gated only by "once every Check passed".
- `AGENT.md:37`: step 4 runs the layer with no wait before later steps.
- `AGENT.md:54`: the hunt skips on a `problem` the verdict doesn't have yet.
- `handle-verification.md:40`: `Breaks` has no skipped form.


## How 
- Move the "Break every Non-negotiable" bullet and its "Breaking a skill" sub-bullet out of step 6 into a new numbered step after step 8, named **Break every Non-negotiable**; renumber the later steps and every reference to a step number in the file.
- Its first sentence: "At a Task's own verification and at the final verification, once every Check passed (see below), and never while the layer run of step 4 is still going: …", then the existing text.
- Define green in one sentence placed in the new step and referenced from the hunt's **When**.
- Step 4 gains: "Wait for the run's completion notice before any later step. Start no break and no try beyond the Checks while it runs."
- Verdict Format: `Breaks:` "…, or `skipped: a Check failed`, or none"; `Beyond the Checks:` example reason `a Check failed` kept.

### How out of scope
- A hook or script gate.


## Context
- [how] Decided by the agent under the user's yes to all recommendations.


## Other Specs
- Other sections of `AGENT.md` (Old problems, Reviewing, PR review, tester) unchanged.
