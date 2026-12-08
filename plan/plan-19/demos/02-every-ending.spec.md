# Spec: What is kept when a prototype session ends

## Behaviors
- **Given** a proposal, **when** the user says stop, **then** nothing is built and nothing is kept.
- **Given** versions to try, **when** the user picks one, or a mix, and keeps the code, **then** the pick and the note are saved, and then the other versions are deleted.
- **Given** versions to try, **when** the user picks one and says not to keep the code, **then** only the note is saved, and then every version is deleted.
- **Given** versions to try, **when** the user rejects them all and says what was wrong, **then** only a note of what was wrong is saved, and then every version is deleted.
- **Given** versions to try, **when** the user closes the chat without a verdict, **then** every version is deleted and there is no note.

## Rules
- The code is kept unless the user says not to keep it. It does not ask each time.
- Nothing is saved before a verdict. A verdict is a pick or a rejection of every version. Silence is not a verdict.
- Nothing is deleted after a verdict until what is kept is safely saved.
- After a rejection, the note is saved and the versions are deleted before it asks whether to try again or stop. Trying again starts with a new proposal, and the note stays even if the user then closes the chat.
- What is kept goes on a side branch that is never merged. Versions that were not picked are never on it.
- The project's own files are the same before and after, however the session ends.

## Examples
| Input | Expected output |
|-------|-----------------|
| "B is my pick", project on GitHub | B and the note on the side branch, and the branch is pushed |
| "B is my pick", project in git but not on GitHub | B and the note on the side branch, on the user's computer only |
| "B is my pick", project not in git | It asks where to put B and the note |
| "None of them, they're too busy" | Only a note that says they were too busy |
| The chat is closed with no verdict | No versions, no note and no side branch |

## Not shown in the demo
- Changing the proposal, changing a version and mixing versions. They lead back to the same questions, so they are not endings.
- The check before deleting, and the question about why the pick won. Both are in `01-prototype-session.html`.
- What happens after a chat is closed or crashes. That is in `03-after-the-chat-ends.html`.
- Adding the decision to a plan or a map ticket.
