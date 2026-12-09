# Maps as local files

For a project with no GitHub Issues. Paths start at the project root. Nothing here is committed.

```
maps/<map-name>/
├── map.md                          ← `# Map: <short title>`, then templates/map.md
└── tickets/
    └── <nn>-<ticket-name>.md       ← one file per ticket
```

`<nn>` is the next free two-digit number. Map order is the order of the numbers. Names in paths are lowercase, joined by `-`, without the type at the start. The user sees `[<name>](<path>)`, never a bare number.

A ticket file:

```markdown
# <Type>: <question or errand>

**Type:** <grill | prototype | research | plan | errand>
**State:** <open | taken | closed>
**Waits for:** <[ticket name](file name) of each, or "nothing">

## Question

<the question>

## What the user said, in full

## What was going on
```

The last two sections are written as `templates/ticket.md` says, and left out when the user has said nothing about the ticket yet. Strangers cannot read local files, so private parts go in without asking. Passwords and keys still never go in.

## Read

* **The map:** read `map.md`.
* **Every ticket, in map order:** `grep -E '^(# |\*\*(Type|State|Waits for):)' maps/<map-name>/tickets/*.md`
* A ticket is ready when its state is `open` and every ticket it waits for is `closed`.
* **What relied on a decision:** follow the `**Relied on:**` line of the latest answer in each ticket.

## Write

* **Make a map or a ticket:** write its file. Make all the tickets first, then fill in what they wait for.
* **Take, free, close or reopen it:** read the file again, then change only its `**State:**` line. Take it only if it still says `open`.
* **Make it wait:** add the other ticket to its `**Waits for:**` line.
* **Notes, an answer, a reason, a re-check or the user's words said later:** add it at the end of the ticket file. Never change an earlier one.
* **Change the map's text:** read `map.md` again right before writing, and change only your own lines.

## Files that go on their own branch

Link to them as `<branch>:<path>`. `SKILL.md` says how to make the branch. In a folder that is not a git repository, keep them in `maps/<map-name>/files/` and link to the path.
