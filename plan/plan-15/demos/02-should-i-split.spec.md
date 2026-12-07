# Spec: Should I split this?

## Behaviors
- **Given** an agent handed a piece of work, **when** the Claude Code install does not support nesting, **then** it does the work itself (flat) and tells the user once that nesting is off.
- **Given** Story 2: a tiny Task (1 line in 1 file) on an install that supports nesting, **when** the work has fewer than 3 independent pieces or is step-by-step (sequential) work, **then** the agent does it alone and starts no helpers.
- **Given** work with 3 or more independent pieces, **when** the agent is at depth 4, **then** it does the work alone, because an agent at depth 4 cannot start anyone.
- **Given** work with 3 or more independent pieces and an agent below depth 4, **when** 10 agents are already alive in the run, **then** it does the work itself instead of waiting for a slot.
- **Given** Story 1: a sub-chef handed a big Task (8 files in 3 areas), or a judge handed 40 Checks, below depth 4 with room for every piece (at most 5 children, free slots under 10 alive), **when** every piece can have its own files (or is read-only), **then** it starts one helper per piece (3 helpers that each touch only their own files; 4 read-only helpers with 10 Checks each), each helper gets its own file list and inherits every rule the agent is under, except that a judge or verification-chef started by a sub-chef runs under its own rules and only its verdict goes back to the sub-chef, while that judge's own helpers inherit the judge's read-only rules.
- **Given** work with 3 or more independent pieces, below depth 4 with room for every piece, **when** at least 3 pieces can have separate files and the rest would edit the same file, **then** it starts helpers only for the pieces with separate files, each with its own file list and every rule it is under, and does the shared-file pieces itself.
- **Given** work with 3 or more pieces, below depth 4 with room for every piece, **when** fewer than 3 pieces can have separate files (the rest would edit the same file), **then** it does the work alone, because it never splits parts that edit the same file.
- **Given** work with 3 or more independent pieces, below depth 4, with more pieces than the limit of 5 children or than the free slots, **when** every piece can have its own files, **then** it starts helpers up to the limit (grouping pieces where it helps), each with its own file list and every rule it is under, and does the rest itself without waiting for a slot.
- **Given** work with 3 or more independent pieces, below depth 4, with more pieces than the limit of 5 children or than the free slots, **when** at least 3 pieces can have separate files and the rest would edit the same file, **then** it starts helpers only for separate-file pieces, up to the limit, and does the shared-file pieces and any pieces left over itself without waiting.
- **Given** work with 3 or more pieces, below depth 4, with more pieces than the limit of 5 children or than the free slots, **when** fewer than 3 pieces can have separate files, **then** it does the work alone, because it never splits parts that edit the same file.

## Rules
- Every agent, judge and runner included, may start helpers when nesting is available.
- Split only when the work divides into 3 or more independent pieces that can each have separate files. Fewer than 3 independent pieces: do it alone.
- Never split step-by-step (sequential) work.
- The split rule covers Helpers only. Judges, Verification Handlers, sub-chefs, researchers and arena or interrogate agents are roles, started when their skill says so. "Separate files" applies only to Helpers that write. Every agent counts toward the ceilings.
- An agent at depth 4 cannot start anyone. The ceiling is at most 4 levels deep.
- At most 10 agents are alive at once per run. An agent never waits for a slot for a Helper: it does the remaining pieces itself. A role (a sub-chef, judge or Verification Handler) with no free slot waits for the next one, because its starter may not do its work.
- At most 5 children per agent. With more pieces than 5 (or than free slots), the agent starts up to the limit (grouping pieces where it helps) and does the rest itself.
- Every rule an agent is under passes to everything it starts, at every depth. One named exception: a judge or verification-chef started by a sub-chef runs under its own rules (it reads and runs Checks) and only its verdict goes back to the sub-chef; the judge's own helpers inherit the judge's rules (read-only).
- No two agents may edit the same file. Pieces that would edit the same file are not split apart; the agent that holds them does them itself.
- Each helper gets its own file list. Read-only helpers (such as a judge's) edit no files.
- If the Claude Code install does not support nesting, the agent works flat and tells the user once that nesting is off.
- Before a run the user sees an estimated agent count; a warning fires if the run goes past 2x the estimate, and the run keeps going.

## Examples
| Input | Expected output |
|-------|-----------------|
| Sub-chef gets a Task of 8 files in 3 areas; nesting on, depth 2, 10 slots free, areas share no file | 3 helpers, each with its own file list and the sub-chef's rules |
| Judge gets 40 Checks; nesting on, depth 2, 10 slots free | 4 read-only helpers with 10 Checks each |
| Tiny Task: 1 line in 1 file; nesting on | Done alone, no helpers |
| Task of 5 pieces: A and B both edit `config.json`, C, D, E have their own files; slots free | Helpers for C, D, E; A and B done by the agent itself |
| Work divides into 7 independent pieces with separate files; nesting on, depth 2 | 5 helpers (the child limit); the other 2 pieces done by the agent itself, no waiting |
| Work with only 2 independent pieces, or step-by-step steps | Done alone |
| Agent at depth 4 with divisible work | Done alone |
| Install without nesting | Done flat; user told once that nesting is off |

## Not shown in the demo
- The answers (is nesting on, current depth, free slots, which pieces share files) are given by the person walking the tree; the demo does not measure them. In a real run they come from the install, the agent's own depth, the run's live agent count and the file list of each part.
- "Room for all" and "room for some" are two answers; the exact count of helpers (N), and how pieces are grouped past 5, are not computed.
- The estimated agent count shown before a run, and the warning past 2x the estimate, are outside this tree.
- Rule inheritance at every depth is stated in the outcomes but not simulated down the levels.
- How the agent decides that a part is "worth an agent" (more than a trivial change) is a judgment, not a computed test.
- Nothing is repeated below the helpers: each helper walks this same tree for its own part.
