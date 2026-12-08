# Spec: After a chat ends without a verdict

## Behaviors
- **Given** a chat that was closed or crashed without a verdict, **when** the user never reopens it, **then** its versions are already deleted and nothing is kept.
- **Given** a chat that was closed or crashed without a verdict, and then reopened, **when** the user says yes to making the versions again, **then** they are built again and still have no verdict.
- **Given** a chat that was closed or crashed without a verdict, and then reopened, **when** the user says no to making the versions again, **then** nothing is kept.
- **Given** versions left behind because the whole computer stopped, as in a power cut, **when** `/cross-prototype` is next used, **then** the leftovers are deleted and nothing is kept.

## Rules
- Every ending without a verdict is the same: the versions are deleted and there is no note.
- A laptop going to sleep does not end the chat.
- A new chat never carries on with versions from another chat.
- Versions that another open chat is still using are never deleted.
- A reopened chat says the versions were deleted and offers to make them again. It says they may not come out exactly the same.

## Examples
| Input | Expected output |
|-------|-----------------|
| VS Code is closed at night and the same chat is reopened in the morning | "The versions were deleted when the chat ended. Do you want me to make them again?" |
| The chat crashes and is reopened | The same message |
| Chat 1 has versions open, and chat 2 runs `/cross-prototype` | Chat 1's versions still work |

## Not shown in the demo
- How it notices that a chat has ended or is still open.
