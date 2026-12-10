# Spec: Where a request goes

The behaviors of `02-where-a-request-goes.html`, one per path, copied word for word from its tree. Every behavior, rule and example is a requirement.

## Behaviors

- **Given** the user typed /cross-mode or sent a later request in the same chat, **when** the request could mean two really different things and a wrong guess would build the wrong thing, **then** it says what it understood, asks that one question with its recommendation, and goes on once answered.
- **Given** the user typed /cross-mode or sent a later request in the same chat, **when** the user wants an answer about the project, **then** it follows playbooks/investigation.md and answers with a picture plus text, changing nothing and opening no branch and no PR.
- **Given** the user typed /cross-mode or sent a later request in the same chat, **when** the user wants a bug fixed, something changed, something new, something faster, something tidier, a broken test repaired or PRs for /correct's fixes, **then** it does the job itself with the matching playbook and ends in one Job PR.
- **Given** the user typed /cross-mode or sent a later request in the same chat, **when** the user wants an approved plan built, **then** it says "Opening /cross-execute on plan <id>…" and follows /cross-execute's SKILL.md.
- **Given** the user typed /cross-mode or sent a later request in the same chat, **when** the user wants problems found in their code or skills, **then** it says "Opening /cross-critique on <target>…" and follows /cross-critique's SKILL.md.
- **Given** the user typed /cross-mode or sent a later request in the same chat, **when** the user asks a design question, wants to see the design before a job, or brings a 🏗️ critique ticket, **then** it says "Opening /cross-design on <what>…" and follows /cross-design's SKILL.md.
- **Given** the user typed /cross-mode or sent a later request in the same chat, **when** the user wants to see a few versions to choose from, **then** it says "Opening /cross-prototype on <what>…" and follows /cross-prototype's SKILL.md.
- **Given** the user typed /cross-mode or sent a later request in the same chat, and the user has said /cross-research is ready, **when** the user asks what others do, **then** it opens /cross-research the same way.
- **Given** the user typed /cross-mode or sent a later request in the same chat, and the user has not said /cross-research is ready, **when** the user asks what others do, **then** it neither opens nor offers /cross-research, answers from what it can read in one or two trusted pages, and marks the answer as a guess.
- **Given** the user typed /cross-mode or sent a later request in the same chat, **when** the user asks for a plan or a map, **then** it never opens or offers /cross-plan or /cross-map, says /cross-mode doesn't write plans or maps, and offers to do the job itself (yes/no).
- **Given** the user typed /cross-mode or sent a later request in the same chat, **when** nothing above fits, or the job is large or cross-cutting, **then** it reads figure-it-out's SKILL.md, designs the steps with it, and does them; a job that changes the project still ends in one Job PR.

## Rules

1. **The routing table** lives in `skills/cross-mode/SKILL.md`, section `## Where Each Request Goes`, one row per kind of request, naming the playbook or the door. Each Task of this plan adds its own rows.
2. **The door a request asks for opens straight away.** The chat says one line, `Opening /<door> on <what>…`, reads the door's `SKILL.md` with the Read tool (at `.claude/skills/<door>/SKILL.md` in the project, else `~/.claude/skills/<door>/SKILL.md`, as `rules/cross-doors.md` says) and follows it. This is a step of an open door naming another (way 4 of `rules/cross-doors.md`).
3. **Another door during a job is offered, never opened.** If the job under way would like a second door (such as `/cross-design` in the middle of a feature, or `/cross-prototype` to compare looks), the chat makes one offer in the form `rules/cross-doors.md` "Offers" gives, ending "(yes/no)", and starts nothing until the user answers. On a no it carries on without it. 🟡 "first door" is read per request: each new request's own door opens straight away.
4. **Never `/cross-plan` or `/cross-map`.** No line of `skills/cross-mode/` tells the chat to read their `SKILL.md`, and the only lines naming them say that `/cross-mode` never opens or offers them.
5. **Research waits.** Until the user has said `/cross-research` is ready, the chat neither opens nor offers it. It answers from what it can read itself, at most one or two trusted pages, and says it is guessing (`principle-work-like-a-professional`, "When you aren't sure").
6. **Other skills go to `/cross-research` for research,** never straight to `find-best-practice` or `research-options` (ticket 56).
7. **Large or cross-cutting work** (a migration across many places, an ambitious change in many parts) goes to `figure-it-out` even when a narrower playbook fits, as pstack's poteto-mode says. The ten long-job abilities (working alone until done, looking after a PR, and the rest) are [Plan: /cross-mode: long jobs](https://github.com/rosscarmen71/cross-stack/issues/97); until it is built they go to `figure-it-out` too.
8. **A job that changes size partway** switches playbook and says so in one line, such as "This is bigger than a small change: switching to figure-it-out". It never goes to `/cross-plan`.
9. **The playbook's steps go into the to-do list,** copied word for word before any other to-do, as pstack does. A step it does not do stays with `skip: <reason>`.
10. **It stays on** for every later message in the chat until the user says stop or starts a new chat.

## Examples

| Request | Outcome |
|---|---|
| "how does the shopping list get built?" | an answer with a picture; `git status` and the branch list unchanged |
| "build plan 47" | `Opening /cross-execute on plan 47…` |
| "find everything wrong with recipe-box" | `Opening /cross-critique on recipe-box…` |
| "is my recipe app a mess?" | `Opening /cross-design on recipe-box…` |
| "show me three layouts for the recipe card" | `Opening /cross-prototype on the recipe card…` |
| "how do other apps do login?" (research not ready) | an answer marked as a guess, no `/cross-research` |
| "make a plan for dark mode" | "/cross-mode doesn't write plans or maps. Want me to just build dark mode? (yes/no)" |
| "move every screen to the new router" | "This is large: using figure-it-out to design the steps." |
| "share recipes", and the job's design question comes up | `/cross-design`'s agent playbook, not the door; if the user had asked to see the design first, `Opening /cross-design…` |
| during "share recipes", the chat would like three looks to compare | one offer of `/cross-prototype` (yes/no), nothing opened |

## Not shown in the demo

- Which jobs it does itself is `03-jobs-it-does-itself.html`.
- The one-line "Opening …" message and the offer's wording are shown in `01-a-day-with-cross-mode.html`.
- How a door runs once opened is that door's own skill, unchanged by this plan.
