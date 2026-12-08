# Spec: A pretend /cross-prototype session

## Behaviors
- **Given** a request for a prototype, **when** the skill starts, **then** it shows a proposal with the goal, the versions, what is real and fake, and what needs installing, an account or money, and it builds nothing.
- **Given** a proposal, **when** the user says go, **then** it builds the versions in a temporary folder outside the project and opens them.
- **Given** a proposal, **when** the user asks for a change, **then** it shows the changed proposal and still builds nothing.
- **Given** a proposal, **when** the user says stop, **then** nothing is built and nothing is saved.
- **Given** versions of how something looks, **when** they open, **then** they are on one page with a switcher that names each version, and the page says what is fake.
- **Given** the versions are open, **when** it asks for a verdict, **then** it lists things to try, says which version it would choose and why, and picks nothing.
- **Given** the versions are open, **when** the user asks for a change to one, **then** only that version changes.
- **Given** the versions are open, **when** the user mixes two, **then** the mix is a new version with the next letter, and the originals stay.
- **Given** the user says "I like B", **when** that could be a first reaction, **then** it asks "Is B your pick?" and names the versions it will delete.
- **Given** that question, **when** the user says not yet, **then** nothing is deleted and they go on trying.
- **Given** the user clearly says B is the pick and to delete the rest, **when** it goes on, **then** it skips that question.
- **Given** a pick, **when** it is about to save, **then** it asks once why that version won, and the user can skip it.
- **Given** a pick, **when** it has saved, **then** the side branch holds only the pick and the note, the temporary folder is empty and the project is unchanged.
- **Given** a pick, **when** the user says to keep only the note, **then** the side branch holds only the note.
- **Given** the user rejects every version, **when** they have said what was wrong, **then** it saves a note of it on the side branch, deletes every version, and asks whether to try again or stop.
- **Given** a rejection, **when** the user stops, **then** the side branch holds only the note.
- **Given** a rejection, **when** the user tries again, **then** it proposes new versions and builds nothing until they say go.
- **Given** no verdict, **when** the user closes the chat, **then** every version is deleted and there is no note.
- **Given** a chat that was closed without a verdict, **when** the user reopens it, **then** it says the versions were deleted and offers to rebuild them.

## Rules
- The note fits on one screen and has the question, the decision, why it won or what was wrong, every version tried, what was real, what was fake, and how to open the pick again.
- The note never gives a reason the user did not give. If they skip the question, it says "No reason given".
- After saving with no plan or map ticket open, it stops and offers nothing more.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-prototype How should a to-do list look?` | A proposal with A (List), B (Board) and C (One at a time), and nothing built |
| "I like B" | "Is B (Board) your pick? I'll delete A and C." |
| "B is my pick, delete the rest" | It asks why B won, then saves B and the note, and deletes A and C |
| "I don't like any of them", "They all feel too busy", "Stop" | Only a note that says "They all feel too busy" |

## Not shown in the demo
- The chat replies are scripted. A real session takes any reply in the user's own words.
- The "Where the files are" boxes are only in the demo. The real skill does not show them.
- No files are really made, deleted, committed or pushed.
- The new versions after "Try again". The demo ends there.
- "Which way should it work?" (one browser tab per version) and "Does this one idea work?" (one page).
- The size question above 600 lines or 5 files, leftovers after a power cut, and a project without git.
- Adding the decision to a plan or a map ticket.
- The exact wording and colors are examples. What each message contains is the requirement.
