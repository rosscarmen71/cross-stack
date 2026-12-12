---
status: accepted
---

# Saved prototypes live packed in a local prototype folder, not on a branch

`/cross-prototype` saves the pick and its note in `<project root>/prototype/<name>/` instead of on a pushed `prototype/<name>` branch: a readable `note.md` and the code packed as `pick.zip`, hidden from git on this computer only through `.git/info/exclude`, never pushed. The user chose the folder over the branch (no reason given), and chose to pack the code because hiding a folder from git does not hide it from test runners, linters and builders, which would otherwise fail on a prototype's fake parts. Old `prototype/*` branches are still read, labelled "old branch". This supersedes ADR-0010's choice of the side branch; the rest of 0010 (only `/cross-prototype` builds to learn, research stays read-only) still holds.

## Considered Options

- **Plain files in the folder.** Easy to browse, but a broken prototype can fail the project's own checks.
- **Keep the side branch.** Safe on GitHub and invisible to the project, which is why 0010 chose it; the user replaced it.

## Consequences

- A prototype is lost if this computer or the folder is lost, and a map ticket's link to it opens only here.
- `/cross-prototype` now writes into the project's folder (one folder and one `info/exclude` line).
