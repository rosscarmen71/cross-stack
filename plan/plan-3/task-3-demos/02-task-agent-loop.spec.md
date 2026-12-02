# Spec: Task-running agent loop

## Behaviors
- **Given** no Tasks are left in the queue, **when** the agent ticks, **then** the loop stops.
- **Given** a Task is left, **when** it runs and verification passes, **then** the agent marks it done and repeats with the next Task.
- **Given** a Task is left and has been retried fewer than 2 times, **when** verification fails, **then** the agent retries the Task.
- **Given** a Task is left and has already been retried 2 times, **when** verification fails, **then** the agent asks the user.

## Rules
- The tree: Repeat → Sequence [condition "Tasks left in the queue?", action "Pick next Task", action "Run the Task", Fallback [Sequence [condition "Verification passes?", action "Mark Task done"], Sequence [condition "Retried fewer than 2 times?", action "Retry the Task"], action "Ask the user"]].
- When the whole tree returns failure, the outcome reads "Loop stops: all Tasks are done."
- Every other tick ends on the last action run, followed by ", then ↺ repeat with the next tick."
- The tree has 8 leaves, 4 root-to-leaf paths and 4 behaviors, one per path. The page counter reads "4 root-to-leaf paths · 4 behaviors · 1 behavior per path ✓".
- The behaviors above match the `tree-data` block of `02-task-agent-loop.html` word for word (with `<b>` there in place of `**` here).
- The tree is illustrative. It need not match `/cross-execute`'s real behavior.

## Examples
| Input | Expected output |
|-------|-----------------|
| Walk no | Outcome "Loop stops: all Tasks are done."; behavior 1 highlighted |
| Walk yes / yes | Outcome "Mark Task done, then ↺ repeat with the next tick."; behavior 2 highlighted |
| Walk yes / no / yes | Outcome "Retry the Task, then ↺ repeat with the next tick."; behavior 3 highlighted |
| Walk yes / no / no | Outcome "Ask the user, then ↺ repeat with the next tick."; behavior 4 highlighted |
| Open at a 1280px window | Node text 11px; only the tree area scrolls sideways |

## Not shown in the demo
- Where the inputs come from: "Tasks left in the queue?" reads the Task queue, "Verification passes?" is the verdict of a verification run, and "Retried fewer than 2 times?" reads a retry count kept per Task. The demo lets the walker answer each one by hand.
- The retry count itself and its reset when a new Task is picked are not drawn as nodes.
- Timing: each tick runs one Task to the end of its verification. How long a Task or a verification takes is not shown.
- Parallel nodes: this sample uses repeat, sequence and fallback only.
- What happens after "Ask the user" (waiting for the answer) is simplified to the end of the tick.
