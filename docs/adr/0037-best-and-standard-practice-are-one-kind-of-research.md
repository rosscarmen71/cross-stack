---
status: accepted
---

# Best and standard practice are one kind of research, and it says which to follow

Changed on 2026-12-09: `find-best-practice` lives in `skills/find-best-practice/`, and `/cross-research` runs its method for a `best-practice` part.

`Best Practice` research, done by `find-best-practice`, replaces the separate `best-practices` and `standards` research. One report says how common each `School of Thought` is and how good its reasons are, and keeps official rules apart from advice. We chose this because the two were wanted for the same reasons, and their planned reports came out nearly the same.

When what is common and what is recommended differ, the report says which it would follow and why, and the user decides. This changes [ADR 0017](0017-a-school-of-thought-is-not-a-conflict.md), under which research names no winner. Its test still holds: when each side is right under different conditions, the report says which one fits the user's case, or when to use each if there is no case yet. Brainstorming gets no pick.

## Considered Options

- **Two kinds of research.** The user would have to know which one to ask for, and would read most of it twice.
- **Show both sides and stop.** Neutral, but being common is not a good enough reason to do something, and the report would leave the user without a recommendation.

## Consequences

- `research-options` stays separate. It finds the strongest different ways to do a thing and picks one for the user's decision, and it looks up `Best Practice` when that could change the pick.
