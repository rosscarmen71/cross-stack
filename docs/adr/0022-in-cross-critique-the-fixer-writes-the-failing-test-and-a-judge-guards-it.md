---
status: superseded by ADR-0034
---

# In /cross-critique the fixer writes the failing test, and a judge guards it

ADR 0005 keeps tests away from the agents that write product code during `/cross-execute`. In a `/cross-critique` `Fix Round`, the agent that fixes a `Proven Break` also writes its failing test, because it follows pstack's bug-fix playbook, which lands the failing test before the fix. `/cross-critique` runs without a plan, so no Verification Layer is written up front for the fix to meet. The break's command, which another agent wrote and the main session re-ran, plays that part. Three things guard against a fixer fitting the tests to its own code: every test that passed before the round must still pass, a fresh read-only judge rejects any deleted or loosened test, and fresh attackers attack the fix.

## Considered Options

- **Hand every test to a Verification Handler, as in `/cross-execute`.** The same rule everywhere, but it replaces pstack's bug-fix method, which the user asked for, and adds an agent per break.
- **Check only that the earlier tests still pass.** Cheaper, but a loosened test still passes.

## Consequences

- A fix may add new tests outside the scope of the run. It may change no existing test and no other file there.
- ADR 0005 is unchanged and still holds for every `/cross-execute` run.
