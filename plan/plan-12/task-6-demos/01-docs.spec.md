# Spec: What the docs say about cross-map

## Behaviors
- **Given** the README, **when** you read the skills table, **then** `/cross-map` has a row: what you do, and what you get.
- **Given** the README, **when** you follow the install steps, **then** `cross-map-chef` and `guard-cross-map.py` are linked with the other agents and the hook.
- **Given** `docs/picking-a-skill.md`, **when** you have an idea too big or too foggy for one plan, **then** it points you to `/cross-map`, and says only you can start it.
- **Given** `docs/skill-catalogue.md`, **when** you read the cross skills, **then** `cross-map` is listed with one sentence.
- **Given** `GLOSSARY.md`, **when** you look up a term, **then** `Map`, `Ticket`, `Destination`, `Frontier`, `Fog` and `Errand` are each defined in one or two sentences.

## Rules
- `Errand`'s entry says it is not a `Task`.
- The ADR records why maps are local files and not GitHub issues, with the options that were considered.

## Examples
| Input | Expected output |
|-------|-----------------|
| Glossary, `Errand` | Real-world work that must happen before a decision on a `Map` can be made, such as getting access to a service. It never builds anything. _Avoid_: task, chore |
| Glossary, `Fog` | What a `Map` can tell is coming but cannot yet state as an exact question. _Avoid_: backlog, todo |
| Picking a skill, new row | An idea too big for one plan, where you cannot see the way yet: `/cross-map` |


## Not shown in the demo
n/a
