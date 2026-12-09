---
status: accepted
---

# Only a Verification Handler changes the Verification Layer

Changed by [ADR 0036](0036-checks-are-written-task-by-task-and-the-builder-adds-its-own-tests.md): builders now write `Builder Tests`, and the layer is written `Task` by `Task`. They still never see or change it.

During `/cross-execute`, the agents that write product code never read or edit the Verification Layer, the Coverage Map or the Evidence, and never write tests of their own. The layer is written from the plan in step 2, before any Task starts. If a piece of work later needs a change to the layer, it is handed to a fresh Verification Handler that changes nothing else. The rule is enforced by a hook on the agent definitions, not only by instructions. We chose this because agents measurably edit, weaken or special-case tests to make them pass, and telling them not to has almost no effect. Keeping the layer out of reach of the agent it grades removes the opportunity, and a judge that may read the code catches special-casing.

## Considered Options

- **The agent that writes the code may also change the tests when its work says so.** This is what most human teams do, but only with an independent reviewer checking the test changes. Without that reviewer, nothing stops an agent from fitting the Checks to its own code.
- **The layer is frozen during a run, and every change needs the user.** Safest, but every Task that legitimately touches the layer stops and waits for the user.
- **The Checks are hidden from the code-writing agent, with no other guard.** Research shows hiding the Checks almost removes cheating but makes honest work harder. We keep that rule but add the separate handler, so legitimate layer changes still happen during a run.

## Consequences

- Execution Sub-agents work without tests. They may run the app and use throwaway scripts that are never committed, and they learn whether their work is correct only from a judge's verdict.
- A Task whose breakdown includes a change to the layer needs one more agent, which does not count toward `Parallel entries`.
- The hook only works in Claude Code and only once the project folder is trusted. In other tools the written rules are the only guard.
- Extends ADR 0001 (Checks written red-first from the plan) and ADR 0003 (a fresh judge runs every verification).
