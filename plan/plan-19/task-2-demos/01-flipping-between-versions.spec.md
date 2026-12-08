# Spec: Flipping between versions

## Behaviors
- **Given** 2 to 5 versions, **when** the page opens, **then** version A shows, with one button for each version under it, named with its letter and name, and the current one is marked.
- **Given** the page, **when** the user clicks a button or presses the left or right arrow key, **then** that version shows in place of the other one.
- **Given** a text box is being used, **when** the user presses an arrow key, **then** the version does not change.
- **Given** something added or changed in the made-up data in one version, **when** the user flips to another, **then** it is there too.
- **Given** an open page, **when** the agent changes version B, **then** the page shows the change without the user reloading it, and stays on the version they were looking at.
- **Given** a version that fails while running, **when** the user opens it, **then** the page says that it has stopped working, and the other versions still work.
- **Given** only 1 version, **when** the page opens, **then** there are no buttons, and the page still says what is fake.

## Rules
- The line under the page always says what is fake.
- The buttons never cover any part of a version.
- It is one ready-made file. The agent fills in only the versions, their names and what is fake.
- It needs nothing installed and no internet.

## Examples
| Input | Expected output |
|-------|-----------------|
| 3 versions: Month, List, Next thing only | Buttons "A: Month", "B: List" and "C: Next thing only" |
| "Haircut" is added in A, then B is clicked | "Haircut" is in B's list |
| C fails | "Version C has stopped working", and A and B still open |

## Not shown in the demo
- The strip at the top is only in the demo.
- In the demo, "Claude changes B" also takes you to B, so that you can see the change. The real page stays where you are.
- A version on a copy of one of the project's own pages. It may keep its own data, so what is added there may not show up in the others.
- "Which way should it work?" prototypes, which use one browser tab per version and no buttons.
