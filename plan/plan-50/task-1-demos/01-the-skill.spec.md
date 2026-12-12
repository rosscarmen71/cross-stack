# Spec: The cross-survey skill

## Behaviors
- **Given** `/cross-survey <topic>`, **when** it starts, **then** it asks who will answer, what the user will decide, and how long it may take, then the draft opens in the editor with its length in the opening. (Slide 2; tree 02, paths 1–4.)
- **Given** an unchecked fact, **when** the draft is written, **then** `/cross-research` is offered, and without a yes the place reads `[needs a source]`. (Slide 3; tree 02, paths 3–4.)
- **Given** a change or a new question, **when** it is done, **then** the survey opens with a list of every change, and a saved survey first asks "overwrite or new copy". (Slides 6–7; tree 02, paths 5–7.)
- **Given** a combine, **when** it runs, **then** pick, mesh, adapt and edit happen in that order. (Slide 8; tree 02, path 8.)
- **Given** "save it", **when** the survey was sent, **then** its file is marked sent with the date. (Slide 9; tree 02, paths 9–11.)
- **Given** a private detail, **when** anything is written, **then** it is asked about first. (Slide 5; tree 03.)

## Rules
- The rules in `SKILL.md` are written once and every playbook follows them.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-survey how should people log in to my app?` | 3 questions, then the login draft in the editor |

## Not shown in the demo
- Where surveys live and their format: plan 49.
