---
status: accepted
---

# Deep modules lead while the shape is being worked out, less is more once it is settled

Two philosophies pull against each other: Matt Pocock's deep modules, and pstack's "smallest change that solves the problem". The kind of work decides which one leads. While the shape is being worked out (making something new, designing, organizing), deep modules lead: the better-organized way is listed first and recommended, and the user always chooses. Once the shape is settled (fixing a bug, building an approved design, a quick implementation), less is more: the smallest change that really solves it, with nothing reorganized. We chose this because the user plans and designs so much up front precisely so that a run can then work by itself.

This supersedes [ADR 0013](0013-smallest-change-inside-a-module-deep-at-the-seams.md), which split the two by where a change lands: inside one module, or between modules.

## Considered Options

- **Split by where the change lands (ADR 0013).** It brings design questions into bug fixes and builds, and stops a run for every change between modules that its plan did not decide.
- **Stop a run whenever its design cannot be followed as written.** Safe, but it wastes the planning when the repair is easy.
- **Let a run redesign freely.** It never stops, but it can undo choices the user made.

## Consequences

- A run repairs a broken design by itself, with the smallest repair, when the user would still get what they approved, and reports it at the end. Otherwise it asks, and keeps building the rest. What they approved is: what the result does and looks like, the must-haves, the design choices the user made themselves, and the limits they set. [ADR 0040](0040-what-is-specified-or-works-today-is-fixed-during-a-build.md) says what a run may change, and when it asks.
- `/cross-execute` has to change, because today it stops whenever a Sub-plan's `How` cannot be followed as written.
- A bug that the design caused still gets a small fix. The user is told about the cause, and a redesign starts only on their yes.
- `/cross-design` pushes back once when the user picks the less organized way, then goes with their choice.
- A design that is tidy inside and easy to use is looked for first. When there is none, the user sees both and the easier one to use is recommended.
- A decision record is questioned only when its reason no longer holds.
- Skills are judged by [Anthropic's guide to writing skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) as well, because an agent reads the inside of a skill it uses, so a lot hidden inside is not free as it is in code.
