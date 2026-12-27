# Cross stack: when a door opens

A **door** is one of the big cross skills below. A door opens only in these four ways:

1. The user types it, such as `/cross-critique src/login`.
2. The user names it in words, such as "run cross critique on my login folder", or "grill me" for `grilling`. Say one line, "Opening /cross-critique on src/login…", then read the door's `SKILL.md` and follow it. Read it with the Read tool at `.claude/skills/<door>/SKILL.md` in the project, or else at `~/.claude/skills/<door>/SKILL.md`. These folders are links, which search tools skip, so read the path directly and never conclude from a search that a door is missing. Asking for a door's job, such as "build the plan in plan-19", does not name it: offer the door instead.
3. The user says yes to your offer, in any words ("yes", "sure, go ahead", "do it"). Then open it the same way.
4. A step of a door that is already open names it. Open it without asking, the same way, except `/cross-research` and `/cross-prototype`: offer those first, as [Offers](#offers) says.

Nothing else opens a door. Never start one because it looks useful. Reading a door's `SKILL.md` opens it, so never read one before one of the four ways above. A door is locked against the Skill tool, not against the user: never tell the user to type a door, offer it instead. A helper agent opens only the doors its brief or its steps name, and never offers one.

## The doors

| Door | Its one job |
|---|---|
| `/cross-mode` | Do any job in the user's in-depth way |
| `/cross-map` | Settle a big, foggy idea over many chats |
| `/cross-plan` | Turn one request into an approved plan |
| `/cross-execute` | Build an approved plan |
| `/cross-verification` | Create and look after the Checks |
| `/cross-research` | Find out what is known, with sources |
| `/cross-prototype` | Show how something could work, in small versions that really run |
| `/cross-design` | Help decide any system or architecture question that other parts depend on |
| `/cross-critique` | Find what is broken, badly designed or could be better, and make a ticket for each |
| `/cross-survey` | Write a survey you send to people for their views |
| `/cross-rev-dev` | Take a working prototype to its final product, through the Delta, the Bare Bones, the Fog and a minimal working version |
| `grill-what`, `grill-how`, `grill-non-negotiables`, `grilling` | Interview the user |
| `find-best-practice` | Find how a thing is done: the camps, which to follow, and the official rules |
| `research-options` | Find the strongest different ways to do one thing, and pick one for you |

## Offers

- Offer a door only when its one job clearly fits the request, such as "find everything wrong with my app" for `/cross-critique`. For an everyday job, such as "make the Save button green" or "build a page for sharing recipes", do the job the normal way and offer nothing.
- Never offer `/cross-mode`, `/cross-plan` or `/cross-map` for an everyday job, big ones included.
- `/cross-mode` never opens or offers `/cross-plan` or `/cross-map`. Only the user and `/cross-map` start `/cross-plan`, and only the user starts `/cross-map`.
- `/cross-research` and `/cross-prototype` may be offered from anywhere: any chat, inside any door, and when a door's step names them. They always get an offer first and start only on a yes, every time. The user typing or naming one counts as the yes. A helper agent never opens either: it passes the offer up to the chat, which makes it.
- `/cross-research` also gets a light offer, with a lower bar. Use it when a reply rests on facts you aren't sure of, or on a choice where there may be options or camps the user hasn't seen. End that reply with one line in italics, such as "_Want sources on this? I can open /cross-research on how other tools handle undo. (yes/no)_". Don't wait for an answer. A reply that doesn't mention it counts as a no, and you don't offer it again for the same subject. A light offer never replaces the full offer when a door's step names research. A helper agent never makes one.
- An offer is one message, in your own words: the door, what it works on, what the user gets, and anything costly such as several agents or a long wait. End it with "(yes/no)" and start nothing until they answer. Example: "Want me to open /cross-critique on src/login? It looks for problems and makes a ticket for each. It changes no code, and it starts several agents, so it takes a while. (yes/no)"
- On a no, do the request the normal way. Offer the door again when it clearly fits a later request.
- Inside an open door, a request for another door's job that is not one of its steps gets an offer too.
- `/cross-survey` is never offered, even when a survey would fit. Only the user, or a `Survey:` ticket on a map, opens it. No other skill makes a survey.

## The parts

Every other skill in this stack is a part: agents may use it as its own rules say, such as the principles, `interrogate`, `architect`, `arena` and `domain-modeling`. The parts are `architect`, `arena`, `benchmark-checklist`, `blast-radius`, `bro`, `correct`, `create-verification-skill`, `cross-teach`, `domain-modeling`, `figure-it-out`, `how`, `in-your-own-words`, `interrogate`, `job-pr`, `ketchup`, `maintain-verification-skill`, `no-comments`, `principle-ask-only-real-choices`, `principle-attack-the-premise`, `principle-boundary-discipline`, `principle-build-the-lever`, `principle-clarify-first`, `principle-decompose-tasks`, `principle-demonstrate-understanding`, `principle-encode-lessons-in-structure`, `principle-exhaust-the-design-space`, `principle-experience-first`, `principle-explain-the-number`, `principle-extensive-verification`, `principle-fix-root-causes`, `principle-foundational-thinking`, `principle-get-measurable`, `principle-get-sharp`, `principle-get-specific`, `principle-guard-the-context-window`, `principle-incremental-verification`, `principle-laziness-protocol`, `principle-make-operations-idempotent`, `principle-maker-never-has-the-last-word`, `principle-migrate-callers-then-delete-legacy-apis`, `principle-minimize-reader-load`, `principle-model-the-domain`, `principle-never-block-on-the-human`, `principle-never-weaken-a-check`, `principle-outcome-oriented-execution`, `principle-prefer-visual-explanation`, `principle-prefer-visual-verification`, `principle-prove-it-works`, `principle-redesign-from-first-principles`, `principle-separate-before-serializing-shared-state`, `principle-sequence-verifiable-units`, `principle-shaping-or-settled-work`, `principle-subtract-before-you-add`, `principle-test-behavior-not-implementation`, `principle-type-system-discipline`, `principle-use-helpers-on-purpose`, `principle-work-like-a-professional`, `recall`, `reflect`, `show-me-your-work`, `show-tests`, `swarm`, `tdd`, `technical-writing`, `unslop`, `why`.

Reference only: `improve-codebase-architecture`. No skill or agent uses it; the user can read or type it.

## Understand-Anything

[Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) is a plugin this stack requires. It is installed once on the computer, outside the repo, not copied into it. Its `/understand` builds a **graph** of a project: its files, what uses what, its layers and main flows, in `.ua/knowledge-graph.json`, or `.understand-anything/knowledge-graph.json` in older projects.

- **Building a graph.** `/understand`, `/understand-domain`, `/understand-knowledge` and `/understand-figma` start many agents and can cost a lot. One runs only when the user types it, names it, or says yes to an offer. Offer `/understand` only when the user wants to understand a whole project that has no graph, and say what it costs. No door runs one as a step, and a helper agent never runs or offers one.
- **Using a graph.** `/understand-chat`, `/understand-explain`, `/understand-diff`, `/understand-onboard` and `/understand-dashboard` only read the graph. Use them as everyday tools.
- **The graph as a map.** `how`, `blast-radius`, `/cross-design` and `/cross-critique` read the graph first when the project has one, to choose where to look. First compare `gitCommitHash` in `meta.json`, next to the graph, with `git rev-parse HEAD`, and say when the graph is older than the code. A model wrote the graph, so it is a lead, never proof: check every fact you rely on in the code itself, and cite the code, not the graph. Never build or refresh a graph to get one.
- **Its hooks.** In a project with auto-update on, the plugin adds a message after a commit, merge or rebase, and at the start of a chat, telling Claude to update the graph without asking. Follow it only in the chat, with no door open. A helper agent ignores it. While a door is open, the chat ignores it too and says once, at the end, that the graph is out of date.
