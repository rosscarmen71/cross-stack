# Spec: Where you hear about it

What `03-where-you-hear-about-it.html` shows, moment by moment, for the waiting-list build of `01-old-bugs-and-tests-that-cant-be-trusted.spec.md`'s Examples. The rule numbers point to that spec. Each behavior, rule and example is a requirement of plan 44.

## Behaviors

- **Given** the layer is built and four existing Checks fail in `baseline.md`, **when** the fresh judge has looked at them, **then** `old-problems.md` has four lines, O1 to O4, before any Task starts.
- **Given** the photo bug the plan doesn't need, **when** its ticket is made, **then** the chat shows a `news` record with the ticket link that needs no answer, and the run goes on.
- **Given** an open issue labelled `old problem` that already describes the photo bug's cause, **when** the run looks for one, **then** no second ticket is made, and the `news` record and every later line link the old issue.
- **Given** the calendar Check the plan doesn't need, which can't run until the user signs in, **when** the judge has looked at it, **then** the chat shows a `news` record saying what the user could do, and the Plan PR later lists it as Not checked.
- **Given** the same Check when the plan uses the calendar, **when** the judge has looked at it, **then** the chat shows an `only you` question that says the plan waits, and no Plan PR opens until it is answered and the Check runs.
- **Given** the cancelling bug the plan needs, **when** its fix PR opens, **then** the chat shows a `news` record with the PR link; in `Hands-on` the PR waits for the user to merge it, and in `Hands-off` it is merged for them.
- **Given** the fix PR in `Hands-on`, **when** the user closes it, **then** the chat shows a `your choice` question with a recommendation, and no Plan PR opens until it is answered.
- **Given** the email Check that was repaired, **when** the repair is approved, **then** the chat shows nothing, and the Plan PR's `## Checked together` lists the repair.
- **Given** Task 7.1's own verification with only old problems the plan doesn't need, **when** its Task PR opens, **then** its `## Bad news` has one `Not checked:` line for each of them.
- **Given** a finished run with nothing needed still broken, **when** the Plan PR opens, **then** its `## Bad news` starts with the `Not checked:` lines, `## The tour` ends with `Fixed on the way:`, `## Checked together` has the `Repaired:` line, and `## Not included` links the ticket.
- **Given** any moment, **when** the user opens `old-problems.md`, **then** each old problem is one line whose last field shows its state at that moment.

## Rules

- The chat shows questions (red edge, "waits for your answer") and notices (amber edge, "no answer needed"), numbered `Q<k>` together (rule 24).
- A repaired Check never appears in the chat (rule 26).
- Nothing about an old problem appears in the chat or a PR before the judge has proven it old (rule 1).
- Moment 7's final report starts, after the goal, with the `Not checked:` lines when the Plan PR opened, or says which needed part is still broken when it did not (rules 25 and 29).
- The fix PR's base is the Plan Branch, its branch is `cross/plan-<id>-e<n>`, and its `## Why` starts `Already broken before plan <id>.` (rule 11).

## Examples

| Settings | Questions and notices in the chat | Plan PR |
|---|---|---|
| Hands-on, nothing ticked | Q1 news (calendar), Q2 news (ticket #41), Q3 news (fix PR #43) | Opens, with two Not checked lines |
| Hands-on, "You close the fix PR" | as above, plus Q4 your choice | None until Q4 is answered |
| "The plan uses the calendar" | Q1 is `only you`, not news | None until Q1 is answered; the Task PR has no calendar line |
| "An open ticket already describes the photo bug" | Q2 links #38 and says no new ticket was made | Opens, linking #38 |
| Hands-off, "You close the fix PR" | No Q4: the fix PR was merged for you | Opens |

## Not shown in the demo

- In `Hands-off` the user can still say no to a merged fix in the chat; the run then asks the same `your choice` question (rule 12). The prototype only lets you close the PR in `Hands-on`.
- How the records are found: the main agent's `tools/run-questions wait`, from plan 42, prints them as soon as they are written.
- Real PR numbers, the Plan PR's other parts (`## Try all of it`, `## Changed since you approved`, `## New words and decisions`, `## Risk`, `## Choices made for you`), and the Layer Snapshot of plan 39 are left out.
- Old problems found in the middle of a Task (rules 31 to 33) are in slide 9 of `01-old-bugs-and-tests-that-cant-be-trusted.slides.html`.
- The time between moments is made up.
