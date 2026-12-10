# Spec: When a fix fails

The behaviors are copied word for word from the `tree-data` block of the attached tree, one per root-to-leaf path.

## Behaviors
- **Given** a failing part, **when** the builder has proof that it cannot be done (a command and its output), **then** it reports `needs-human` of kind `can't be done` with the proof, the user sees it in the chat right away, and no plan, Sub-plan or Check text changes.
- **Given** a fix, **when** the next verdict passes, **then** the builder goes on to the next Actionable Item.
- **Given** a fix, **when** the next verdict shows fewer failures or a different problem, **then** the fix is kept, its Tried line ends `kept`, and the same builder fixes on.
- **Given** a fix that did not help, undone and handed to a fresh builder, **when** two undone Tried lines rest on the same assumption, **then** the fresh builder tests that assumption with runtime evidence and adds the result as a Tried line before any third fix.
- **Given** a fix that did not help, undone and handed to a fresh builder, **when** something new is left to try, **then** the fresh builder's fix differs from every Tried line in the cause it addresses or in its approach.
- **Given** a fix that did not help, with nothing new left to try, **when** the part has not been planned another way yet, **then** the builder plans it a different way that keeps everything fixed, adds `replanned: …`, and builds it.
- **Given** a replanned part that failed too, **when** nothing new is left to try, **then** the builder reports `needs-human` of kind `dead end` with the whole Tried List, the user sees it right away, and every entry that does not wait for it keeps building.

## Rules
- This tree runs at every verification point whose verdict is `problem`, inside a Task (`handle-task.md` step 4.5) and in the final verification's fix loop (`handle-verification.md` step 6), where every fix is already made by a fresh Execution Sub-agent.
- There is no limit and no count anywhere on the way. A stuck part may use much more time and usage before the user hears about it (decision record 0033).
- Every fix starts by proving the cause with runtime evidence (`bug-fix.md` steps 1 and 2), before any of the questions.
- Every action adds one line to the Tried List, in the form `<n>. <what changed> · cause: … · assumption: … · judge saw: … · kept | undone`. Tests of an assumption and replanning add a line too.
- The handover after a failed fix uses plan 40's `handover` report and step 8 "When You Take Over", with the reason `failed fix`. Inside the final verification's fix loop, the next fix sub-agent is fresh anyway and gets the Tried List in its brief.
- A fix that reshapes something only to make a Check pass is judged a failed fix by the judge (plan 40), and goes down the "same failures" branch.
- "Right away" means the main agent sees the new record through `tools/run-questions wait` and shows it in the chat at once, not once nothing else can move.

## Examples
| Situation | Path |
|---|---|
| Fix 1 makes the discount right for $60 and still wrong for $50 | 3 |
| Fix 2, like fix 1, assumes prices are rounded too early, and changes nothing | 4 |
| After fix 3, a different idea is left: the threshold uses `>` | 5 |
| Every idea for drawing the chart with the planned library failed | 6 |
| Drawing it with the second way failed too, and nothing is left | 7 |
| The item needs a network call that `Permissions` forbid, and no other source exists | 1 |
| The verdict passes | 2 |

## Not shown in the demo
- What the user's chat looks like: slide 2 of `01-a-build-that-solves-problems.slides.html`.
- How long each fix takes.
