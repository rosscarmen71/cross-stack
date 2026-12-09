# Spec: Who gets the line

## Behaviors
- **Given** the stack after Plan: The pstack skills is built, **when** any skill outside `skills/principle-*/` starts, **then** it reads `principle-work-like-a-professional` in full before its first piece of work and prints `📖 Applying principle-work-like-a-professional`.
- **Given** a skill that already lists its principles at its start, **then** the new principle is added to that list and nothing else in the skill changes.
- **Given** a skill or agent that lists no principles, **then** one line is added under its title and nothing else in it changes.
- **Given** any agent in `agents/`, **when** it starts, **then** it reads the principle at its own start.
- **Given** a skill or agent starts a helper with no file of its own, such as Explore or general-purpose, **then** its brief tells the helper to read the principle.
- **Given** `skills/cross-plan/SKILL.md`, **then** step 0 names the principle and its list of principles says it applies to every step.
- **Given** a skill or agent is added later without the line, **when** the tests run, **then** a test fails and names the file.

## Rules
- The skills that get the line: `cross-plan`, `cross-execute`, `cross-verification`, `cross-map`, `cross-mode`, `cross-prototype`, `cross-research`, `grill-what`, `grill-what-with-docs`, `grill-how`, `grill-how-with-docs`, `grill-non-negotiables`, `grill-with-docs`, `domain-modeling`, `why`, `architect`, `arena`, `interrogate`, `tdd`, `in-your-own-words`, `create-verification-skill`, `maintain-verification-skill`, `blast-radius`, `how`, `correct`, `reflect`, `recall`, `bro`, `ketchup`, `teach`, `swarm`, `figure-it-out`, `show-me-your-work`, `no-comments`, `unslop`, `technical-writing`, `benchmark-checklist`, `grilling`, `grill_me`, `wayfinder` and `improve-codebase-architecture`: 41 in all.
- The agents: `cross-execute-chef`, `cross-execute-sub-chef`, `cross-judge-chef`, `cross-verification-chef`, `cross-research-chef`, `cross-runner-chef` and `comment-sicko`.
- No principle gets the line, and no hook or tool.
- In a skill from pstack or Matt Pocock, the line is the only change.

## Not shown in the demo
- The exact wording of the line can change while it is built, as long as it says the three things on slide 2.
- If Plan: The pstack skills adds or drops a skill, the list follows what it leaves in the stack. The test, not this list, is the final word.
