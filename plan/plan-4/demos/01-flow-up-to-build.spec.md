# Spec: /cross-prototype flow, up to the build

## Behaviors
- **Given** a call with a demo, **when** the agent has proposed its options and the person says yes, **then** the demo is the what and the build starts.
- **Given** a call with a demo, **when** the person does not say yes to the proposed options, **then** nothing is built and nothing is saved.
- **Given** a call with no demo and a clear request, **when** the agent has stated the what in one sentence and the person says yes to it and to the proposed options, **then** the build starts and no interview is run.
- **Given** a call with no demo and a clear request, **when** the person does not say yes to the stated what and the proposed options, **then** nothing is built and nothing is saved.
- **Given** a call with no demo whose what can't be stated without guessing, **when** /grill-what has defined the what and the person says yes to the proposed options, **then** the build starts.
- **Given** a call with no demo whose what can't be stated without guessing, **when** /grill-what has defined the what but the person does not say yes to the proposed options, **then** nothing is built and nothing is saved.
- **Given** a call that references a demo, **when** that demo does not exist, **then** it says it can't find that file, builds nothing and waits.

## Rules
- Anyone can start it: a person (`/cross-prototype <anything>`), `/grill-how`, `/grill-how-with-docs`, any skill or agent identifying itself with a `Caller:` line, and a hands-on `/cross-execute` run. Every caller follows the same flow.
- It always runs in the chat the person is in. There is no background builder.
- Nothing is built before a person says yes, whoever called it. The ask-first message lists each option with its REAL and DUMMY parts and size, says in one line why that number, includes the one-sentence what when there is no demo, and lets the person add or drop options.
- With an approach named by the person, it looks up no others. Otherwise it checks the project's code, then makes at most 5 web searches, stopping early when one finds nothing new. It opens every page it cites, and reuses research already done on the question.
- It shows the best 3–4 approaches and one "also considered" line.
- Two options are different only if switching later means rewriting code, not changing a setting. Visual options differ in layout or interaction.
- A visual question gets 3 options by default and at most 5. A logic question gets one per truly different approach.
- It suggests a deeper look with `/cross-research` only when sources disagree, fewer than 2 workable approaches were found, or the choice is hard to undo. It runs only on a person's yes, and is off until the user says that skill is ready.
- With a demo, the agent never changes the what on its own; a conflict with it is raised to the person.
- With a missing demo, it suggests no other demo. When the demo exists but it is unclear which part is meant, it asks.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-prototype how should the Plan View refresh when the plan file changes?` (no demo) | One ask-first message: "What: the Plan View updates by itself when its plan file is saved. 2 options: the page checks, or the server announces. Build them? (yes/no/change)" |
| `/cross-prototype the Plan View checking the file every second` | The approach is named: no lookup, 1 option, then the ask-first message |
| `/cross-prototype make the plans nicer` (no demo) | The what can't be stated without guessing: `/grill-what` runs first |
| `/grill-how` in cross-plan step 3, demo `plan/plan-5/demos/01-live-refresh.html` | The demo is the what; it asks before building options for how |
| Reference to `plan/plan-5/demos/09-refresh.html` (does not exist) | "I can't find `09-refresh.html`." Nothing is built |
| The person answers "not now" to the ask-first message | Nothing is built, nothing is saved |

## Not shown in the demo
- Who called it: every caller follows the same tree.
- The "change" answer: the list is changed and the same question is asked again.
- The wording of the ask-first message, how approaches are found, and the deeper look.
- That an agent caller still gets a person's yes; the tree shows only "person says yes".
- The rule may change later so that agents can prototype and judge on their own (plan context `[future]`).
