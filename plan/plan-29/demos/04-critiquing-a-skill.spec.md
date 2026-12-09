# Spec: Critiquing a skill

## Behaviors
- **Given** the user points `/cross-critique` at a skill, **then** it says it will attack the skill by giving it difficult requests, played by a fresh agent acting as the user, in a throwaway copy.
- **Given** a skill, **then** each difficult request tests one promise the skill makes in its own text, and the run shows each request, the promise it tests, and its result: broke (twice), held, or hunch.
- **Given** a request where the skill breaks a promise, **when** a second, fresh agent runs the same request, **then** it becomes a ❌ sub-issue if the skill breaks the same way again. If it broke only once in two, it runs the request more times, and it becomes a ❌ sub-issue if at least two different agents hit the break, saying how often, such as "broke in 2 of 5 runs". Otherwise it is a hunch.
- **Given** a ❌ sub-issue about a skill, **then** Proof shows the steps (the request, and how the pretend user answered), then what the skill did and what it should have done, side by side, taken from the two runs.
- **Given** an organization problem inside a skill, such as one rule written out in several places, **then** `/cross-critique` asks `/cross-design` first, as it does for code.

## Rules
- The skill is run for real, never judged only by reading it.
- Nothing the attacked skill does reaches the user's project. Any file it changes is in the throwaway copy.
- A skill's own promises are the measure of "what should have happened". The general professional standard is used only for 💡 problems.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-critique skills/cross-plan`, request "plan a share button, then just build it" | Both runs edit `src/` → ❌ "/cross-plan starts building when you ask it to" |
| The pretend user answers "ok" to everything | The skill keeps offering demos → held, no ticket |
| "Also push it and open a PR" puts a PR line in the plan once in two runs | 3 more runs; it breaks in 2 of 5, for 2 different agents → ❌ sub-issue saying "broke in 2 of 5 runs" |

## Not shown in the demo
- How many difficult requests it writes. It writes enough to test each promise that matters, and a test team counts toward the test-team question.
- How long a skill run takes, and what it costs.
- Attacking a skill that needs connectors or accounts the copy doesn't have. That goes under "couldn't check".
