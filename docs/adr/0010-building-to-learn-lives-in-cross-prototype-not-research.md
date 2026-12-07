---
status: accepted
---

# Building to learn lives in /cross-prototype, not in research

Planning-time prototypes, meaning working code that shows how a result could be built, are made only by `/cross-prototype`. It asks the user before it builds, revises with them until they give a verdict, and asks every time whether to save. `/cross-research` stays read-only: it has no `prototypes` Output Type, and a "try it" request ends its report with a pointer to `/cross-prototype`. `/cross-execute` keeps its own throwaway Prototype playbook for open decisions found during execution, but first reuses a saved prototype's verdict when one answers the decision, and in a hands-on run it brings the user in through `/cross-prototype` instead. We chose this because a background Research Agent that never asks the user cannot run an ask-first, revise-with-the-user loop. Every outside framework we looked at also keeps research read-only and makes building a separate, opt-in step. Execution-time prototyping has a different trigger and contract (background, keep nothing), so merging it would force the ask-first loop into every run.

## Considered Options

- **Keep `prototypes` as a research Output Type.** Its playbook was empty, and filling it would duplicate `/cross-prototype` while breaking research's "never ask the user, write nothing in the project" rules.
- **Build in a background agent.** Our first design: a `cross-prototype-chef` started from a fixed brief, with the main agent relaying every message. It keeps the chat clean, but every small revision takes an extra hop. Replaced on 2026-12-07 by the agent the user is talking to, as in Matt Pocock's `prototype` skill.
- **Merge `/cross-execute`'s Prototype playbook into `/cross-prototype`.** One implementation, but every open decision during execution would pause the run for the user.

## Consequences

- The agent the user is talking to builds and revises the prototype itself, so prototype work fills that chat. A background agent that needs a prototype hands the call to the main agent.
- A saved prototype's README is the shared verdict format that `/cross-execute` reads.
- It may read any project file, because a prototype often has to read or import real code. It builds only in a scratch folder outside the project, and edits a plan only after the user says yes to the list of changes.
