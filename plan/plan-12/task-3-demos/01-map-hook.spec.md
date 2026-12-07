# Spec: The cross-map hook

## Behaviors
- **Given** a cross-map chat, **when** it edits a file a map may change, **then** the edit is allowed.
- **Given** a cross-map chat, **when** it edits any other file in a project, **then** the edit is refused, and the message says to open a new chat to build.
- **Given** a cross-map chat, **when** it commits or pushes to a `research/` or `prototype/` branch, **then** the command is allowed.
- **Given** a cross-map chat, **when** it commits or pushes to any other branch, merges, or opens a PR, **then** the command is refused.
- **Given** a cross-map chat, **when** it runs a command that plainly writes to a file a map may not change, **then** the command is refused, and the message says to open a new chat to build.
- **Given** a cross-map chat, **when** it runs any other command, or reads or searches files, **then** it is allowed.

## Rules
- A map may change `maps/`, `plan/`, `research/` and `prototypes/` at the project root, and any `GLOSSARY.md`, `GLOSSARY-MAP.md` or `docs/adr/`.
- Files outside every project, such as temporary files, are allowed.
- Paths are compared after `..` and links are resolved, so `plan/../src/app.py` is refused.
- A refused call exits with code 2 and a one-line reason.

## Examples
| Input | Expected output |
|-------|-----------------|
| Write `maps/search/map.md` | Allowed |
| Edit `skills/cross-plan/SKILL.md` | Refused |
| `git commit -m x` on `main` | Refused |
| `git push origin research/old-tests` | Allowed |
| `echo x > src/app.py` | Refused |
| `git log` | Allowed |

## Not shown in the demo
- Shell commands are checked on a best-effort basis: a script that writes files in a way the hook cannot see from the command is not caught.
- Claude Code does not apply the hook to agents that the chat starts (tested on 2.1.197). Those are held by instructions only.
