# Spec: cross-mode, several playbooks in a row

## Behaviors
- **Given** a request that needs several playbooks, **when** cross-mode replies, **then** it names them in order, shows which part of the request goes to which, and starts only the first.
- **Given** the first playbook has finished, **when** it hands back, **then** it shows its result and asks "Next: X. Go?", and nothing of X has started.
- **Given** that question, **when** the user says go, **then** X starts in the same session and works from the first playbook's result.
- **Given** that question, **when** the user changes what X should do, **then** cross-mode repeats the changed scope and asks "Go?" again.
- **Given** that question, **when** the user says stop, **then** X does not start and the first result stays in the chat.

## Rules
- There is one "Go?" between every two playbooks, however many there are.
- No answer is not a yes. cross-mode waits.
- Each playbook still gives its own full hand-back before the next one is offered.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-mode research how other tools route skills, then build it into cross-mode`, then `go` | research runs, "Next: build. Go?", then build starts with the findings |
| The same request, then `wait, only the first idea` | Repeats the smaller scope and asks "Go?" again |
| The same request, then `stop here` | build does not start |

## Not shown in the demo
- The video is a recording of `05-fake-session.html`. The findings and sources are invented, and nothing runs.
- Real timing. Research takes minutes, and "Some minutes later" stands in for that.
- The "only the first idea" and "stop here" answers, which can be clicked in `05-fake-session.html`.
- A playbook that fails partway, and requests that need three or more playbooks.
