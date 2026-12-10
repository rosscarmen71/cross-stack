# Sub-plan: Builders write their own tests, and the judge checks both

**plan-id:** 35  ·  **task-id:** 35.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 35.2

**After this you can:** build a sample plan and see Builder Tests in each Task's commits, both kinds in every verdict, and a hollow or deleted Builder Test sent back.
**Worth attacking:** a builder that grades its own work is what the honesty check exists to stop.

## Goal
The builder writes Builder Tests as `tdd` does, and reports them. A fresh judge runs them at every verification, sends back failing, hollow and weakened ones, and never lets them make up for a failing Check. Every guide tells the new story.

## Why
- **Why the user wants this:** the builder catches surprises that nobody could foresee, and a separate agent catches a builder that misunderstood the plan ([What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47)).
- **Why this result:** whoever made something never has the last word ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)). ADR 0036: "A fresh `Judge` runs both kinds, and checks that the `Builder Tests` are honest. Passing them never makes up for a failing `Check`."
- **Why this approach:** a test written first fails without the work. So a new Builder Test that passes on the code from before the Task proves nothing, and the judge can show that by running it there.

## Out of scope
- Looking for cheating in the code when every test passes, and trying what the tests did not ([Plan: Helpers and honest checking](https://github.com/rosscarmen71/cross-stack/issues/90)).
- What the PR says about the tests ([Plan: PRs you can review](https://github.com/rosscarmen71/cross-stack/issues/86)).

## Permissions
- Old Checks that freeze the text of a skill, agent or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
Rules 12 to 15 of `demos/01-one-run-task-by-task.spec.md` hold during a real build, slide 7's table is what the judge returns, and every guide says Checks are written Task by Task and builders write Builder Tests.

### Final Verification
- `plan/plan-35/task-3-demos/01-builders-and-the-judge.spec.md`: every rule, the practice runs and the guides. Made with the spec playbook.
- Rules 12 to 15 of `demos/01-one-run-task-by-task.spec.md`, word for word.
- Practice run 3 gives the verdict of each row of slide 7. (Must-have 3, Must-have 4)
- Practice runs 1 and 2: every Task branch has at least one Builder Test commit before its code commit for each Actionable Item that adds behavior, every verdict has the `Builder Tests` line, and every builder report has its `Builder Tests` line. (Must-have 5)
- Two judges on different models score runs 1 and 2 against the demo spec, and the user reads the results.
- No file of the stack says that a builder never writes tests. Each place that did now says it never writes, opens or runs a Check.
- Every guide in the file scope says Checks are written Task by Task, where it said they are written before any work. Old guards pass. (Must-have 6)

## Current Delta
- `skills/cross-execute/SKILL.md` L24. `playbooks/handle-task.md` L13 and the report (L84–95). `playbooks/bug-fix.md` L16. `playbooks/refactoring.md` L12. `playbooks/feature.md`: no tests.
- `playbooks/handle-verification.md` "Verdict Format" (L28–39). `agents/cross-judge-chef/AGENT.md` steps 4–7 (L28–31) run the layer only.
- `agents/cross-runner-chef/AGENT.md` L22. `agents/cross-execute-sub-chef/AGENT.md` L20 lists what the hook refuses.
- `docs/plan-files.md` L21 and L102. `README.md`, `docs/picking-a-skill.md`, `docs/skill-catalogue.md`, `docs/principles.md` and `.claude/skills/verify-cross-skills/SKILL.md` wherever they describe when Checks are written or what a builder may do.

## How
- `handle-task.md` L13 becomes: **Write Builder Tests, never Checks.** Rule 12, the Builder Tests place and its command from the brief, and that throwaway scripts still go in the scratch folder. The report gains `**Builder Tests:** <each file added or changed, with what it tests, or "none" and why>`.
- `handle-task.md` step 1's brief gains the Builder Tests place and command. The Execution Agent adds the place to every Task's file list, so `SKILL.md` step 3.2's "File lists" gains that sentence.
- `feature.md` gains one step before writing code: "Write a Builder Test for it first, as `../../tdd/SKILL.md` does, where a small fast one can reach it". `bug-fix.md` L16 becomes "Write a failing Builder Test first where a cheap one exists, as `tdd` does". `refactoring.md` L12 replaces "You never write tests" with "Existing Builder Tests are part of the pin: run them before and after".
- The verdict format gains the `**Builder Tests:**` line and the three new kinds. `cross-judge-chef` gains steps for rules 13 to 15, between running the layer and comparing.
- `SKILL.md` Non-Negotiable 3 ends "never open the layer and never write Checks. They write Builder Tests in the Builder Tests place (ADR 0036)". `cross-runner-chef` L22 becomes the same. `cross-execute-sub-chef` L20 mentions that the builder-tests command is allowed.
- Practice runs 1, 2 and 3, as the plan's `How` says.

### How out of scope
- Any change to `skills/tdd/SKILL.md`.

## Context
- [order] Last Task. It updates every guide.

## Other Specs
- The prepared branches of practice run 3: `all-builder-pass-one-check-fails`, `hollow-assert-true`, `deleted-earlier-builder-test`, `honest` (passes), and `guard-named` (a new Builder Test named `test_guard_times_unchanged` that passes before the Task: passes).
