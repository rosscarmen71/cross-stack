# Spec: The docs entry

## Behaviors
- **Given** `docs/principles.md` after the build, **then** it has an entry for `principle-work-like-a-professional` in the same form as the others: the description, What it does, Why it matters, What it asks of the agent, a diagram with a bad and a good example, and Related.
- **Given** the index table at the top of `docs/principles.md`, **then** it has one row for the principle, used by every skill and agent.
- **Given** `docs/skill-catalogue.md`, **then** it has one row for the principle, saying it applies always, from the start of every skill and agent.
- **Given** the diagram, **then** it is an SVG in `docs/images/principle-work-like-a-professional.svg`, like the others, with alt text that says what it shows.

## Rules
- The docs say nothing the principle's own file doesn't say.
- Only these lines in the guides change. The overview of the stack belongs to Plan: Guides and clean-up.

## Not shown in the demo
- The final wording follows the principle's final text (demo 5).
