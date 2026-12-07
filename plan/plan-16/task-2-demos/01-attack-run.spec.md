# Spec: From scope to proof

## Behaviors
- **Given** a resolved scope, **when** the attack is planned, **then** the chat shows the number of bundles and attackers before any attacker starts.
- **Given** more than 20 attackers, **when** the attack is planned, **then** the run waits for the user's yes. On no, nothing is attacked or changed.
- **Given** 20 attackers or fewer, **when** the attack is planned, **then** it starts without asking.
- **Given** a part of the scope, **when** its Attack Areas are chosen, **then** the six "always" areas and `Other` are attacked, and each of the six "triggered" areas is either attacked or skipped with a one-line reason.
- **Given** a claimed break, **when** the main session re-runs its command in a clean copy and it fails again, **then** it is a Proven Break.
- **Given** a claimed break, **when** it does not fail again, **then** it is an Unproven Item that says so. It is not dropped.
- **Given** several attackers find the same break, **when** the report is written, **then** it is listed once.
- **Given** an attack that needs a live outside service, pushing, sending a message or a file outside the attacker's copy, **when** the attacker reaches it, **then** it is not run and its cell is `⚠` with the reason.
- **Given** a break that involves a secret, **when** it is shown in the report or chat, **then** at most the first 4 characters of the secret appear.
- **Given** the run ends for any reason, **when** the user looks at the project, **then** the attackers' copies are gone and, without `fix`, only the new report file was added.

## Rules
- At most 10 agents run at once.
- Every proof in the report is self-contained: it includes any script it needs, and runs after the attackers' copies are deleted.
- The report follows `plan/plan-16/demos/01-example-report.spec.md`, and the end of the run follows `plan/plan-16/demos/05-end-of-run-tree.html`.
- An attacker that fails or times out leaves its cells blank unless another attacker covered them, and a blank cell makes the run incomplete.

## Examples
| Input | Expected output |
|-------|-----------------|
| 12 bundles, 1 of them changed, no scope typed | 3 + 11 = 14 attackers; starts without asking |
| 12 bundles, `whole` | 36 attackers; waits for yes |
| A claim whose command works fine when re-run | Unproven Item: "did not fail when re-run" |

## Not shown in the demo
- The files, breaks, counts and outputs are made up.
- The planted-break test, which the Verification Layer holds (plan non-negotiable 8).
