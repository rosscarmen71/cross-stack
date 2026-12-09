# Spec: Try it, does the skill open?

## Behaviors
- **Given** a plain chat, **when** the user types `/cross-critique src/login` or writes "run cross critique on my login folder", **then** /cross-critique opens with no question.
- **Given** a plain chat, **when** the user writes "grill me on this idea", **then** grilling opens with no question.
- **Given** a plain chat, **when** the user asks for an everyday job ("The shopping list shows eggs twice, fix it", "Make the Save button green", "Build a page for sharing recipes", "Why does this test fail?"), **then** Claude does it the normal way and no skill is offered or started.
- **Given** a plain chat, **when** the user writes "Find everything wrong with my app", "Is my recipe app a mess?" or "How do other apps do login?", **then** Claude replies with a one-line offer of /cross-critique, /cross-design or /cross-research and starts nothing until the user answers.
- **Given** an offer, **when** the user says yes, **then** the skill opens.
- **Given** an offer of /cross-critique, **when** the user says no and later asks "and everything wrong with the signup page?", **then** the /cross-critique offer comes again.
- **Given** /cross-plan is open, **when** its step 1.1 is reached, **then** grill-what starts with no question.
- **Given** /cross-plan is open, **when** the user says "actually, find everything wrong with the login code first", **then** Claude gives a one-line offer of /cross-critique.

## Rules
- Every offer names the skill, what it works on, what the user gets, and anything costly, in one message ending "(yes/no)".
- See `01-does-it-open.spec.md` for the full rule set.

## Examples
| Input | Expected output |
|-------|-----------------|
| "run cross critique on my login folder" | /cross-critique opens |
| "Make the Save button green" | Done the normal way, no offer |
| "Find everything wrong with my app" | "Want me to open /cross-critique on the whole app? It looks for problems and makes a ticket for each. It changes no code, and it starts several agents, so it takes a while. (yes/no)" |

## Not shown in the demo
- The replies are made up. Only whether a skill opens, is offered or is not involved matters.
- What each skill does once open.
- Helper agents inside a build: they never open a skill their steps don't name, and never make offers.
