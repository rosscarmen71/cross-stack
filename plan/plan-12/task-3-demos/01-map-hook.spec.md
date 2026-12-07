# Spec: The cross-map hook and ticket agent

## Behaviors
- **Given** a ticket's agent, **when** it edits a file under `plan/`, `research/` or `docs/adr/`, or `GLOSSARY.md`, **then** the edit is allowed.
- **Given** a ticket's agent, **when** it edits any other file, **then** the edit is refused and the agent is told which folders it may change.
- **Given** a ticket's agent, **when** it runs a command that commits, pushes or opens a PR, **then** the command is refused.
- **Given** a ticket's agent, **when** it runs a command that plainly writes to a file outside those folders, **then** the command is refused and the agent is told which folders it may change.
- **Given** a ticket's agent, **when** it runs any other command, **then** the command is allowed.
- **Given** a ticket's agent, **when** it reads or searches files, **then** it is allowed everywhere in the project.

## Rules
- The folders a map may change are exactly `plan/`, `research/`, `docs/adr/` and the file `GLOSSARY.md`, at the project root.
- Paths are compared after `..` and links are resolved, so `plan/../src/app.py` is refused.
- A refused call exits with code 2 and a one-line reason.
- The agent works exactly one ticket. It ends with its questions when it needs the user, and is resumed with the answer. It never answers them itself.
- The agent changes a ticket's status only through `map.py`.
- The agent passes these same rules on to any agent it starts.

## Examples
| Input | Expected output |
|-------|-----------------|
| Write `plan/map-1/assets/variant-b.html` | Allowed |
| Edit `skills/cross-plan/SKILL.md` | Refused |
| `git commit -m x` | Refused |
| `echo x > src/app.py` | Refused |
| `git log` | Allowed |

## Not shown in the demo
- Shell commands are checked on a best-effort basis: a script that writes files in a way the hook cannot see from the command is not caught.
- Claude Code does not apply the hook to agents that the ticket's agent starts. Those are held by instructions only.
