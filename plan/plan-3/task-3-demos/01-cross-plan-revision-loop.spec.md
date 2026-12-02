# Spec: cross-plan step 1.3: Revision Loop

## Behaviors
- **Given** the user is satisfied with the demos and has been offered at least 2 new demo ideas, **when** they say "enough", **then** cross-plan moves on to step 1.4.
- **Given** the demos from step 1.2 have been shown, **when** the user says they are not satisfied, **then** cross-plan asks what they want changed, asks what does not reflect the intended final state, runs `/grill-what` on both answers, adds any reasons to "why this result", updates the demo, shows it again and repeats from step 1.
- **Given** the user is satisfied with the demos and has been offered at least 2 new demo ideas, **when** they pick another, **then** cross-plan builds it with steps 1–3 of 1.2, shows it and repeats from step 1 to revise it.
- **Given** the user is satisfied with the demos and has been offered at least 2 new demo ideas, **when** they only say "ok", "yeah" or "looks good", **then** the loop does not end and cross-plan offers new demos again from step 5.

## Rules
- The tree follows `skills/cross-plan/SKILL.md` §1.3, steps 1–6. Root question: "Is the user satisfied with the demos?" (step 1).
- On `no` (steps 2–4), in this order: "Ask what they want changed" → "Ask what does not reflect the final state" → "Run /grill-what on both answers" → "Add reasons to 'why this result'" → "Update the demo" → "Show the updated demo", then "↺ Repeat from step 1".
- On `yes` (step 5): "Offer at least 2 new demo ideas, each with its playbook", then the question "Another, or enough?" with three answers:
  - `enough` (step 6): "Go to step 1.4". This is the only path that leaves the loop.
  - `another` (step 5): "Build the picked idea with steps 1–3 of 1.2" → "Show the new demo", then "↺ Repeat from step 1".
  - `ok / looks good` (step 6): "↺ Repeat from step 5".
- The tree has 4 root-to-leaf paths and 4 behaviors, one per path. The page counter reads "4 root-to-leaf paths · 4 behaviors · 1 behavior per path ✓".
- The behaviors above match the `tree-data` block of `01-cross-plan-revision-loop.html` word for word (with `<b>`/`<code>` there in place of `**` and backticks here).

## Examples
| Input | Expected output |
|-------|-----------------|
| Walk `no` | Path through all 6 actions to "↺ Repeat from step 1"; behavior 2 highlighted |
| Walk `yes` → `enough` | Outcome "Go to step 1.4"; behavior 1 highlighted |
| Walk `yes` → `another` | Path through "Build the picked idea with steps 1–3 of 1.2" and "Show the new demo" to "↺ Repeat from step 1"; behavior 3 highlighted |
| Walk `yes` → `ok / looks good` | Outcome "↺ Repeat from step 5"; behavior 4 highlighted |
| Click behavior 4 | The path `yes` → `ok / looks good` lights up |

## Not shown in the demo
- Where the answers come from: the user's replies in chat to the explicit questions of steps 1 and 5. "enough" also stands for any explicit equivalent, such as "no more demos". "ok / looks good" stands for every reply that approves a demo without ending the loop ("ok", "yeah", "looks good", approving one demo).
- The `/grill-what` interview itself, which may take many questions, is shown as one action.
- "Another" builds each idea the user picks; picking several is shown as one pass per idea.
- The plan fields filled along the way that do not change the flow: the `context` section, and the optional `out of scope` and `permissions` fields named in the step's GOALS.
- Timing: the loop has no time limit or round limit. It runs until the user says "enough".
