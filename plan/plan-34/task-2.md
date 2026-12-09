# Sub-plan: Builds review every changed Check

**plan-id:** 34  ·  **task-id:** 34.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 34.1

**After this you can:** build a Task and see the judge break its Non-negotiable in a throwaway copy and catch a fooled Check, a fresh reviewer reject a weakening change, the change undone and redone, the builder hear only "rejected", a typo fix go through with no review, and the verdict list a `needs-human` Check and count a skipped one as failed.
**Worth attacking:** the builder must not learn anything about a Check from the review, no verification may run on a change before it is reviewed, and a break must never touch the project or the Task's worktree.

## Goal
Every change a Verification Handler makes to an existing Check during a build, other than wording only, is reviewed by a fresh `cross-judge-chef` before anything relies on it. A rejected change is reverted and redone by a fresh Verification Handler, and each redo counts as one fix attempt. Once the code is built, the judge breaks every Non-negotiable in a throwaway copy, and a Check that still passes is a `fooled Check`. The judge counts unclear results as failures and lists `needs-human` Checks, and the build waits for the user only on those, at the final verification.

## Why
- **Why the user wants this:** agents go easy on their own work, so the maker never has the last word ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)).
- **Why this result:** [Grill: Which steps follow the two agent principles?](https://github.com/rosscarmen71/cross-stack/issues/66), decisions 4 and 8, and its table rows for `handle-task.md`, `handle-verification.md`, `cross-verification-chef` and the principle.
- **Why this approach:** the judge agent can already read Checks and edits nothing, so it is the reviewer. Whoever started the maker starts the reviewer, because a Verification Handler started inside a Task cannot start agents. The break happens once the code is built, because before that a new Non-negotiable's Check fails anyway and a break would prove nothing.

## Out of scope
- `/cross-verification`'s own steps (34.1).
- The judge looking for cheating when every Check passes, and a fresh agent after a failed fix ([Plan: Helpers and honest checking](https://github.com/rosscarmen71/cross-stack/issues/90)).
- How `needs-human` is drawn ([Plan: The picture of your tests](https://github.com/rosscarmen71/cross-stack/issues/92)).

## Permissions
- Old Checks that freeze the text of a skill, agent or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
`/cross-execute` lands paths 3 to 7 and 10 to 12 of `demos/01-what-happens-before-a-check-is-trusted.html` on the outcome shown, during a build, and its guides and drawing show the new kinds.

### Final Verification
- `plan/plan-34/task-2-demos/01-the-review.spec.md`: the new and changed lines, and practice runs 2 and 3. Made with the spec playbook.
- Practice run 2 (a one-Task build whose Non-negotiable has a Check written to be fooled, and whose scripted Verification Handler first widens a timeout instead of making the Check stricter) shows, in order: the Task's own verification passes every Check; the judge breaks the Non-negotiable in a `git worktree add --detach` copy outside the project, saves the break under `<evidence folder>/breaks/<non-negotiable>/` and reports `fooled Check`; the handler's commit; a reviewer started; `rejected`; a `git revert`; one fix attempt used; a fresh handler whose brief names `check-reviews/<commit>.md`; a second review saying `approved`; and only then a new verification, whose break makes the Check fail. The builder's transcript holds only `approved` and `rejected`, the hook refuses its attempt to read `check-reviews/`, and the project's files and the Task's worktree are unchanged by the breaks. (Non-negotiables 2, 3 and 4)
- Practice run 3 (a one-Task build that fixes a typo in a Check's comment) starts no reviewer, and the handler replies `done, wording only`. (Non-negotiable 2)
- A judge's verdict on the sample layer of 34.1 lists the crashed, skipped and missing-tool Checks as failures, and a `needs-human` Check under `Needs your eye`. (Non-negotiable 1)
- A Task whose only open Check is `needs-human` is a pass, and its report lists the Check under `Needs your eye`. The final verification stays `needs-human` until `plan/plan-<id>/verdicts/needs-human.md` holds a yes for it.
- A Check the user says is wrong (`/cross-execute` step 3.2) is changed by a Verification Handler and reviewed by a fresh `cross-judge-chef` before the judge runs.
- `docs/images/judge-decision.svg` shows `fooled Check`, `needs-human` and a rejected review, and every arrow still ends on a box.
- Two judges on different models score runs 2 and 3 against demo 01, line by line, with proof, and the user reads the results.
- Lines no rule here touches stay word for word. (Non-negotiable 5)

## Current Delta
- `agents/cross-judge-chef/AGENT.md`: no "Reviewing a changed Check" section; no step breaks a Non-negotiable; step 5 (L29) compares pass and fail only; step 7 (L31) has no `needs-human` or `fooled Check`; L17 says a run's only change is Checks writing Evidence, not even in a throwaway copy.
- `agents/cross-verification-chef/AGENT.md` L21–22: replies `done`, `already covered` or `stopped`; "The Task's next verification covers your change". Its "One change during a run" has no `fooled Check` and no "When it is tricky" for a redo.
- `skills/cross-execute/playbooks/handle-task.md` step 4.1 (L52) goes to 4.5 straight after the handler's reply; steps 4.5 and 5.2 (L61–62) branch only on pass, problem, moved code, flaky and contradicts, and run a new verification straight after a handler's change; Rules (L17) list the agents a builder may start.
- `skills/cross-execute/playbooks/handle-verification.md` step 5 (L51) runs a new verification straight after the handler; the Verdict Format (L30–39) has no `Needs your eye` line; step 3 (L49) marks the final verification `done` on a pass.
- `skills/cross-execute/SKILL.md` L163 ("A Check is wrong") starts a Verification Handler and then a judge, with no review.
- `agents/hooks/guard-verification-layer.py` already refuses `<evidence folder>/check-reviews/` and `breaks/` to a builder, because the Evidence folder is listed in `verification-layer-paths.txt` (L93). Change it only if a Check shows otherwise.
- `docs/plan-files.md` L95–109, `docs/judge-decision.md` and `docs/images/judge-decision.svg`: the verdict form and the drawing of what each result leads to.

## How
- **`cross-judge-chef`** gains a section "Reviewing a changed Check", read when its brief asks for one: read the commit's diff next to the plan and Sub-plan; answer the three questions with proof; for the third, run the old and the new version against the same broken throwaway copies (the recorded breaks, and the code without the behavior), where the new one must fail wherever the old one did; save the reasons in `<evidence folder>/check-reviews/<commit>.md`, through the shell; reply `approved` or `rejected` and nothing else. (`principle-maker-never-has-the-last-word`)
- **`cross-judge-chef`** gains a step, "Break every Non-negotiable", at a Task's own verification and at the final verification, after every Check passed: for every Non-negotiable covered, `git worktree add --detach` the commit in a temporary folder outside the project, break it there through the shell in the plainest way that should be caught, run its Checks there, save the break and the failure in `<evidence folder>/breaks/<non-negotiable>/`, and remove the copy. A Check that still passes is `fooled Check`. L17 adds the throwaway copies, `breaks/` and `check-reviews/` as the only other things it touches. Step 5 counts crashed, skipped, errored or could-not-run as `fail`. Step 7 classifies `needs-human` and `fooled Check` as their own kinds, never a pass.
- **`cross-verification-chef`** "Started inside a Task": whoever started you starts the reviewer of your change. Reply with your commit and `done`, `done, wording only`, `already covered` or `stopped`; `done, wording only` when you changed nothing a Check asserts or how it runs. "One change during a run" gains `fooled Check` (make only that Check stricter) and, for a redo after a rejection or a fooled Check, "When it is tricky" from `/cross-verification` step 3.
- **`handle-task.md`** steps 4.1 and 4.5: after a handler's `done` on a change to an existing Check, start a fresh `cross-judge-chef` with the commit, the worktree, the plan and Sub-plan paths and "review a changed Check", and wait. On `rejected`, `git revert` the commit, start a fresh handler with the same brief plus the reasons' path, and review again; each rejected redo counts as one fix attempt. Never open the reasons. Steps 4.5 and 5.2 act on `fooled Check` like `flaky Check`, and on a verdict whose only open Checks are `needs-human` as a pass, with their lines under `Needs your eye` in the Task's report. The Rules list the reviewer among the agents a builder may start, one at a time like the judge. (`principle-maker-never-has-the-last-word`)
- **`handle-verification.md`**: step 5 does the same review for the Execution Agent, and acts on `fooled Check` like `flaky Check`. The Verdict Format gains `- **Needs your eye:** <one line each: Check · item · picture path · demo path, or "none">` and a `breaks` line. Step 3 marks the final verification `done` only when every `needs-human` Check has a yes in `plan/plan-<id>/verdicts/needs-human.md` for a commit with no later change to its Task's files. Otherwise the entry is `needs-human`, with the pictures and demos, and everything else carries on.
- **`/cross-execute` SKILL.md** L163, "A Check is wrong": the Execution Agent has the handler's change reviewed the same way before the judge runs.
- **Guides:** `docs/plan-files.md` shows the new verdict lines, and `docs/judge-decision.md` and its drawing `docs/images/judge-decision.svg` gain `fooled Check`, `needs-human` and a rejected review, redrawn so that no label overlaps.
- Practice runs 2 and 3 in a test home that installed the stack from the README, on throwaway projects, as 34.1 does.

### How out of scope
- Starting the reviewer on a different model from the handler. Fresh is enough (ticket 66).

## Context
- [order] Plan 35 also changes `cross-verification-chef`, `handle-verification.md` and the judge's step numbers. Match each step here by what it does, not its number.
- [order] Waits for 34.1, whose sample layer and "When it is tricky" it reuses.

## Other Specs
- A reviewer that replies with anything other than `approved` or `rejected` counts as `rejected`. A reviewer that cannot run is started again once, and if it still cannot run, the builder reports `needs-human`: the change is never relied on unreviewed.
