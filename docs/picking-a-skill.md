# Picking a skill

There are three ways in:

- **`/cross-mode`** for almost any job or question, big or small. It does the job itself and ends in a PR you merge, or answers.
- **`/cross-plan`, then `/cross-execute`** for a change you want planned and approved first, then built by agents that can't grade their own work.
- **`/cross-map`** for an idea with too much undecided for one chat. It ends in plans for `/cross-execute`.

The other doors do one job each. Type one when you already know you want that job.

## Which one do I type?

![Which skill to type, depending on what you have](images/pick-a-skill.svg)

## The doors

| Door | Use it when | It gives you |
|---|---|---|
| `/cross-mode` | You want almost any job done, or a question answered, in your in-depth way | An answer, or the job done and proven as one PR you merge |
| `/cross-map` | You have an idea with too much undecided for one chat | A map of decision tickets, settled one per chat, usually ending in approved plans, and one PR for each map with its decisions and new words |
| `/cross-plan` | You want a change planned so that agents can build and verify it | An approved plan, one Sub-plan per Task, and demos |
| `/cross-execute` | You have an approved plan | The work, verified, as Task PRs and one Plan PR that only you merge |
| `/cross-verification` | You want the Checks for a plan without running it, or first tests for a project, or better ones, as a PR | Checks with a Coverage Map per Area of the project. `/cross-execute` normally runs this for you |
| `/cross-research` | You want something found out with sources, and aren't sure which kind of research | One report |
| `/find-best-practice` | You want to know how a thing is usually done, and which way to follow | A report with the camps and a pick |
| `/research-options` | You are choosing between ways to do one thing | The strongest ways and one pick |
| `/cross-prototype` | It's easier to choose by trying it than by talking about it | Small versions that really run, then your pick and a note |
| `/cross-design` | You have a system or architecture question | Designs to choose from, or help with one decision, ending on a design you agree on |
| `/cross-critique` | You want everything wrong with some code or a skill found | One parent ticket, and one ticket for each proven problem |
| `/cross-survey` | You want people's views on a topic or a stuck decision. Claude never offers it: type it, or add a `Survey:` ticket to a map | A survey in the survey editor, ready for you to send |
| `grilling`, `/grill-what`, `/grill-how`, `/grill-non-negotiables` | You want to be interviewed until an idea is pinned down. `/grill-what` pins down what you want, `/grill-how` how to build it once that is settled, and `/grill-non-negotiables` the requirements you will not trade away | A list of decisions, directions or must-haves, each one made specific |

`/cross-execute` writes the Checks Task by Task, each Task's just before it, and its builders write Builder Tests of their own.

A door opens when you type it, name it in words, or say yes to Claude's offer, or as a step of a door you already opened, such as a plan ticket on a map you started, which follows `/cross-plan` with you. Claude offers one only when its one job clearly fits ([`rules/cross-doors.md`](../rules/cross-doors.md)).
`/why`, `/correct`, `/reflect`, `/recall`, `/bro`, `/ketchup` and `/cross-teach` start only when you type them.
`/how`, `/swarm`, `/arena`, `/interrogate`, `/architect`, `/no-comments`, `/blast-radius`, `/show-me-your-work` and `/figure-it-out` start when you type them or when a step of a skill names them, never on Claude's own.
`/cross-research` can also be started by another skill, with a `Caller:` line.
When you type a research skill, its report comes back as the key points in chat and the whole report as a Report Page, a drawn page that opens by itself. Another skill gets the text only.
`/cross-prototype` can also be started by another skill, and it builds nothing until you say go.
`/cross-survey` is never offered, and no other skill makes a survey. It opens only when you type it or name it, or from a `Survey:` ticket you added to a map.

## What the two main skills call for you

You never need to type these during a plan or a run. They are listed so the names in a report make sense.

![The skills that /cross-plan and /cross-execute call for you](images/calls.svg)

Every skill, with where it came from, is listed in the [skill catalogue](skill-catalogue.md).

## Is the stack the right tool?

| The change | Use |
|---|---|
| Several separately testable parts, where you care that the result matches what you pictured | `/cross-plan` and `/cross-execute` |
| A one-line fix, a rename, a typo | `/cross-mode`, or ask Claude directly. Planning, Checks and Judges cost more than the change |
| An idea you are still shaping | A grill skill first, then `/cross-plan` once you know what you want |
| An idea with too much undecided for one chat | `/cross-map`, which ends in plans for `/cross-execute` |
| A project where nothing can be run or checked | Start with `/create-verification-skill`, or expect many requirements to be reported as uncovered |
