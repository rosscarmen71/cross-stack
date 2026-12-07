# Spec: cross-mode, fake session

## Behaviors
- **Given** a new session, **when** the user types `/cross-mode <task>` and one playbook fits, **then** the first line of the reply names the playbook and why it fits, and the goal is restated before any work starts.
- **Given** cross-mode is on, **when** a reply uses a principle, **then** it prints `📖 Applying principle-<name>` for each one.
- **Given** cross-mode is on, **when** the user sends a later message without typing `/cross-mode`, **then** the message is routed the same way, and a change of playbook is announced in the first line.
- **Given** a message with more than one point, **when** cross-mode replies, **then** it shows a table of each point and where it goes.
- **Given** a request that needs several playbooks, **when** one finishes, **then** it asks "Next: X. Go?" and starts X only on the user's yes.
- **Given** two playbooks fit, **when** cross-mode replies, **then** it asks "This could be X or Y. Which?", says what would make it each one, and starts neither.
- **Given** no playbook fits, **when** cross-mode replies, **then** it says so and offers the closest, and on a no it opens brain-fog.
- **Given** a build that needs a plan, **when** cross-mode picks build, **then** planning starts in the same session by following `skills/cross-plan/SKILL.md`, and `/cross-execute` starts only after the plan is approved and the user says yes.
- **Given** a one-file change with no demo and an obvious result, **when** cross-mode picks build, **then** it makes and checks the change directly, with no plan.
- **Given** decide or compare, **when** the options have been shown, **then** research is offered before any recommendation is made.
- **Given** compare or evaluate, **when** it starts, **then** the user confirms the criteria before anything is compared or scored.
- **Given** an explanation the user still does not follow, **when** they say so, **then** it explains once more with a different visual, and after that offers `/im_not_following`.
- **Given** a finished report, **when** it offers to publish, **then** nothing is published without the user's yes.
- **Given** fix, write-a-skill or build's small lane is running, **when** the work turns out to need a plan, **then** cross-mode stops before editing anything further, says why, lists what is done and what carries over, and asks "Next: plan it. Go?".
- **Given** that question, **when** the user asks for only the part they reported, **then** the first playbook carries on with that part, and its hand-back lists what is still broken.
- **Given** that question, **when** the user says go, **then** planning starts with the findings so far already in the plan, and does not ask about them again.
- **Given** a playbook is running, **when** the user asks a quick question about something else, **then** cross-mode answers it through the playbook that fits, and repeats the open question at the end of the same reply.
- **Given** a playbook is running, **when** the user brings up a new job, **then** it asks whether to pause the current one, and starts the new one only on a yes.
- **Given** a paused job, **when** the new job is done, **then** it names the paused job and where it stopped, and asks whether to go back.
- **Given** the user wants the current job finished first, **when** that job is done, **then** it brings up the waiting one.

## Rules
- The wording in the demo is sample wording. What must match is which parts a reply has and their order, not the exact sentences.
- Every claim about the repo cites `file:line`, an ADR, a commit or a run, or is labelled a guess. Every research finding has a source.
- When another job is waiting on an open question, an explanation leaves out the research offer, so a plain "yes" answers only the waiting question. The user can still ask for research.
- An always-on rule shows only where it applies: no extraction table for a message with one point, no visual for a yes/no answer.
- Each playbook's hand-back matches the specs of demos 02, 03 and 04.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-mode the Plan View doesn't refresh when the plan changes`, then `so why did the timer stop in the first place?` | fix runs, then the second message opens explain without `/cross-mode` being typed |
| `/cross-mode add a link to the ADR folder in docs/README.md` | build, small lane: the change and its check, no plan |
| `/cross-mode sort out the grill-how description` | "This could be fix or write-a-skill. Which?" |
| A fix that turns out to change 3 skills | Stops, lists the 3, and asks "Next: plan the fix for all 3. Go?" |
| During a dark mode plan: `wait, what's the difference between a Judge and a Verification Handler?` | Answers, then repeats the open dark mode question |
| During a dark mode plan: `the arrows in the docs diagram are broken, fix that first` | "Pause dark mode and start it?" |
| `/cross-mode carry on with plan-20` in a later session | Picks the plan up at its open question |
| `/cross-mode book me a flight to Lisbon`, then `no` | Says none fits and offers research, then opens brain-fog |

## Not shown in the demo
- Real results. Bugs, scores, findings, sources and quotes are invented, and nothing runs.
- Free typing. The user can only pick the requests and answers offered.
- How long work takes. "Some minutes later" stands in for it.
- The full `/cross-plan` interview and the `/cross-execute` run, which stay as they are today.
- The fix, write-a-skill and build hand-offs to `/cross-plan` for larger jobs, except in the dark mode example.
- The pause before deleting files or force-pushing. Only publishing and `/cross-execute` are shown.
