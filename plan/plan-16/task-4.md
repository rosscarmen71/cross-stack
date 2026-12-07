# Sub-plan: Docs

**plan-id:** 16  ·  **task-id:** 16.4  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 16.3

## Goal
Make `/cross-critique` easy to find, understand and install from this repo's docs.

## Why
- **Why the user wants this:** The user wants code that is "bulletproof": one skill they can run that finds every reason a scope is not, and rips it to shreds trying to break it.
- **Why this result:** No reason given beyond accepting the recommended options.
- **Why this approach:** The user "really, really" likes how pstack makes improvements, and asked to build on it.

## Out of scope
- Changing how the skill behaves.
- Any diagram other than `docs/images/pick-a-skill.svg`.
- Docs lines that are not about `/cross-critique`.

## Permissions
- The agents may link the new skill and its agent into `~/.claude/skills/cross-critique` and `~/.claude/agents/cross-critique-chef.md`, the way the README's Install steps do. They may change nothing else in `~/.claude`.

## Final State
The README, skill catalogue, skill-picking guide with its diagram, and architecture page all describe `/cross-critique` as it works, and the README's Install steps install the skill and its agent.

### Final Verification
- `plan/plan-16/task-4-demos/01-docs-preview.html` + `.spec.md`: each page with its new rows, and the new diagram. Playbook: `interactive-prototype`.
- `plan/plan-16/demos/06-where-it-fits.slides.html` + `.spec.md`: the docs describe the skill, its three reference runs and its place next to the other cross skills the same way. Playbook: `slides`.
- Running the README's Install steps in an empty home folder links `skills/cross-critique` and `cross-critique-chef`.
- `docs/images/pick-a-skill.svg` is exactly what `docs/images/build.py` makes, and no other diagram changed.
- Every link added points to a file that exists.

## Current Delta
- `README.md`, `docs/skill-catalogue.md`, `docs/picking-a-skill.md` and `docs/architecture.md` do not mention the skill or its agent.
- The README's Install steps name each agent, so `cross-critique-chef` would not be linked. Skills are linked by a loop and need no change.
- `pick()` in `docs/images/build.py` has no node for it.

## How
- Add a row in `pick()` below the `/create-verification-skill` row: "Want code you have torn apart" → `/cross-critique`. Then run `build.py`.
- README: the overview table, agent table, folder tree, Install steps and the ADR table (0022).
- In `docs/picking-a-skill.md`, add it to the table and to the line that lists skills only the user can start.
- Edit only the lines that need it.
- **Links into `~/.claude`:** a link made for testing may point to a run's worktree. Before that worktree is removed, the link is pointed at the project root or deleted, so none is left broken.
- Use the terms in `GLOSSARY.md`: Attack Area, Proven Break, Unproven Item, Coverage Grid, Critique Report, Fix Round, Held Break.

### How out of scope
- Rewriting existing docs.

## Context
- [how] The user wants existing text adapted minimally, never rewritten.

## Other Specs
- Plans 15 and 17 may change the same docs. Build on whatever is there when this Task runs.
