# Tree demos

Decision Tree demos: one self-contained `.html` file made from `skills/cross-plan/templates/decision-tree-demo.html`, whose only agent-editable part is `<script type="application/json" id="tree-data">`. A person opens it from disk and walks a case through the tree.

## Sub-features

- The whole tree drawn as SVG, one box per node, labels split on `|`.
- "Walk a case" card: one answer button per answer (`yes (success)` / `no (failure)` for behavior-tree conditions), the `Outcome:` line, the trail of answers, and "Start over".
- Highlighted path (thicker outline), ✓/✗ badges on ticked behavior-tree nodes, the red dashed outline on the node waiting for an answer.
- "Behaviors in the attached spec": one item per behavior; clicking one walks its path and marks it.
- The counter line `N root-to-leaf paths · N behaviors · 1 behavior per path ✓` (red with `✗ …` on a mismatch).

## How to get to it (user POV)

`open plan/plan-3/task-3-demos/01-cross-plan-revision-loop.html` (any tree demo), in a 1280px-wide window.

## Driving it with test/helpers/tree_demo.py

```
python3 - <<'PY'
from test.helpers import tree_demo as td
f = "plan/plan-3/task-3-demos/02-task-agent-loop.html"
tree = td.Tree(td.data(open(f).read()))       # independent model: paths, ticked nodes, outcome text
with td.TreePage(f) as page:                  # headless Chrome, 1280x900, file://, page errors captured
    page.answer("yes"); page.answer("no")     # buttons by visible text
    p = page.probe()
    print(td.outcome_of(p), td.highlighted(p), td.badges(p), p["counter"], p["minFont"], p["treeScrolls"], p["errors"])
    page.screenshot("test/evidence/manual/tree.png")
PY
```
To check the template itself, fill it with a test demo's data: `td.fill(template_html, demo_html)`, save it, open it.

## Gotchas

- Labels repeat (several `→ Sequence`), so compare highlighted labels and badges as multisets, not by name.
- Before any answer, a behavior tree already shows the nodes ticked on the way to its first condition; "Start over" returns to that state, not to "nothing highlighted".
- Safari is not driven: `safaridriver` needs "Allow Remote Automation" switched on by a person.
