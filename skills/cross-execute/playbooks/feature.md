### Feature

## When To Use
The Actionable Item adds behavior that does not exist yet.

## Steps

**You own the design. Plan, review, verify.** Build it yourself, or hand separate parts to helpers as `handle-task.md` step 3 says (`principle-use-helpers-on-purpose`).

1. Trace the affected subsystem.
2. Follow the shape the plan settled. If the plan left open a design choice that other parts depend on, read `../../cross-design/SKILL.md` and follow its `playbooks/when-an-agent-asks.md` yourself, then build its answer. Never redo a design the plan settled. (`principle-shaping-or-settled-work`)
3. Write the throughput checkpoint as four todo items. A dimension that genuinely does not apply (single file, no fan-out) keeps its item with `n/a: <reason>` rather than being dropped:
   - **Blocking first steps.** Gates run before fan-out.
   - **Independent workstreams.** Disjoint files, services, or layers parallelize. Shared writes serialize.
   - **Shared mutable state.** Default to splitting the target (the **separate-before-serializing-shared-state** principle skill). Serialize only for real invariants.
   - **Smallest safe decomposition.** If one agent is best, name why.
4. Write a Builder Test for it first, as `../../tdd/SKILL.md` does, where a small fast one can reach it: one small test in the Builder Tests place, run it and see it fail, and commit it. Changes only to wording get none.
5. Write the code, yourself or through helpers, with a specific scope (file paths, named data shape and its organizing structure per **principle-model-the-domain**, a state machine over scattered booleans, a table/registry over branching, a typed model over repeated shape assumptions, chosen before you write logic, and success criteria).
When the implementation admits multiple valid shapes (error handling, abstraction layer), delegate via the **arena** skill instead so the runners surface the alternatives and the cross-judge guards the pick. Mandatory: no skip-with-reason escape, and Laziness Protocol does not override it (the gain is review separation, not lines saved). Give each runner its output folder inside your scratch folder.
Surgical edits, re-ground against the source for upstream-derived files. Port shared-primitive improvements to all consumers on your file list and verify each. A consumer outside it is `needs-human`. Commit liberally.
6. Verify on the matching surface by running the app or a throwaway script. This is not proof: the next judge's verdict is. "Inconclusive" or wrong-surface is not a pass. Flag it.
7. Rebase into small, ordered commits. Never rewrite a commit a judge has verified.
   Use the **sequence-verifiable-units** principle skill, building, verifying, and committing each small unit before the next.
8. If the design is contested, `interrogate` before your next verification. Settle what it leaves open as `handle-task.md`, "Choices", says and note it in your report.

**Report**, in the notes for `road map evolution` (`handle-task.md` step 5.4): what you built, what you chose and why, the throughput checkpoint, open decisions. Tables for design alternatives.