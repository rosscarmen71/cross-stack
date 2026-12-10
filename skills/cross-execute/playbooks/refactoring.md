### Refactoring

## When To Use
The Actionable Item changes the structure of code without changing its behavior.

## Steps

**You own the contract. The structure changes. The behavior does not.** Distinct from Feature, which adds behavior, and Bug fix, which corrects it.

If the cleanup reveals a missing feature or a real bug, split it out and ship the structural change first against the pinned contract. A redesign is allowed, but name it and route to Feature. Large or cross-cutting structural work does not fit in one Actionable Item: split it into more items (`./task-decompose.md`, "Changing The List"), or report `needs-human` when it goes beyond the Sub-plan. This playbook is the focused-to-medium change.

1. Pin the behavior contract first. Trace the affected subsystem to learn the contract, then pin current behavior before any structure moves: the pin is the latest passing verdict on your branch, and you get a new one ("Run A Verification" in `./handle-verification.md`) only if code changed since it. Also capture the behavior with a throwaway script or a run of the app, saved in your scratch folder. Existing Builder Tests are part of the pin: run them before and after. Never write, open or run a Check. Type check and lint are not a pin.
2. Name the structure the code is missing per **principle-model-the-domain**. Boring code stays when the shape is already clear and local. The reshape must delete branches or invalid states, not add indirection.
3. Name the target shape. State what the module layout, types, and call graph should be if built today (**principle-foundational-thinking**, **principle-redesign-from-first-principles**). If the plan left the target shape open and other parts depend on it, ask `/cross-design` as `feature.md` step 2 says, before the move.
4. Subtract before you add. Delete dead code, collapse one-caller wrappers, drop redundant validators, and remove orphan references before introducing the new shape (**principle-subtract-before-you-add**). The smallest change that reaches the target shape ships (**principle-laziness-protocol**). A speculative cleanup that "might help" gets reverted.
5. Move in small behavior-preserving steps, each keeping the pin green. For API reshapes, migrate every caller and delete the old API in the same wave (**principle-migrate-callers-then-delete-legacy-apis**). A caller outside your file list is `needs-human`. No compatibility shims, no parallel old-and-new paths. Spot-check every rename against the actual files. Renames silently miss usages in strings, prose, and back-references. Make the mechanical edits, yourself or through helpers for separate files (`principle-use-helpers-on-purpose`), with a specific scope (file paths, the names being moved, the behavior to hold).
6. Prove behavior is unchanged on the real artifact, not "it compiles" (**principle-prove-it-works**). For larger reshapes, run an equivalence check: a script that diffs old-vs-new outputs, a recorded baseline replayed against the new code, or a smoke run on the matching surface. Then get a judge's verdict, after step 8's commits are in order: every Check that passed in the pin still passes.
7. Confirm the change is worth keeping. The success measure is reduced reader load (**principle-minimize-reader-load**). If the diff does not lower reader load somewhere, revert it.
8. Rebase into small ordered commits, before you ask for step 6's verdict and never after it. A subtraction commit, then the reshape, then any follow-on cleanup. Shape them with the **sequence-verifiable-units** principle skill, so each behavior-preserving slice stays green before the next.

**Report**, in the notes for `road map evolution` (`handle-task.md` step 5.4): the structure that changed, the pin you held it against, the equivalence proof, the reader-load delta, what was committed and what got reverted. No new behavior.