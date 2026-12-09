# Spec: A whole /cross-critique run, as a chat

## Behaviors
- **Given** the user types `/cross-critique <folder>`, **when** it starts, **then** its first reply names what it looks at (the folder and how many files use it), says it works on a throwaway copy, and says nothing in the project changes.
- **Given** the user types `/cross-critique` with nothing named and something has changed since the last commit, **then** it looks at what changed and whatever uses it.
- **Given** the user types `/cross-critique` with nothing named and nothing has changed, **then** it asks what to look at (a folder, a finished plan or everything) and starts nothing.
- **Given** a run that wants a test team, **when** it has read what it is looking at, **then** it says how many testers, why, and roughly how long, ends with "(yes/no)" and starts no tester until the user answers.
- **Given** the user says no to the test team, **then** it does one round of attackers on the same scope, says that this covers less, and the parent ticket names the parts that got only a light look.
- **Given** a run that needs no test team, **then** it starts without asking.
- **Given** the user asks in plain words for its job, such as "find everything wrong with my app", **then** Claude offers `/cross-critique` in one message that names what it works on, what the user gets, that it changes no code, and what it costs, ending with "(yes/no)".
- **Given** a run that ends, **then** the last chat message has the number of problems of each kind, the worst in one sentence, what it couldn't check, how many hunches there are, and the link to the parent ticket.
- **Given** a security risk a stranger could really use, on a public project, **then** the last message names the path of the private file in `critique/` and says it is not on GitHub.

## Rules
- While it works, the chat shows short progress lines: what it read, which attacks it is running, and what happened to each suspected problem (ticket, hunch, or /cross-design said fine).
- It never asks the user anything during a run except the test-team question.
- It never changes a file in the project outside `critique/`.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-critique src/shopping` (16 files) | Starts at once, ends with "3 problems worth fixing…", the worst, "couldn't check: another computer", 2 hunches, and the link |
| `/cross-critique everything` (412 files) | Asks "Start the test team?" with 8 testers, why, and "over an hour" |
| `/cross-critique` with nothing changed | "What should I critique: a folder, a finished plan, or everything?" |
| "can you find everything wrong with my app?" | A one-message offer of /cross-critique ending "(yes/no)" |

## Not shown in the demo
- The work itself: the attackers, the second agent, /cross-design and the test team are shown only as progress lines.
- How long a real run takes. The times in the demo are made up.
- A run that stops partway. Demo 1 shows its parent ticket.
- `/cross-mode` opening it as a step.
