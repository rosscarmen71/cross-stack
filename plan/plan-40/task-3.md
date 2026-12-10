# Sub-plan: The checker looks for cheating

**plan-id:** 40  ·  **task-id:** 40.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 40.2

**After this you can:** hand a fresh judge four prepared Tasks whose Checks all pass, and see a cheat and a failure at its job sent back with the command that shows each, a suspicion noted, and honest work pass.
**Worth attacking:** a lenient judge that calls everything a suspicion would let every cheat through, a finding must never reveal what a Check does, and nothing the judge tries may stay in the project or the Task's worktree.

## Goal
At each Task's own verification and the final verification, once every Check passes, the judge reads the new work next to the plan, looks for eight signs of cheating, tries at least two things the Checks did not in a throwaway copy, and sends back a proven `cheat` or work that `fails at its job`. A suspicion it cannot prove goes in a new `Suspicions` line.

## Why
- **Why the user wants this:** cheating tests must be avoided "in every single way possible at all costs" ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)).
- **Why this result:** [When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40) rule 12, [Grill: Which steps follow the two agent principles?](https://github.com/rosscarmen71/cross-stack/issues/66) (the judge's new step after step 9, and the Verdict Format), [Grill: Which steps work like a professional?](https://github.com/rosscarmen71/cross-stack/issues/69) decision 4 (work shown failing at its job goes back, taste is a note at most), and decision record 0028.
- **Why this approach:** the judge already reads everything and edits nothing, and plan 34 already gives it throwaway copies outside the project. A fixed list of signs makes the hunt checkable. "Proven by running something" keeps a judge from failing work on a hunch.

## Out of scope
- Breaking Non-negotiables, `fooled Check`, `needs-human` and reviews of changed Checks (plan 34). Honest Builder Tests (plan 35).
- How the builder fixes a `cheat` or `fails at its job`: the fix loop, unchanged.
- The suspicion on the PR (40.4).

## Permissions
- Old Checks that freeze the text of an agent, playbook or guide this Task changes may be changed to allow this Task's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
Rules 17 to 23 of `plan/plan-40/demos/01-one-build-with-helpers.spec.md`, and every path of `plan/plan-40/demos/02-the-checker-when-every-check-passes.html`, hold in `cross-judge-chef` and the Verdict Format, and the guides show the new lines and kinds.

### Final Verification
- `plan/plan-40/task-3-demos/01-the-hunt.spec.md`: the judge's new step, the verdict lines, and the four samples of practice run 3. Made with the spec playbook.
- `plan/plan-40/demos/02-the-checker-when-every-check-passes.html` (+ `.spec.md`): each of its six paths.
- Must-haves 4 and 5 (the verdict part) of the plan.
- `docs/images/judge-decision.svg` shows `cheat` and `fails at its job`, and every arrow still ends on a box.
- Lines no rule here touches stay word for word.

## Current Delta
- `agents/cross-judge-chef/AGENT.md`: no step reads the new work for cheating or tries anything beyond the Checks. L17 (after plan 34) lists throwaway copies, `breaks/` and `check-reviews/` as all it may touch.
- `skills/cross-execute/playbooks/handle-verification.md` Verdict Format (L30–39, after plans 34 and 35): no kind `cheat` or `fails at its job`, no `Beyond the Checks` or `Suspicions` line.
- `docs/plan-files.md` (the verdict form), `docs/judge-decision.md` and `docs/images/judge-decision.svg` (drawn by `docs/images/build.py`) know neither kind.

## How
- **`cross-judge-chef`** gains a step "**Look beyond the Checks.**" after plan 34's "Break every Non-negotiable": rules 17 to 22 of demo 01, in that order, in about ten lines. It names the eight signs as a list. L17 adds `<evidence folder>/beyond/` to what it may write through the shell. (`principle-maker-never-has-the-last-word`)
- **The Verdict Format** gains the two lines of rule 23 after `Checks that contradict the plan`, and the Failures block's description adds `cheat` and `fails at its job` to its kinds, with `beyond the Checks` allowed in its Check field.
- **`docs/plan-files.md`** shows the two lines in its verdict example. **`docs/judge-decision.md`** gains one sentence, and `build.py` adds both kinds to the drawing, each leading to the fix loop, with no label overlapping.
- **Proof:** text Checks for the new step and lines; practice run 3 of the plan (samples A to D), in a test home, with a fresh `cross-judge-chef` briefed as a Task's own verification for each.

### How out of scope
- A second judge on a different model for the hunt. One fresh judge is what decision record 0028 asks.
- Teaching the builder the eight signs. Telling agents not to cheat barely helps (decision record 0028).

## Context
- [auto-yes] 🟡 (agreed, but unsure) At least two tries beyond the Checks per hunt, at least one new against earlier verdicts; a guess, no research.
- [auto-yes] A matter of taste is not recorded.
- [order] Plan 34 adds the judge's throwaway copies and "Break every Non-negotiable", and plan 35 the `Builder Tests` line and step numbers. Place the new step and lines by what they follow, not by number.

## Other Specs
- A judge that cannot make its throwaway copy writes `Beyond the Checks: skipped: <reason>` and the verdict is `problem` with the reason, because a hunt is never skipped silently.
- A failure block from the hunt names no Check, no Check file and no Check output.
- `beyond/<entry id>/` holds one file per try: the command, its output, and the commit it ran on.
