# Spec: /cross-design sessions

## Behaviors
- **Given** the user types `/cross-design` with something new to build, **when** the idea is vague, **then** it first asks the user what they want, in the `grill-what` way, before drawing any design.
- **Given** a request for something new, **when** it shows designs, **then** it shows 2 or 3 really different designs, or 1 when there is only one good way, with the recommended one first and what is good and bad about each.
- **Given** the user picks a design that is less well organized or harder to use than the recommended one, **when** it answers, **then** it pushes back exactly once, with the reason, and goes with the user's choice if they keep it.
- **Given** the user turns down every design shown, **when** it answers, **then** it asks what is wrong with them and draws new ones from that answer.
- **Given** the user asks about what exists and names no part, **when** it looks, **then** it looks at the whole project and gives most weight to the parts changed most often recently.
- **Given** a request about what exists, **when** it has looked, **then** it opens one temporary page in the browser with the big picture and at most 5 improvements, most important first, each with a now and after picture, or says "nothing is wrong".
- **Given** the user asks one question, **when** it answers, **then** it shows 2 to 4 clearly different choices, recommended first, or 1 when there is only one good answer.
- **Given** a design the user is about to agree on, **when** the session ends, **then** it shows the agreed design as a picture plus a short story of using it (one concrete change and what it touches), and only then asks whether the user agrees.
- **Given** the user agrees and there is something to build, **when** the session ends, **then** it offers `/cross-plan` in the same chat, with the design as its starting point.
- **Given** an agent that plans or builds, **when** it meets a design choice that other parts depend on and that the plan left open, **then** it asks `/cross-design`, gets one answer and carries on, and the choice appears in the plan or the report.
- **Given** an agent that builds, **when** the plan already decides the choice, **then** it follows the plan and does not ask.
- **Given** an answer that would give the user something different from what they approved, **when** an agent gets it, **then** the user is asked: right away when hands-on, and first thing in the report when hands-off.
- **Given** `/cross-critique` meets an organization or architecture question, **when** it asks `/cross-design`, **then** it gets back whether it is really a problem and, if so, one better way; if it is fine, no ticket is made.
- **Given** the user types `/cross-design` for something that is not a design question (a bug, how a screen looks, a step of a plan), **when** it answers, **then** it says so, names what fits better, and does nothing else.

## Rules
- It never changes the project's code.
- It saves nothing of its own: no design file, no picture of the project, no list of turned-down ideas, no glossary words and no decision records. The temporary page is not in the project.
- It never overrules the user, and pushes back at most once per choice.
- It never invents problems: "nothing is wrong" is a valid answer.
- It never adds pieces nobody needs, and never makes something harder to use so the inside is tidier.
- It opens only as a door: when the user types or names it, says yes to a one-line offer, or a step of another skill names it.
- Its principles, in order: the user decides; easy to use beats tidy inside; a lot inside, little to learn, things that change together sit together; design as if known from the start; remove before adding; only real needs; show, don't lecture.
- Skills are also judged by Anthropic's guide to writing skills.
- It is never asked about plain bugs by `/cross-critique`.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-design I want a skill that attacks my code` | One sharpening question, then 2 or 3 designs side by side, recommended first |
| User picks design B over recommended A | One push back with the reason; on "still B", it goes with B |
| `/cross-design is this repo a mess?` | A temporary page: big picture, at most 5 improvements, most important first |
| `/cross-design is this repo a mess?` on a tidy repo | "Nothing is wrong", and no invented improvements |
| `/cross-design one skill or two?` | 2 to 4 choices, recommended first |
| A builder asks "where do the delete rules go?", plan silent | One answer; the builder carries on; the report lists the choice |
| A builder meets a choice the plan already made | It follows the plan and does not ask |
| `/cross-critique` asks about units worked out in 6 files | "Yes, a problem: keep all units in one file the other 6 use" |
| `/cross-design the shopping list shows eggs twice` | "That's a bug, not a design question. /cross-critique or a plain fix fits." Nothing else |
| `/cross-design make the Save button green` | "That's how a screen looks…", names what fits, nothing else |

## Not shown in the demo
- How golden standards are found and named; that belongs to Map: Research that finds the gold-standard guide.
- When `/cross-plan` offers a session; that belongs to Plan: /cross-plan.
- Linking to an existing `/cross-critique` ticket; that belongs to Plan: /cross-critique.
- How it calls `architect`, and how many designers it uses.
- The real content of designs for a real project; the designs and repo pictures in the demo are made up.
- That nothing is written to disk; the demo cannot show the absence of files.
