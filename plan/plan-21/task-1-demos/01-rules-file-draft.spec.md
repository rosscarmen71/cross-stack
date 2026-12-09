# Spec: The rules file, as Claude will read it

The draft below is the demo: the file `rules/cross-doors.md` that every chat loads. The build may tighten its words, but keeps every rule and every door.

---

> # Cross stack: when a door opens
>
> A **door** is one of the big cross skills below. A door opens only in these four ways:
>
> 1. The user types it, such as `/cross-critique src/login`.
> 2. The user names it in words, such as "run cross critique on my login folder" or "grill me". Say one line, "Opening /cross-critique on src/login…", then read the door's `SKILL.md` and follow it.
> 3. The user says yes to your offer, in any words ("yes", "sure, go ahead", "do it"). Then open it the same way.
> 4. A step of a door that is already open names it. Open it without asking, the same way.
>
> Nothing else opens a door. Never start one because it looks useful. A helper agent opens only the doors its brief or its steps name, and never offers one.
>
> ## The doors
>
> | Door | Its one job |
> |---|---|
> | `/cross-mode` | Do any job in the user's in-depth way |
> | `/cross-map` | Settle a big, foggy idea over many chats |
> | `/cross-plan` | Turn one request into an approved plan |
> | `/cross-execute` | Build an approved plan |
> | `/cross-verification` | Create and look after the Checks |
> | `/cross-research` | Find out what is known, with sources |
> | `/cross-prototype` | Show how something could work, in small versions that really run |
> | `grill-what`, `grill-how`, `grill-non-negotiables`, `grilling` | Interview the user |
> | `grill-what-with-docs`, `grill-how-with-docs` | Interview the user and keep the docs up to date |
>
> Later plans add rows for `/cross-design`, `/cross-critique`, `find-best-practice` and `research-options`.
>
> ## Offers
>
> - Offer a door only when its one job clearly fits the request, such as "find everything wrong with my app" for `/cross-critique`. For an everyday job, such as "make the Save button green" or "build a page for sharing recipes", do the job the normal way and offer nothing.
> - Never offer `/cross-mode`, `/cross-plan` or `/cross-map` for an everyday job, big ones included.
> - `/cross-mode` never opens or offers `/cross-plan` or `/cross-map`. Only the user and `/cross-map` start `/cross-plan`, and only the user starts `/cross-map`.
> - Never offer `/cross-research` until the user has said it is ready.
> - An offer is one message, in your own words: the door, what it works on, what the user gets, and anything costly such as several agents or a long wait. End it with "(yes/no)" and start nothing until they answer. Example: "Want me to open /cross-critique on src/login? It looks for problems and makes a ticket for each. It changes no code, and it starts several agents, so it takes a while. (yes/no)"
> - On a no, do the request the normal way. Offer the door again when it clearly fits a later request.
> - Inside an open door, a request for another door's job that is not one of its steps gets an offer too.
>
> ## The parts
>
> Every other skill in this stack is a part: agents may use it as its own rules say, such as the principles, `interrogate`, `architect`, `arena` and `domain-modeling`.

---

## Behaviors
- **Given** the rules file is linked, **when** any chat starts in any project, **then** Claude has the rules above in its context.
- **Given** the README's Install steps, **when** a new person runs them, **then** the rules file is linked into `~/.claude/rules/` with no further step.

## Rules
- The file lists every door that exists in `skills/` on GitHub's `main` when the Task is built, and a list of parts (used by Task 21.3).
- Every rule in plan 21's Final Verification about offers is in the file.

## Examples
| Input | Expected output |
|-------|-----------------|
| `ls -l ~/.claude/rules/` after the install steps | a link `cross-doors.md` → this repo's `rules/cross-doors.md` |

## Not shown in the demo
- The exact list of parts, which is every skill in `skills/` that is not a door.
