# Sub-plan: The skill itself

**plan-id:** 19  ·  **task-id:** 19.3  ·  **Date:** 2026-12-07  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 19.1, 19.2


## Goal
The `/cross-prototype` skill: the instructions an agent follows to run a whole session with the user, from the request to the last ending.

## Why
- **Why the user wants this:** Research strengthens both the what and the how of a plan. A prototype proves the how with real code.
- **Why this result:** Building is expensive, so it always asks first. Smaller is better.
- **Why this approach:** The agent the user is talking to builds it, so changes go back and forth quickly.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- The program that saves and deletes (19.1), the switcher (19.2), `show-prototype` (19.4), and the offers and calls in other skills (19.5).

## Permissions
- No existing file may be deleted.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
Typing `/cross-prototype <question>`, or a yes to an offer, starts a session that behaves like the demos. Another skill can start it with a `Caller:` line, a request and context, and gets back the decision, why, and where the prototype is.

### Final Verification
- `plan/plan-19/task-3-demos/01-other-two-sessions.html` (+ `.spec.md`): a "Which way should it work?" session started from a plan, and a "Does this idea work?" session with a change that makes it too big. Playbook: `interactive-prototype`.
- `plan/plan-19/demos/01-prototype-session.html` (+ `.spec.md`): the "How should it look?" session.
- `plan/plan-19/demos/02-every-ending.html` and `03-after-the-chat-ends.html` (+ their `.spec.md`): what is kept and deleted for every ending.
- Every rule in the plan's Final Verification about the session itself, from `Who it is for` to `Note`, is in the skill's text.
- N1 and N4 hold in real sessions: nothing exists before the go, and "I like B" is checked before anything is deleted.
- Real sessions are run on tiny examples, with someone playing the user. The user's own three sessions come after 19.5.



## Current Delta
- `skills/cross-prototype/SKILL.md` does not exist.
- `skills/cross-map/playbooks/prototype.md` already calls the skill with `Caller:`, `Request:` and `Context:`, so it has to accept those.



## How 
- `SKILL.md` holds what every session shares. `playbooks/` holds one file for each of the three kinds of question, and the agent reads only the one it needs.
- The agent saves and deletes only with the program from 19.1, and shows looks only with the page from 19.2.
- Versions are plain web pages that need nothing installed, unless the thing belongs on an existing page or the answer depends on the project's code.
- Agents can start it through the Skill tool, because `/cross-map` and `/grill-how` need to. It still builds nothing without the user's go.
- Looking for ways to do it never uses `/cross-research`.
- Matt Pocock's prototype skill is the model for the switcher and the situations to try: https://github.com/mattpocock/skills/tree/main/skills/engineering/prototype

### How out of scope
- Background agents that build versions.



## Context
- [how] `/cross-research` is not ready. Nothing may run it or offer it until the user says so.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- None.
