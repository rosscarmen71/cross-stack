---
status: superseded by ADR-0047
---

# Building to learn lives in /cross-prototype, not in research

Planning-time prototypes, meaning working code that shows how a result could be built, are made only by `/cross-prototype`. It asks the user before it builds, revises with them until they give a verdict, and then keeps only the picked version and a note of the decision on a branch of its own that is never merged, unless they say not to keep the code. When every version is rejected, only the note is kept. When the chat ends without a verdict, everything is deleted and there is no note. `/cross-research` stays read-only: it has no `prototypes` Output Type, and a "try it" request ends its report with a pointer to `/cross-prototype`. `/cross-execute` keeps its own throwaway Prototype playbook for open decisions found during execution, but first reuses a saved prototype's verdict when one answers the decision, and in a `Hands-on` run it offers the user `/cross-prototype` instead when the decision is a `Major Change`. We chose this because a background Research Agent that never asks the user cannot run an ask-first, revise-with-the-user loop. Every outside framework we looked at also keeps research read-only and makes building a separate, opt-in step. Execution-time prototyping has a different trigger and contract (background, keep nothing), so merging it would force the ask-first loop into every run.

## Considered Options

- **Keep `prototypes` as a research Output Type.** Its playbook was empty, and filling it would duplicate `/cross-prototype` while breaking research's "never ask the user, write nothing in the project" rules.
- **Build in a background agent.** Our first design: a `cross-prototype-chef` started from a fixed brief, with the main agent relaying every message. It keeps the chat clean, but every small revision takes an extra hop. Replaced on 2026-12-07 by the agent the user is talking to, as in Matt Pocock's `prototype` skill.
- **Merge `/cross-execute`'s Prototype playbook into `/cross-prototype`.** One implementation, but every open decision during execution would pause the run for the user.
- **Ask every time whether and where to save, and keep only the picked option in a `prototypes/` folder.** Our earlier design. It makes the user answer the same hard question each time and fills the project with prototypes. Replaced on 2026-12-07 by the side branch, as in Matt Pocock's `prototype` skill.
- **Keep every version on the side branch, as Matt Pocock's skill does.** It loses nothing, but prototypes nobody will use pile up. The note already says why the others lost.
- **Save undecided versions so that a new chat can carry on with them.** Forgotten ones would pile up and need a reminder or a cutoff. Leaving without a verdict counts as dropping the prototype.

## Consequences

- The agent the user is talking to builds and revises the prototype itself, so prototype work fills that chat. A background agent that needs a prototype hands the call to the main agent.
- The decision note saved with a prototype is the shared verdict format that `/cross-execute` reads.
- It may read any project file, because a prototype often has to read or import real code. It builds only in a scratch folder outside the project, and edits a plan only after the user says yes to the list of changes.
