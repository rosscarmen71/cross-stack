# Spec: The chat message, part by part

## Behaviors
- **Given** most research, **then** the message holds, in order: the topic and "done", what it would follow and why, what is agreed, each disagreement in one line, your idea (only when you gave one), and the link with whether it is saved.
- **Given** brainstorming, **then** it holds the topic, each direction with one line on why, and the link line, with no pick.
- **Given** `research-options`, **then** it holds the topic, the pick and why, the strong ways and how many were left out, and the link line.
- **Given** a one-fact answer, **then** it holds the answer and the link line.
- **Given** a run that stopped partway, **then** it starts with "stopped partway" and how much is done, then names the missing part and says to ask again, before anything else.
- **Given** "save that", **then** the reply names both saved files and says they stay off GitHub.

## Rules
- Part 2 (what to follow and why, the directions, the pick, or the answer) and the link line are in every message (must-have 5).
- The link line says "not saved (say "save that" to keep it)" or "saved in `research/`".

## Examples
| Input | Expected output |
|-------|-----------------|
| Login sample, with your idea | All 6 parts |
| Metric sample (nearly everyone agrees) | Parts 1, 2, 3, 6. No disagreements and no idea |

## Not shown in the demo
- The exact words, which follow the report.
