# Spec: Close calls

## Behaviors
- **Given** a request with one sensible place and nothing depending on how it is done, **when** a skill that points to rule 1 handles it, **then** it treats it as Settled Work and just does it, even if it is new.
- **Given** a request with several sensible arrangements that other parts will depend on, **when** a skill that points to rule 1 handles it, **then** it treats it as Shaping Work and shows the tidiest way first, recommended.
- **Given** a bug whose cause is the design, **when** it is fixed, **then** the fix stays small, the cause is named, and a redesign is offered, starting only on a yes.
- **Given** mess the user did not ask about, **when** a skill notices it while shaping, **then** it mentions it in one line and changes nothing.
- **Given** 3 or more separate parts of real work, or 2 big ones, sharing no files with the shared choices made, **when** an agent that points to rule 2 plans them, **then** it gives them to helpers. Otherwise it does them itself.
- **Given** a quick lookup, **when** an agent needs it, **then** it does it itself. A big search is handed off.
- **Given** a change to nothing but wording, **when** it is done, **then** no fresh agent checks it. Any change to what a skill tells an agent to do gets one fresh agent.
- **Given** something the user judges themselves (a plan, a prototype), **when** it is done, **then** no fresh agent checks it first.
- **Given** a changed test, **when** a second fresh agent finds it checks less, **then** the change is undone and another agent redoes it.
- **Given** every test passes and the checker suspects a cheat, **when** it cannot prove it by running something, **then** the work passes with one line of notes. **When** it proves it, the work fails.

## Rules
- Each case's side follows from the rule text in demo 01, without extra rules.
- The build cases under rule 1 apply only once Plan: Builds that solve problems points /cross-execute to the rule.

## Examples
| Input | Expected output |
|-------|-----------------|
| "Let show-plan hide finished plans" | Settled: just done |
| "Let other skills see which plans are finished" | Shaping: tidiest way first |
| 40 tests in 6 independent batches | A helper for each |
| 5 tests in 2 small batches | Done by the agent itself |
| "teh" → "the" in a skill | No check |
| "ask the user" → "decide yourself" in a skill | One fresh agent |
| A test's time limit raised from 2 to 10 seconds to pass | Undone and redone |

## Not shown in the demo
- The cases are invented examples. They show how the rules judge, not real runs.
