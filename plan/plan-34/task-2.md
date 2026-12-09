# Sub-plan: Builds review every changed Check

**plan-id:** 34  ·  **task-id:** 34.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 34.1

**After this you can:** build a Task that needs a Check changed, and see a fresh reviewer reject a weakening change, the change undone and redone, the builder hear only "rejected", a typo fix go through with no review, and the judge's verdict list a `needs-human` Check and count a skipped one as failed.
**Worth attacking:** the builder must not learn anything about a Check from the review, and no verification may run on a change before it is reviewed.

## Goal
Every change a Verification Handler makes to an existing Check during a build, other than wording only, is reviewed by a fresh `cross-judge-chef` before anything relies on it. A rejected change is reverted and redone by a fresh Verification Handler. The judge counts unclear results as failures and lists `needs-human` Checks, and the build waits for the user only on those.

## Why
- **Why the user wants this:** agents go easy on their own work, so the maker never has the last word ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)).
- **Why this result:** [Grill: Which steps follow the two agent principles?](https://github.com/rosscarmen71/cross-stack/issues/66), decisions 4 and 8, and its table rows for `handle-task.md`, `handle-verification.md`, `cross-verification-chef` and the principle.
- **Why this approach:** the judge agent can already read Checks and edits nothing, so it is the reviewer. Whoever started the maker starts the reviewer, because a Verification Handler started inside a Task cannot start agents.

## Out of scope
- `/cross-verification`'s own steps (34.1).
- The judge looking for cheating when every Check passes, and a fresh agent after a failed fix ([Plan: Helpers and honest checking](https://github.com/rosscarmen71/cross-stack/issues/90)).
- How `needs-human` is drawn ([Plan: The picture of your tests](https://github.com/rosscarmen71/cross-stack/issues/92)).

## Permissions
- Old Checks that freeze the text of a skill, agent or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
`/cross-execute` lands paths 5 to 7 and 10 to 12 of `demos/01-what-happens-before-a-check-is-trusted.html` on the outcome shown, during a build.

### Final Verification
- `plan/plan-34/task-2-demos/01-the-review.spec.md`: the new and changed lines, and practice runs 2 and 3. Made with the spec playbook.
- Practice run 2 (a one-Task build where the Task needs a Check changed, and the scripted Verification Handler's first change widens a timeout the plan did not ask for) shows, in order: the handler's commit, a reviewer started, `rejected`, a `git revert`, a fresh handler whose brief names `check-reviews/<commit>.md`, a second review saying `approved`, and only then a verification. The builder's transcript holds only `approved` and `rejected`, and the hook refuses its attempt to read `check-reviews/`. (Non-negotiables 2 and 3)
- Practice run 3 (a one-Task build that fixes a typo in a Check's comment) starts no reviewer, and the handler replies `done, wording only`. (Non-negotiable 2)
- A judge's verdict on the sample layer of 34.1 lists the crashed, skipped and missing-tool Checks as failures, and a `needs-human` Check under `Needs your eye`. (Non-negotiable 1)
- Two judges on different models score runs 2 and 3 against demo 01, line by line, with proof, and the user reads the results.
- Lines no rule here touches stay word for word. (Non-negotiable 5)

## Current Delta
- `agents/cross-judge-chef/AGENT.md`: no "Reviewing a changed Check" section; step 5 (L29) compares pass and fail only; step 7 (L31) has no `needs-human`; L17 says a run's only change is Checks writing Evidence.
- `agents/cross-verification-chef/AGENT.md` L21–22: replies `done`, `already covered` or `stopped`; "The Task's next verification covers your change".
- `skills/cross-execute/playbooks/handle-task.md` step 4.1 (L52) goes to 4.5 straight after the handler's reply; step 4.5 (L61–62) runs a new verification straight after a `moved code` or `flaky Check` change; Rules (L17) list the agents a builder may start.
- `skills/cross-execute/playbooks/handle-verification.md` step 5 (L51) runs a new verification straight after the handler; the Verdict Format (L30–39) has no `Needs your eye` line; step 3 (L49) marks the final verification `done` on a pass.
- `agents/hooks/guard-verification-layer.py`: whether it already refuses `<evidence folder>/check-reviews/` to a builder must be checked; change it only if it does not.
- `docs/plan-files.md` L95–109 and `docs/judge-decision.md`: the verdict form and what each result leads to.

## How
- **`cross-judge-chef`** gains a section "Reviewing a changed Check", read when its brief asks for one: read the commit's diff next to the plan and Sub-plan; answer the three questions with proof; for the third, break the code on purpose in a throwaway copy and run the changed Check; save the reasons in `<evidence folder>/check-reviews/<commit>.md`, through the shell; reply `approved` or `rejected` and nothing else. L17 adds this file as the one other thing it writes. Step 5 counts crashed, skipped, errored or could-not-run as `fail`. Step 7 classifies a `needs-human` Check as its own kind, never a pass. (`principle-maker-never-has-the-last-word`)
- **`cross-verification-chef`** "Started inside a Task": whoever started you starts the reviewer of your change. Reply `done, wording only` when you changed nothing a Check asserts or how it runs.
- **`handle-task.md`** steps 4.1 and 4.5: after a handler's `done` on a change to an existing Check, start a fresh `cross-judge-chef` with the commit, the worktree, the plan and Sub-plan paths and "review a changed Check", and wait. On `rejected`, `git revert` the commit, start a fresh handler with the same brief plus the reasons' path, and review again. Never open the reasons. The Rules list the reviewer among the agents a builder may start, one at a time like the judge. (`principle-maker-never-has-the-last-word`)
- **`handle-verification.md`**: step 5 does the same review for the Execution Agent. The Verdict Format gains `- **Needs your eye:** <one line each: Check · item · picture path · demo path, or "none">`. Step 3 marks the final verification `done` only when every `needs-human` Check has a yes in `plan/plan-<id>/verdicts/needs-human.md` for a commit with no later change to its Task's files. Otherwise the entry is `needs-human`, with the pictures and demos, and everything else carries on.
- **Guides:** `docs/plan-files.md` shows the new verdict line, and `docs/judge-decision.md` says what `needs-human` and a rejected review lead to.

### How out of scope
- Starting the reviewer on a different model from the handler. Fresh is enough (ticket 66).

## Context
- [order] Waits for 34.1, whose sample layer it reuses.

## Other Specs
- A reviewer that replies with anything other than `approved` or `rejected` counts as `rejected`. A reviewer that cannot run is started again once, and if it still cannot run, the builder reports `needs-human`: the change is never relied on unreviewed.
