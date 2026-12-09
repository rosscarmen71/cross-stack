# Spec: /cross-critique and /cross-design hand off

## Behaviors
- **Given** the user opens `/cross-design` with a `/cross-critique` sub-issue, **then** it says it starts from that ticket, reads the ticket and only the code the ticket names, and does not search the whole project again.
- **Given** the user asks `/cross-design` about code that an open `/cross-critique` sub-issue covers, **then** its first reply links to that sub-issue and starts from it.
- **Given** the user asks `/cross-design` about code that a sub-issue they closed covers, and that code has not changed since, **then** it links to the closed ticket, says the user closed it and when, gives the same verdict, and asks whether to talk it through anyway.
- **Given** a session started from a ticket ends with the user agreeing to a design, **then** `/cross-design` adds one comment to that ticket with the agreed design: the picture and one line. It saves nothing else.
- **Given** `/cross-critique` runs into an organization question, **when** it asks `/cross-design`, **then** it gets back whether it is really a problem and, if so, one better way. A problem becomes a 🏗️ sub-issue with that way as its "A better way". "Not a problem" means no sub-issue.
- **Given** a plain bug, **then** `/cross-critique` does not ask `/cross-design`.

## Rules
- `/cross-critique` never makes a 🏗️ sub-issue without asking `/cross-design` first.
- `/cross-design` never contradicts an unchanged critique ticket without saying so and why.
- A session started from a ticket still ends on a picture plus a story, then "agree?", and offers `/cross-plan`, as plan 25 says.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-design` + the "Adding a unit means editing 6 files" ticket | "Starting from this ticket…", reads only the 6 files, gives 2 ways with the first recommended |
| `/cross-design are my units a mess?` with that ticket open | Links to the ticket and starts from it |
| The same, after the user closed the ticket and nothing changed | Links to the closed ticket and asks whether to go on |
| `/cross-critique` finds a date helper shared by two parts | Asks `/cross-design`, which says it is fine, so there is no sub-issue |

## Not shown in the demo
- How `/cross-design` finds a matching ticket. It reads the project's critique tickets, or `critique/` without GitHub.
- The rest of a `/cross-design` session, which plan 25 owns.
- A ticket whose code has changed since it was made. Then `/cross-design` looks again and says what changed.
