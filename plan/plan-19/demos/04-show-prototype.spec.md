# Spec: Opening a saved prototype again

## Behaviors
- **Given** a project with saved prototypes, **when** the user runs `show-prototype`, **then** it lists each one's name, date, pick (or "none picked") and question, newest first, and says how to open one.
- **Given** a prototype with a pick, **when** the user runs `show-prototype <name>`, **then** the pick, still working, and its note open in the browser.
- **Given** a prototype with only a note, **when** the user runs `show-prototype <name>`, **then** it says there is only a note and opens it.
- **Given** a name that does not exist, **when** the user runs `show-prototype <name>`, **then** it says so, says how to list the prototypes and opens nothing.
- **Given** a project with no saved prototypes, **when** the user runs `show-prototype`, **then** it says there are none yet.
- **Given** a prototype that is only on GitHub, such as one made on another computer, **when** the user runs `show-prototype` or opens it by name, **then** it is listed or opened like the others.
- **Given** no internet, **when** the user runs `show-prototype`, **then** it lists what is on this computer and says it couldn't check GitHub.
- **Given** an open chat, **when** the user asks to see a saved prototype, **then** the agent opens the same pick and note.
- **Given** an open chat, **when** the request fits more than one saved prototype, **then** the agent asks which one.

## Rules
- It works in a terminal with no chat open.
- It never changes the project: the same branch stays checked out, and no file is added, changed or removed.
- It only lists and opens. It never edits or deletes a saved prototype.
- It finds prototypes on side branches. In a project without git, the files are where the user put them, and the note says how to open the pick.

## Examples
| Input | Expected output |
|-------|-----------------|
| `show-prototype` | Two lines for each of the three saved prototypes (name, date and pick, then the question), then "Open one with: show-prototype <name>" |
| `show-prototype todo-list-look` | The picked list and its note open in the browser |
| `show-prototype todo-list-saving` | Only the note opens, because none was picked |
| `show-prototype calendar` | `show-prototype: no prototype "calendar" in this project. Run show-prototype to list them.` |

## Not shown in the demo
- The terminal, the chat and the browser are all pretend, and the chat understands only a few requests.
- The temporary copy, which is deleted the next time the command is used.
- Prototypes from another computer, and having no internet.
- A pick with nothing to click, such as one that shows a results table.
