# Sub-plan: Make the two worked samples

**plan-id:** 3  ·  **task-id:** 3.3  ·  **Date:** 2026-12-01  ·  **Status:** done

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 3.2


## Goal
Prove the Decision Tree playbook by following it, step by step, to make two samples: a decision tree of cross-plan step 1.3 and a behavior tree of a Task-running agent loop. The user then approves both.

## Why
- **Why the user wants this:** No reason given (inherited from the plan).
- **Why this result:** Inherited from the plan. A playbook nobody has run might not produce anything usable, and a sample that misdescribes the skill is a bad first example.
- **Why this approach:** Inherited from the plan (ADR 0007).

## Out of scope
- Editing `decision-tree.md` or `templates/decision-tree-demo.html`. Problems found are reported, not patched.
- Any file outside `plan/plan-3/task-3-demos/`.

## Permissions
- (From the plan.) Playwright (`playwright-core`, driving the installed Chrome) may be installed only outside the repo, in a temporary folder. The plan's work never adds `package.json`, `package-lock.json` or `node_modules` to the repo.


## Final State
`plan/plan-3/task-3-demos/` holds `01-cross-plan-revision-loop.html` + `.spec.md` and `02-task-agent-loop.html` + `.spec.md`. Each was made by following the playbook, has a `✓` counter, matches `03-sample-contents.spec.md`, and is approved by the user.

### Final Verification
- **Demo:** `plan/plan-3/task-3-demos/03-sample-contents.spec.md` (made with the `spec` playbook, because a mockup in this folder would be confused with the real samples). Every behavior, rule and example must hold.
- Each sample differs from `skills/cross-plan/templates/decision-tree-demo.html` only inside the `tree-data` block. **Verify by:** a diff with that block removed.
- Sample 1 matches `skills/cross-plan/SKILL.md` §1.3, with no missing or extra branches or actions. **Verify by:** a step-by-step comparison.
- Each sample's spec `Behaviors` match its data block word for word. **Verify by:** a text diff.
- Every path walks to its outcome in headless Chrome with no page errors. Node text is at least 11px at a 1280px window.
- The user has approved both samples.



## Current Delta
- `plan/plan-3/task-3-demos/` has only `03-sample-contents.spec.md`. Neither sample exists.



## How 
- Follow `skills/cross-plan/playbooks-demos/decision-tree.md` `Creation Steps` in order for each sample, then its `Show User Steps` (plan `how`).
- Copy the template and fill in only the data block (plan `how`, non-negotiable).

### How out of scope
- Hand-building or restyling any part of the page.



## Other Specs
- `plan/plan-3/demos/01-decision-tree-demo.spec.md` (global spec).
