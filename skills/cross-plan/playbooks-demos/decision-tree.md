# Demo Playbook: Decision Tree

## When To Use
* The final state is branching or decision logic: conditions that lead to different outcomes, such as agent logic, skill flows, routing rules, game AI or validation rules.
* It covers both tree styles. A **decision tree** is one pass from the root to one outcome, built from questions, answer-labelled branches, actions and outcomes. A **behavior tree** is a repeating agent, built from sequence, fallback, parallel and repeat control nodes, plus conditions and actions.
* Prefer it over a spec-only demo for such logic. It may sit alongside other demos, for example an interactive prototype for the UI plus a tree for the logic behind it.
* Not for linear flows with no branches. Use `slides.md` or `video.md` for those.

## Output
- **Files:** one self-contained `.html` file (all CSS and JavaScript inline, no external requests), plus its spec file. One tree per file.
- **Naming:** `<nn>-<slug>.html` and `<nn>-<slug>.spec.md`
- **Location:** `plan/plan-<id>/demos/` for global demos, `plan/plan-<id>/task-<n>-demos/` for a `Task`'s demos

## Creation Steps
1. List the branch points, answers and outcomes of the tree, based on `what` has been defined so far. For a behavior tree, list the control nodes (sequence, fallback, parallel, repeat), conditions and actions instead.
2. If the tree has more than 12 leaves, split it into smaller sub-trees, each its own demo (`01-…`, `02-…`) with its own spec file.
3. Copy the template `skills/cross-plan/templates/decision-tree-demo.html` to the demo's path. Never build the walk or tick logic by hand.
4. Fill in only the `tree-data` block, following the field guide in the comment above it. Write each behavior once, as Given/When/Then, in the `paths` entry next to its path. Never change the HTML, CSS or JavaScript around the block. Never edit the template itself. If it has a bug, stop and report it instead of patching the demo.
5. Open the file and check that the counter shows `✓`: "N root-to-leaf paths · N behaviors · 1 behavior per path ✓".
6. Walk every path. If Playwright is available, write a short script that clicks through each path; otherwise walk each one by hand. Each path must land on its outcome, with no page errors.
7. Write the spec file, following the `Spec File` section below, copying the behaviors word for word from the `tree-data` block. Check that the two lists match exactly.

## Show User Steps
1. Tell the user to click the demo's entry, `<nn>-<slug>`, in the Plan View.
2. Give the user a short numbered list of **things to try**: one walk per main branch, and clicking a behavior to light up its path.
3. Give the user the path to the spec file and summarize what it adds beyond the tree.

## Spec File
Has exactly one Given/When/Then behavior per root-to-leaf path (for a behavior tree, one per reachable set of condition results), and no behavior without a path. The behaviors are copied word for word from the `tree-data` block. Also covers what the tree cannot show: where the inputs come from, timing, and any behavior that was simplified. Follows the structure in `./playbooks-demos/spec.md`.
