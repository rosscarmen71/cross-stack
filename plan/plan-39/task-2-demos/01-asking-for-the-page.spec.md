# Spec: Asking for the page

What `01-asking-for-the-page.html` shows: the chat's answer when the user asks to see their tests, in each case.

## Behaviors

- **Given** a one-set project with a Run Record and no change since, **when** the user says "show me my tests", "what's tested?", "open the picture of my tests" or the like in any chat, **then** the `show-tests` skill runs `show-layer`, the page opens, and the answer is one line: "Your tests in <project>, as of their last run (<when>): <n> things you approved · ✓ <n> work · ✗ <n> broken · ? <n> don't know · ◉ <n> need your eye. Opened: <path>".
- **Given** files changed since the run, **when** the user asks, **then** the same line adds "<n> files changed since then, so it may be out of date; say "run my tests" to update."
- **Given** a one-set project with no Run Record, **when** the user asks, **then** the page opens with every thing "not run yet", and the line gives the run command.
- **Given** a project filed by plan, **when** the user asks, **then** no page opens, and the line says the tests are still filed by plan and names the plan that moves them.
- **Given** a project with no Verification Layer, **when** the user asks, **then** no page opens, and the line offers `/cross-verification` with a yes/no.
- **Given** the user asks to run the tests ("run my tests"), **when** the skill answers, **then** it runs the Layer File's `Run all` command first and then opens the page. Only an explicit ask runs anything.

## Rules

- The answer is one message of at most 3 lines. The page holds the rest.
- `show-tests` is a part, not a door: any chat may use it when the user asks, and it never offers itself.

## Examples

| Input | Expected output |
|-------|-----------------|
| "show me my tests" in Cross Skills after this plan | The first case of the demo |
| "show me my tests" in Evonics_Gym, still filed by plan | The "Filed by plan" case |

## Not shown in the demo

- The page itself (demo 01).
- The tool lines are shortened. The real chat shows Claude Code's own tool call.
