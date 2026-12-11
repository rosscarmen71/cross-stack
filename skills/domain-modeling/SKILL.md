---
name: domain-modeling
description: Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.
---

# Domain Modeling

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

Actively build and sharpen the project's domain model as you design. This is the *active* discipline: challenging terms, inventing edge-case scenarios, and writing the glossary and decisions down the moment they crystallise. (Merely *reading* `GLOSSARY.md` for vocabulary is not this skill: that's a one-line habit any skill can do. This skill is for when you're changing the model, not just consuming it.)

## File structure

Most repos have a single context:

```
/
├── GLOSSARY.md
├── docs/
│   └── adr/
│       ├── 0001-event-sourced-orders.md
│       └── 0002-postgres-for-write-model.md
└── src/
```

If a `GLOSSARY-MAP.md` exists at the root, the repo has multiple contexts. The map points to where each one lives:

```
/
├── GLOSSARY-MAP.md
├── docs/
│   └── adr/                          ← system-wide decisions
├── src/
│   ├── ordering/
│   │   ├── GLOSSARY.md
│   │   └── docs/adr/                 ← context-specific decisions
│   └── billing/
│       ├── GLOSSARY.md
│       └── docs/adr/
```

Create files lazily: only when you have something to write. If no `GLOSSARY.md` exists, create one when the first term is resolved. If no `docs/adr/` exists, create it when the first ADR is needed.

## During the session

### Challenge against the glossary

When the user uses a term that conflicts with the existing language in `GLOSSARY.md`, call it out immediately. "Your glossary defines 'cancellation' as X, but you seem to mean Y. Which is it?"

### Sharpen fuzzy language

When the user uses vague or overloaded terms, propose a precise canonical term. "You're saying 'account': do you mean the Customer or the User? Those are different things."

### Discuss concrete scenarios

When domain relationships are being discussed, stress-test them with specific scenarios. Invent scenarios that probe edge cases and force the user to be precise about the boundaries between concepts.

### Cross-reference with code

When the user states how something works, check whether the code agrees. If you find a contradiction, surface it: "Your code cancels entire Orders, but you just said partial cancellation is possible. Which is right?"

### Record words where they wait

When a term is resolved, write its exact entry right there, in the format in [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md). Don't batch these up. Where it goes depends on whether a plan is being written:

- **While a plan is written** (in `/cross-plan`, or any interview inside it): add the entry to the plan's `## New Words And Decisions` section, under `### Glossary: <Term> (new)` or `(changed)`. If the term is already there, replace it, so only the newest text is left. Never change `GLOSSARY.md` itself. Before saving, read the same section of every other plan in `plan/` whose status is not `done` or `discarded`, and if one of them defines the term differently or has a decision that clashes, ask the user which is right first.
- **With no plan:** keep the exact text. At the end of the session, show every new or changed entry and ask whether to add them: all, none, or only some. Write only those the user says yes to, to `GLOSSARY.md`, without committing. On a no, write nothing and don't ask again.
- **Words waiting in a Map PR:** before saving a word or record, with or without a plan, read the glossary entries and records waiting in every open Map PR (`gh pr list --state open --json headRefName` for heads starting `cross/job-map-`, then `git diff origin/<default branch>...origin/<branch> -- '*GLOSSARY*.md' docs/adr/` after `git fetch`). If one defines the term differently or has a decision that clashes, ask the user which is right first. With no GitHub remote, read the local `cross/job-map-…` branches not yet merged.

`GLOSSARY.md` should be totally devoid of implementation details. Do not treat `GLOSSARY.md` as a spec, a scratch pad, or a repository for implementation decisions. It is a glossary and nothing else.

### Offer ADRs sparingly

Only offer to create an ADR when all three are true:

1. **Hard to reverse**: the cost of changing your mind later is meaningful
2. **Surprising without context**: a future reader will wonder "why did they do it this way?"
3. **The result of a real trade-off**: there were genuine alternatives and you picked one for specific reasons

If any of the three is missing, skip the ADR. Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md), and record it where it waits, as for words: while a plan is written, in full under `### Decision record (new)` in the plan's `## New Words And Decisions`, with no number; with no plan, in the list shown at the end, written to `docs/adr/` only on the user's yes.