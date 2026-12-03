# Sub-plan: Write the playbook and pointers

**plan-id:** 3  ·  **task-id:** 3.2  ·  **Date:** 2026-12-01  ·  **Status:** done

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 3.1


## Goal
Write `skills/cross-plan/playbooks-demos/decision-tree.md` so that following it produces a correct tree demo from the template, and append the one pointer sentence to the three existing playbook lines that could claim tree-shaped requests.

## Why
- **Why the user wants this:** No reason given (inherited from the plan).
- **Why this result:** Inherited from the plan. One playbook for both tree styles gives cross-plan one choice to make, and one behavior per path keeps the tree verifiable.
- **Why this approach:** Inherited from the plan (ADR 0007). Agents copy the tested template instead of hand-building trees.

## Out of scope
- Changing `skills/cross-plan/templates/decision-tree-demo.html` (Task 3.1). If the playbook needs a template change, stop and report it.
- `skills/cross-plan/playbooks-demos/video.md` and `skills/cross-plan/SKILL.md`: untouched.
- The worked samples (Task 3.3).

## Permissions
- (From the plan.) Playwright (`playwright-core`, driving the installed Chrome) may be installed only outside the repo, in a temporary folder. The plan's work never adds `package.json`, `package-lock.json` or `node_modules` to the repo.


## Final State
`decision-tree.md` exists, follows `templates/playbook-demo.md` exactly, and tells an agent when to choose it and how to build, check and show a tree demo from the template. `spec.md:4`, `interactive-prototype.md:6` and `slides.md:4` each end with the pointer sentence, and nothing else in those files has changed.

### Final Verification
- **Demo:** `plan/plan-3/task-2-demos/01-playbook-and-pointers.spec.md` (made with the `spec` playbook, because a markdown playbook has no visual behavior). Every behavior, rule and example in it must hold.
- `decision-tree.md` has exactly the 5 sections of `templates/playbook-demo.md`, in order. **Verify by:** compare the headings against the template.
- Every rule in the global spec `plan/plan-3/demos/01-decision-tree-demo.spec.md` that concerns the playbook (when to use it, output, both tree styles, splitting above 12 leaves, one behavior per path, word-for-word copy) appears in `decision-tree.md`.
- `git diff` of `skills/cross-plan/playbooks-demos/spec.md`, `interactive-prototype.md` and `slides.md` shows only the appended pointer sentence on lines 4, 6 and 4. **Verify by:** `git diff --word-diff`.
- `git diff -- skills/cross-plan/playbooks-demos/video.md skills/cross-plan/SKILL.md` is empty.



## Current Delta
- `skills/cross-plan/playbooks-demos/decision-tree.md` does not exist.
- `spec.md:4`, `interactive-prototype.md:6` and `slides.md:4` do not yet have the pointer sentence.



## How 
- The pointer sentence, word for word: *If the logic branches (if this, then that, otherwise something else), use `decision-tree.md` instead.* It is appended to the end of each of the three lines (plan `how`).
- Match the wording style and length of the existing playbooks (`interactive-prototype.md`, `slides.md`, `video.md`).
- The self-check step: Playwright if available, otherwise walk by hand, and the counter must show `✓` (plan `how`).
- Behaviors are written once in the data block and copied word for word into the spec (plan `how`).

### How out of scope
- Rewording any other line of an existing playbook (user memory: edit only the lines that conflict).



## Other Specs
- `plan/plan-3/demos/01-decision-tree-demo.spec.md` (global spec).
- `skills/cross-plan/templates/playbook-demo.md` (required structure).
