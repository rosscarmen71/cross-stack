# Sub-plan: Build the tree template

**plan-id:** 3  ·  **task-id:** 3.1  ·  **Date:** 2026-12-01  ·  **Status:** done

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none


## Goal
Turn the approved prototype `plan/plan-3/demos/01-decision-tree-demo.html` into one tested, single-tree template, `skills/cross-plan/templates/decision-tree-demo.html`. The template supports every decision-tree and behavior-tree node type, and an agent fills it in by editing only its data block.

## Why
- **Why the user wants this:** No reason given (inherited from the plan).
- **Why this result:** Inherited from the plan. Walking a case checks outcomes while the full tree catches missing branches, and one behavior per path keeps the tree fully verifiable.
- **Why this approach:** Inherited from the plan (ADR 0007). Walking and ticking trees is easy to get subtly wrong, so it is built and tested once here instead of in every demo.

## Out of scope
- The playbook text `decision-tree.md` and the pointer sentences (Task 3.2).
- The two worked samples (Task 3.3).
- Keyboard-only use (a nice-to-have, not required).
- Tabs or several trees in one file.

## Permissions
- (From the plan.) Playwright (`playwright-core`, driving the installed Chrome) may be installed only outside the repo, in a temporary folder. The plan's work never adds `package.json`, `package-lock.json` or `node_modules` to the repo.


## Final State
`skills/cross-plan/templates/decision-tree-demo.html` exists. It is one self-contained HTML file whose only agent-editable part is a `<script type="application/json" id="tree-data">` block. Filled with any valid tree, it shows the whole tree, lets the user walk a case and click behaviors, computes the real paths from the tree, and flags any mismatch with the behaviors.

### Final Verification
- **Demo:** `plan/plan-3/task-1-demos/01-test-decision-tree.html` (made with the `interactive-prototype` playbook). The template filled with a 4-path support-ticket routing tree that uses question (2 and 3 answers), action and outcome nodes.
- **Spec:** `plan/plan-3/task-1-demos/01-test-decision-tree.spec.md`. Every behavior, rule and example must hold when the same data is put into the finished template.
- **Demo:** `plan/plan-3/task-1-demos/02-test-behavior-tree.html` (made with the `interactive-prototype` playbook). The template filled with a 5-path pull-request-bot tree that uses repeat, sequence, fallback, parallel, condition and action nodes.
- **Spec:** `plan/plan-3/task-1-demos/02-test-behavior-tree.spec.md`. Every behavior, rule and example must hold when the same data is put into the finished template.
- The template file differs from each test demo **only** inside the `tree-data` block. **Verify by:** a diff of the template against each test demo with that block removed.
- The data block format is: `title`, `style` (`decision` or `behavior`), optional `onFailure` (text shown when a behavior tree returns failure), `tree` (nodes with `id`, `type`, `label` using `|` for line breaks, `children`, and `answer` on a decision-tree child), and `paths` (each with `answers` and the behavior `text`). The template's data block ships with a small placeholder example and a comment above it that explains every field.
- The counter computes every real path by walking the tree itself (for a behavior tree, every reachable set of condition results). It shows `✓` only when each path has exactly one behavior and each behavior matches a path. Otherwise it turns red and names the number of paths without a behavior, behaviors without a path, and duplicates. **Verify by:** remove one behavior from a test demo's data and see the red count.
- Node text is never smaller than 11px at a 1280px-wide window. Sideways scrolling happens only in the tree area and only when the tree doesn't fit at 11px. **Verify by:** headless Chrome at 1280px measures the font size and scroll for both test demos.
- No external requests, no build step, works from `file://`, and no page errors, in current Chrome and Safari on macOS.
- Node colors follow `docs/images/`: amber pills for questions and conditions, blue for actions, green for outcomes, purple for control nodes.



## Current Delta
- `skills/cross-plan/templates/decision-tree-demo.html` does not exist.
- The approved prototype holds two hard-coded samples behind tabs, has no parallel node, and its counter only restates the behavior count. The test demos in `plan/plan-3/task-1-demos/` already show the target single-tree form, including parallel nodes and the real path counter. The template is that file with a placeholder data block.



## How 
- Build the template from the approved prototype (plan `how`): remove the tabs and samples, and load the tree from the `tree-data` JSON block.
- Agents copy the template and fill in only the data block. They never hand-build tree demos. (Plan `how`, non-negotiable.)
- Parallel nodes tick all of their children and succeed only if all succeed (plan `how`).
- Node colors follow `docs/images/` (plan `how`).
- Self-check with Playwright if it is available: walk every path of both test demos and check for page errors. Otherwise walk every path by hand (plan `how`).

### How out of scope
- Adding any library, framework or external request.



## Other Specs
- `plan/plan-3/demos/01-decision-tree-demo.spec.md` (the global spec) applies wherever it describes the page.
