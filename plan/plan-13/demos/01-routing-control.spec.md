# Spec: cross-mode, how a request is routed

## Behaviors
- **Given** cross-mode is on, **when** a request needs several playbooks (e.g. "research skill routing, then build it"), **then** it lists the playbooks in order, runs only the first, and asks "next: X. Go?" before starting each next one.
- **Given** cross-mode is on, **when** exactly one playbook fits the request, **then** its first line names that playbook and why, and it runs it.
- **Given** cross-mode is on, **when** two or more playbooks still fit after their "Distinct from" notes, **then** it asks "This could be X or Y. Which?" naming both, does not guess, and runs the one the user picks.
- **Given** cross-mode is on and no playbook fits, **when** it offers the closest playbook and the user accepts, **then** it runs the closest playbook.
- **Given** cross-mode is on and no playbook fits, **when** it offers the closest playbook and the user says no, **then** it falls back to the brain-fog playbook to pin down what the user wants.

## Rules
- Only the user starts cross-mode, by typing `/cross-mode` (with or without a task). Claude never starts it on its own.
- Once started, cross-mode's always-on rules apply to every later message in the session.
- Every playbook carries "Distinct from X" notes for its known neighbours, so overlaps they cover never reach the "Which?" question.
- The "Which?" question names both playbooks and waits for the user's answer before any playbook step runs.
- It never switches playbook halfway through a run without telling the user.
- It never runs a second playbook of a multi-playbook request before the user answers "Go".
- It never does the task's work itself instead of following the picked playbook's steps.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-mode research how other tools route skills, then build it into cross-mode` | Lists research then build, runs research, then asks "next: build. Go?" |
| `/cross-mode the Plan View doesn't refresh when the plan changes` | First line names the fix playbook and why, then runs it |
| `/cross-mode sort out the grill-how description` (could be fix or write-a-skill) | Asks "This could be fix or write-a-skill. Which?" and waits |
| `/cross-mode book me a flight` (no playbook fits) | Says no playbook fits, offers the closest; on "no", runs brain-fog |

## Not shown in the demo
- How "fits" is judged: the demo treats the number of fitting playbooks as known. In the skill it comes from each playbook's "use when" line and its "Distinct from" notes.
- The always-on rules (goal restated first, 📖 lines, extraction table, visual + research offer, writing style, pause before irreversible actions) are shown in `05-fake-session.html`, not here.
- What happens inside each playbook is shown in `02-playbooks-change.html`, `03-playbooks-understand.html` and `04-playbooks-choose-or-judge.html`.
