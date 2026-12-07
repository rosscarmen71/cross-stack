# Spec: A full /cross-prototype run

## Behaviors
- **Given** `/grill-how` is grilling a how question with 2 or more real approaches that are easier to judge by seeing them run, **when** it offers a prototype, **then** it names `/cross-prototype`, says it costs more than a normal question, and waits for yes or no.
- **Given** the user says yes, **when** `/grill-how` calls `/cross-prototype`, **then** the call carries `Caller: grill-how`, the question, and the plan's demo path if there is one, and the run goes on in the same chat.
- **Given** a call with a demo, **when** `/cross-prototype` starts, **then** it skips `/grill-what` and takes the demo as the what.
- **Given** a call that names no approach, **when** it has looked in the project's code and made at most 5 web searches, **then** it shows the best 3–4 approaches with how each works, a rough size (S/M/L), a drawback and a source, plus one "also considered" line, before building anything.
- **Given** that list, **when** it asks first, **then** the message names each option to build, what is real and what is dummy in each, its size in lines and files, and one line on why that number of options, and it offers yes / no / change.
- **Given** a yes, **when** the options are built, **then** each one has a one-line run command, opens in its own tab, has something to press when there is something to try, and each part is tagged REAL or DUMMY.
- **Given** built options, **when** the user asks for more real code in one option, **then** only that option changes, its new size is stated, and the loop continues.
- **Given** built options, **when** the user asks for something the demo does not show, **then** it says this changes the what, builds it, and leaves the demo alone.
- **Given** the user approves an option, **when** the save question is asked, **then** it offers exactly: current plan, another plan, project `prototypes/`, don't save.
- **Given** the user saves into a plan, **when** the prototype is saved, **then** only the picked option is kept, and one old → new list of plan changes is shown.
- **Given** that list, **when** the user says yes, **then** only the listed changes are made, only in the picked plan, and each new `how` line names the prototype folder and option it comes from.

## Rules
- The transcript's wording is an example. The order of the moments (offer → approaches → ask first → build → revise → verdict → save question → list of plan changes) is the rule.
- Nothing is built between the offer and the user's yes to the ask-first message.
- The real source (here `serve-plan.py`) is never edited. A higher-fidelity option runs on a copy of it or imports it.
- Only the picked option is kept in the saved folder.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan 5 demo "refresh within ~1 s", question "how does the page learn the plan changed?" | Options A (the page checks, ~60 lines, 2 files) and B (the server announces, ~90 lines, 2 files). WebSocket is not built because it needs a new dependency |
| "Try it on a copy of the real server. And highlight the lines that changed." | B now runs on a copy of the real server: ~170 lines, 3 files. Highlighting is named as a change to the what |
| Approve B → save in plan-5 → yes to the list | `plan/plan-5/prototypes/01-plan-view-refresh/` with README and `option-b-sse/`; in plan 5, 1 `how` line replaced, 1 added, and the rule and demo 01 updated |

## Not shown in the demo
- Plan 5, its demo and the numbers in the transcript are made up for illustration.
- The no-demo path. It is shown in demo 01.
- The reject-all path. It is shown in demo 02.
- The suggestion of a deeper look, which is off until the user says `/cross-research` is ready.
