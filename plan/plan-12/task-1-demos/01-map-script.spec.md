# Spec: The map script

## Behaviors
- **Given** a project, **when** `map.py new "<title>"` runs, **then** `plan/map-<id>/` is created with `map.md`, `tickets/` and `assets/`, where `<id>` is one more than the highest map id, and the path is printed.
- **Given** a map with fewer than 7 open tickets, **when** `map.py add <map> --type <type> --name "<name>" --question "<question>" [--blocked-by "<name>" ...]` runs, **then** a ticket file is created and the ticket appears in `map.md`.
- **Given** a map with 7 open tickets, **when** `add` runs, **then** it exits 1, says the map already has 7 open tickets, and changes no file.
- **Given** a takeable ticket, **when** `map.py claim <map> "<name>"` runs, **then** the ticket is `claimed` and the command exits 0.
- **Given** a ticket that is claimed, running, blocked or closed, **when** `claim` runs, **then** it exits 1, says why, and changes no file.
- **Given** a takeable research ticket, **when** `map.py claim <map> "<name>" --running` runs, **then** the ticket is `running`.
- **Given** a claimed or running ticket, **when** `map.py release <map> "<name>"` runs, **then** it is open again and can be claimed.
- **Given** a claimed or running ticket, **when** `map.py close <map> "<name>" --gist "<one line>"` runs, **then** it is `closed`, its gist is a line in Decisions so far, and tickets it was the last to block become takeable.
- **Given** a ticket whose `Answer` section is empty, **when** `close` runs, **then** it exits 1 and changes no file.
- **Given** a closed ticket, **when** `map.py reopen <map> "<name>"` runs, **then** it is `reopened` and takeable, its old answer stays in its file under `Earlier answers`, and every ticket that depends on it, directly or through another ticket, is marked "needs a re-check".
- **Given** a map, **when** `map.py next <map>` runs, **then** it prints the first takeable ticket in map order, or `waiting` with the names it waits for, or `recheck` with the closed tickets still marked once the decision they relied on is closed again, or `done` when every ticket is closed and no mark is left.
- **Given** a project with maps, **when** `map.py list` runs, **then** it prints every unfinished map, newest first, each with its title, destination and closed count.
- **Given** a closed ticket marked "needs a re-check", **when** `map.py keep <map> "<name>"` runs, **then** the mark is cleared and the ticket stays closed.

## Rules
- Every command that changes a ticket also rebuilds the lists in `map.md`.
- Tickets are given by name. If two names match, the command refuses and lists both.
- Open means every status except `closed`.
- A command that fails changes no file and exits 1 with a one-line reason.
- A ticket marked "needs a re-check" loses the mark when it is next claimed.

## Examples
| Input | Expected output |
|-------|-----------------|
| 7 open tickets, then `add` | exit 1: `This map already has 7 open tickets. Close one first.` |
| 7 open tickets, then `reopen` a closed one | works; the map has 8 open tickets |
| `next` while only research is running | `waiting: Tagging work-in-progress tests (running)` |

```
$ map.py claim plan/map-1 "Area folders in the Layer View"
claimed: Area folders in the Layer View
$ map.py claim plan/map-1 "Area folders in the Layer View"
refused: "Area folders in the Layer View" is already claimed
$ map.py next plan/map-1
next: Wording Checks that guard an agent rule (grill)
```


## Not shown in the demo
n/a
