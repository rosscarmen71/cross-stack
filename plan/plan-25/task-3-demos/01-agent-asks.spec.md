# Spec: Task 25.3: when an agent asks

## Behaviors
- **Given** an agent with a choice the plan already decides, **when** it follows the playbook, **then** the answer is to follow the plan.
- **Given** an open choice, **when** it follows the playbook, **then** it returns one answer, one line why, and the code-level sketch.
- **Given** an answer that would give the user something different from what they approved, **when** it returns, **then** it says so, so the asking skill can ask the user.
- **Given** `/cross-critique` asks, **when** it answers, **then** it says whether it is really a problem and, if so, one better way.
- **Given** the asking agent cannot start more agents, **when** it designs, **then** it designs twice on its own.

## Rules
- It writes no file and saves nothing.
- It never reaches the phases of `architect` that write code.

## Examples
| Input | Expected output |
|-------|-----------------|
| Builder: where should the rule for old sketch files live? | One answer, one line why, a sketch |
| /cross-critique: units in 6 files, problem? | Yes, keep them in one file the 6 use |

## Not shown in the demo
- The steps in other skills that ask it (their own plans).
