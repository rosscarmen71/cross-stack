---
status: accepted
---

# One narrow Task is one PR

A `Task` is a narrow but complete slice, as in Matt Pocock's `to-tickets`: it goes through every layer it needs and ends with something the user can use or see. Each `Task` reaches the user as exactly one `Task PR` into the `Plan Branch`, and one `Plan PR` then brings the whole plan into the project. We chose this because the user's PRs were too big to review, and the cause was how plans were cut and that a whole plan shipped as one PR by default, not how PRs were written.

There is no size limit in lines. A `Task` does one thing, and one agent can finish it in one chat.

## Considered Options

- **One PR for the whole plan.** This is the default today, and what Matt's `implement-spec` does. Fewer PRs, but the recent `/cross-prototype` PR was 4,007 lines.
- **A PR for each `Actionable Item`.** Their sizes in past runs went from 3 lines to over 200, and some have nothing to try. `Actionable Items` stay as they are.
- **Each `Task` goes straight into the project**, as pstack does. There would be no large last PR, but the user wants a plan kept apart until they approve all of it.
- **An extra PR when a `Task` ends.** It repeats what the user already approved.

## Consequences

- The first `Task` is the smallest version that works, and later ones grow it. Larger tidying up is a `Task` of its own, before the work that needs it.
- A `Task` that turns out to be two things becomes two PRs, such as `7.3a` and `7.3b`, and the user is told. The run asks first if the user would get something different from what they approved.
- A bug in an approved `Task` is fixed in a small PR of its own, or in that `Task`'s PR if it is still open. `/cross-execute` stops and asks in this case today, because the file is outside the `File Scope`.
- A `Task` at a `Dead End` gets no PR, so an open PR always means that the work is ready for the user.
- The `Plan PR` is long, but holds nothing the user has not approved. It reads as a tour, not a review.
