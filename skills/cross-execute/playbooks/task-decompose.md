# Task Decompose

## When To Use

Step 3 of `./handle-task.md`, every time an entry of work is broken into Actionable Items. It is never matched like an Execution Playbook.

## Steps

1. **Read** the Sub-plan's `How`, `Current Delta` and `Final Verification`, and the code in its file scope (`principle-decompose-tasks`). If you have not studied this code, run `how` on it first, and say so in your report; skip it for code you already know. (`principle-use-helpers-on-purpose`) If the `How` cannot be followed as written, repair the design: keep everything fixed (`./handle-task.md`, "Repairs"), add the repair as items, and say so in your report. Report `needs-human` only at a Dead End. The run never changes the plan. If the work is far larger than the Sub-plan describes, report `needs-human`. (`principle-shaping-or-settled-work`)
2. **Break the Task into Actionable Items.** Each has one outcome and is, ideally, a modular piece of code that could be tested on its own. It is one small commit or a few, and something you can see working by running the app or a throwaway script. Give each:
   * its outcome, in one sentence;
   * the files it touches, all inside the Task's file scope;
   * a mark if it changes the Verification Layer, such as a fixture the Sub-plan's `How` asks for. `./handle-task.md` step 4.1 hands such an item to a Verification Handler.
3. **Order them.** An item comes after every item it builds on. When several items build on nothing in common, their order does not matter.
4. **Place the verification points**, up front (`principle-incremental-verification`). A point goes after every item that should make one or more `final verification` items pass, and nowhere else: an item that is only groundwork gets none. Skip the point when only one item remains after it, since the Task's own verification follows that item anyway. For each point, list the `final verification` items expected to be met by then. No point is needed after the last item: the Task's own verification of the whole layer runs there anyway (`./handle-task.md` step 5.2).
5. **Check the list against the Sub-plan**, in both directions, before any code is written. Fill in this table with every `final verification` item, `How` line and `Current Delta` line of the Sub-plan:

   ```md
   | the Sub-plan asks for | done by |
   |---|---|
   | <`final verification` item, `How` line or `Current Delta` line> | <item> |
   ```

   * A row with no item: add an item for it, then redo steps 3 and 4.
   * An item that appears in no row: drop it, unless the request cannot really work without it. Then keep it, and list it under "Choices made" with why. (`principle-work-like-a-professional`)
6. **Return** the ordered list of Actionable Items, each with its outcome, files, layer mark and verification point, if it has one, and the table from step 5.

## Changing The List

The list is a working tool. When the work shows it is wrong, you may split, add or reorder items, inside the Sub-plan and the Task's file scope. Never drop what a row of the table asks for. After every change, redo steps 3 to 5 for the items not yet executed, update the to-do list, and note the change and its reason in your report.

**A Task that is two things.** When the work shows the Task is really two things that share no code, first ask whether two PRs would give the user anything different from what they approved. If the split changes what the user gets, stop and report `needs-human`, and ask. If not, split the Actionable Items into part `a` and part `b`, and the Sub-plan's `final verification` items with them, without changing the Task's goal or dropping any item. Part `b`'s branch, `cross/plan-<id>-task-<n>b`, is created from part `a`'s branch. Part `a`'s verification counts the Checks of part `b`'s items as `expected: unfinished work`, and part `a`'s PR names part `b` under `## Not included`. `./handle-task.md` step 5 then runs for part `a` and for part `b`, and opens PRs `<task id>a` and `<task id>b`. Say in your report, and in its notes for road map evolution, that the Task was split and which items each part holds.