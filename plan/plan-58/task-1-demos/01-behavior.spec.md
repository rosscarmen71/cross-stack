# Spec: 58.1 · The final check is marked

## Behaviors
- Given a check-in, a Task's own verification and the final verification in a one-Task test project whose Layer File echoes the variable, the three Run Records show `check-in`, `task` and `final`. (skill run: /cross-execute)
- A layer run started without the variable (by hand) behaves as today; Checks that ignore it run as today.
- `cross-verification/SKILL.md` names the variable, its three values and that a project may ignore it.

## Rules
- Every layer run a judge starts carries `CROSS_VERIFICATION_RUN` set to `check-in`, `task` or `final`, so a project's Checks can tell the last check before a PR from the others.

## Examples
See the global demo named in this Task's Final Verification; its Examples table is this Task's.

## Not shown in the demo
- Implementation details, decided in the plan's `how`.
