# Spec: What is kept and deleted, step by step

## Behaviors
- **Given** versions A, B and C, **when** B is picked, **then** B and the note are saved on the side branch and checked, then pushed if the project is on GitHub, and only then are all the temporary files deleted.
- **Given** versions A, B and C, **when** B is picked without keeping the code, **then** only the note is saved, and then all the temporary files are deleted.
- **Given** versions A, B and C, **when** all are rejected, **then** only the note is saved, and then all the temporary files are deleted.
- **Given** versions with no verdict, **when** the chat is closed or crashes, **then** they are deleted within 10 seconds and nothing is saved.
- **Given** versions left behind because the whole computer stopped, **when** a new prototype is started, **then** the leftovers are deleted.
- **Given** a pick, **when** it cannot be saved, **then** nothing is deleted, no half-saved side branch is left, and the reason is reported.
- **Given** a pick that is saved on the computer, **when** it cannot be pushed, **then** the temporary files are deleted, the saved pick stays, and the result says that it is not on GitHub yet. The push can be tried again on its own.
- **Given** two chats with versions, **when** one chat ends or starts another prototype, **then** the other chat's versions are not touched.
- **Given** a project without git, **when** there is a verdict, **then** what is kept is saved in the folder the user named, and then the temporary files are deleted.

## Rules
- A saved pick is complete when every file on the side branch has the same content as the version that was picked.
- The side branch holds only the pick and the note, in its whole history. It is never merged.
- The project's files, its checked-out branch and its uncommitted changes are the same before and after.
- If the project's own commit checks refuse the save, they are not skipped. It counts as a failed save.
- If the side branch's name is already taken, the new one gets the next number, such as `prototype/calendar-2`. An earlier prototype is never overwritten.
- Only folders that this program made are ever deleted.

## Examples
| Input | Expected output |
|-------|-----------------|
| B is picked, on GitHub | `prototype/calendar` with B and the note, here and on GitHub. No temporary files |
| B is picked, and saving fails | No new side branch. A, B and C unchanged |
| B is picked, and the push fails | `prototype/calendar` on this computer only. No temporary files |
| The chat's process is killed | No temporary files after 10 seconds, and no side branch |

## Not shown in the demo
- Nothing is really saved or deleted in the demo.
- Keeping only the note, a project without git, a name that is already taken, and leftovers after a power cut.
- The exact wording of the messages. What each one tells the user is the requirement.
