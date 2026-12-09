# Spec: Does it open?

## Behaviors
- **Given** any chat, **when** you type a skill's slash command or name it in words, such as "run cross critique on my login folder" or "grill me", **then** it opens straight away, with no question.
- **Given** a skill you already opened, **when** one of its own steps starts another skill, such as /cross-plan starting grill-what or /cross-map starting an interview, **then** that skill opens without asking you.
- **Given** a request that names no skill, **when** no skill's one job clearly fits it, such as "make the Save button green" or "build a page for sharing recipes", **then** Claude does the job the normal way and offers no skill, not /cross-mode, /cross-plan or /cross-map.
- **Given** a request that names no skill, or asks an open skill for another skill's job, **when** a skill's one job clearly fits it, such as "find everything wrong with my app", and you say yes to the one-line offer, **then** that skill opens.
- **Given** a one-line offer of a skill, **when** you say no, **then** Claude does the request the normal way, and offers that skill again when it clearly fits a later request in the same chat.

## Rules
- A door is any of: /cross-mode, /cross-map, /cross-plan, /cross-execute, /cross-verification, /cross-research, find-best-practice, research-options, /cross-prototype, /cross-design, /cross-critique, grill-what, grill-how, grill-non-negotiables, grilling, and every door a later plan adds.
- An agent can never open a door by itself. Only these four things open one: the user types it, the user names it in words, the user says yes to an offer, or a step of a door already open names it.
- A helper agent started by a door opens only the doors its own steps name. It never makes an offer, because only the user can answer one.
- Claude never offers /cross-mode, /cross-plan or /cross-map for an everyday job, big ones included.
- An offer is one line: the door, what it works on, what the user gets, and anything costly such as several agents or a long wait.
- Inside an open door, a request for another door's job that is not one of its steps gets an offer, as in a plain chat.
- The rule holds in every project and for anyone who installs the stack, with nothing to set up.
- Everything that works today keeps working, such as /cross-map starting an interview or /cross-plan starting grill-what.

## Examples
| Input | Expected output |
|-------|-----------------|
| "/cross-critique src/login" | /cross-critique opens |
| "run cross critique on my login folder" | /cross-critique opens |
| "grill me on this idea" | grilling opens |
| "The shopping list shows eggs twice, fix it" | Claude fixes it the normal way. No offer |
| "Build a page for sharing recipes" | Claude builds it the normal way. No offer |
| "Find everything wrong with my app" | "Want me to open /cross-critique on the whole app? It looks for problems and makes a ticket for each. It changes no code, and it starts several agents, so it takes a while. (yes/no)" |
| "Is my recipe app a mess?" | One-line offer of /cross-design |
| "How do other apps do login?" | One-line offer of /cross-research |
| No to the /cross-critique offer, then "and everything wrong with signup?" | The /cross-critique offer comes again |
| Inside /cross-plan: "find everything wrong with the login code first" | One-line offer of /cross-critique |
| "why does this test fail?" | Claude answers. /cross-execute does not start |

## Not shown in the demo
- What happens inside each door once it is open: that is each door's own skill.
