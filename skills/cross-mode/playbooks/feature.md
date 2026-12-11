### Feature

**You own the design. Plan, review, verify.** Make it yourself, or hand pieces to `cross-mode-chef` helpers when that makes it clearly better [principle-use-helpers-on-purpose]. Stay in the lead.

1. `how` over the affected subsystem, except for a one-line change or code already studied in this chat.
2. Only when there is more than one sensible way to arrange the pieces and other parts depend on the choice, follow `../../cross-design/playbooks/when-an-agent-asks.md` with `Caller: /cross-mode` and the user's request as `Approved`; it runs `architect`. Otherwise skip it with the reason. If its answer changes what the user asked for, ask right away and keep building the rest [principle-shaping-or-settled-work].
3. Write the throughput checkpoint as four todo items. A dimension that genuinely does not apply (single file, no fan-out) keeps its item with `n/a: <reason>` rather than being dropped:
   - **Blocking first steps.** Gates run before fan-out.
   - **Independent workstreams.** Disjoint files, services, or layers parallelize. Shared writes serialize.
   - **Shared mutable state.** Default to splitting the target (the **separate-before-serializing-shared-state** principle skill). Serialize only for real invariants.
   - **Smallest safe decomposition.** If one worker is best, name why.
4. Write the code yourself, or hand it to a `cross-mode-chef` on the `feature, refactoring` role's model with a specific scope (file paths, named data shape and its organizing structure per **principle-model-the-domain**, a state machine over scattered booleans, a table/registry over branching, a typed model over repeated shape assumptions, chosen before the delegate writes logic, and success criteria). Pick each subagent's reasoning level and fast or standard speed for the job, per the Subagents section. When the implementation admits multiple valid shapes (error handling, abstraction layer, test structure), `arena` can surface the alternatives and its cross-judge guards the pick: use it when that clearly helps, and say why or why not. No "standing by" reply that waits on a nested agent. Comments per **Comments**. Surgical edits, re-ground against the source for upstream-derived files. Port shared-primitive improvements to all consumers and verify each. Commit liberally. Make the small choices yourself, and list each under `## Choices made for you`. You may add tests. Never change or delete an existing one: when the change alters what a test checks, `playbooks/broken-test.md` steps 3 and 4.
5. Verify on the matching surface as `## Working Rules` says. "Inconclusive" or wrong-surface is not a pass. Flag it.
6. Rebase into small, ordered commits.
   Use the **sequence-verifiable-units** principle skill, building, verifying, and committing each small unit before the next.
7. If the design is contested, `interrogate` before the PR, when it clearly helps.
8. Follow `playbooks/opening-a-pr.md`.

Code-coupled work (one feature, one migration) goes to a single owner with the checkpoint inline. That owner fans out internally after the blocking phase. Parent-level fan-out is for slices that produce independent artifacts (audits, cross-subsystem investigations, competing experiments). Rewrite the checkpoint at phase boundaries. Spawn a fresh owner rather than chaining interrupts.

**Reply:** what you built, what you chose and why, the throughput checkpoint, open decisions. Tables for design alternatives.
