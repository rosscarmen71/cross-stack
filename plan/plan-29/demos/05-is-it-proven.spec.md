# Spec: Is a suspected problem proven?

## Behaviors
- **Given** a suspected break, **when** a second, fresh agent following the written steps hits the same break, **then** it is proven.
- **Given** a suspected break that a second agent hit only sometimes, **when** it is run more times and at least two different agents hit it, **then** it is proven, and the ticket says how often, such as "broke in 2 of 5 runs".
- **Given** a suspected break that a second agent hit only sometimes, **when** it is run more times and fewer than two different agents hit it, **then** it is a hunch.
- **Given** a suspected break, **when** a second, fresh agent following the written steps never hits it, **then** it is a hunch.
- **Given** a suspected organization problem, **when** /cross-design says it is really a problem, **then** it is proven, with /cross-design's one better way.
- **Given** a suspected organization problem, **when** /cross-design says it is fine, **then** it gets no ticket and is not a hunch.
- **Given** something that could be better, **when** a trusted source says what professionals do, **then** it is proven, with the source named.
- **Given** something that could be better, **when** no trusted source backs it, **then** it is a hunch.

## Rules
- `/cross-design` is asked only about organization problems, never about a plain bug.
- A hunch is one line on the parent ticket. "No ticket" after `/cross-design` says fine is not a hunch, and is not listed.
- Every proven problem then goes through the tree in `06-what-happens-to-a-proven-problem`.

## Examples
| Input | Expected output |
|-------|-----------------|
| "-3 eggs" blanks the list for both agents | Proven |
| A PR line lands in the plan in 2 of 5 runs, for 2 different agents | Proven, with "broke in 2 of 5 runs" |
| Two recipes with the same name merge once, then never in 6 tries | Hunch |
| Units copied into 6 files, and /cross-design says it is a problem | Proven, with "keep all units in one file" |
| A date helper shared by two parts, and /cross-design says it is fine | No ticket |
| Passwords stored as typed, backed by the OWASP Password Storage Cheat Sheet | Proven, with the source named |

## Not shown in the demo
- How the suspected problems are found: the 12 kinds of attack, `interrogate` and a test team.
- How many extra runs "only sometimes" gets. It runs enough to see whether two different agents hit it.
- While research is switched off, the trusted source comes from a quick look by the agent itself, never `/cross-research`.
