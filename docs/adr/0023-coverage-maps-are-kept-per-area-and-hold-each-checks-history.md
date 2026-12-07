---
status: accepted
---

# Coverage Maps are kept per area and hold each Check's history

The `Verification Layer` is one suite grouped by `Area`, and each `Area` has one `Coverage Map` beside its `Checks`. The map holds what each `Check` requires today and its history: the plan that made it, and every later plan that changed, cited or retired it, with the date and the reason. Plans are labels in the map, not folders. We chose this because filing `Checks` by plan leaves older maps describing requirements that a later plan has already changed, and because a map can be read without opening code and works with any test framework.

## Considered Options

- **Tags on each Check in the test code.** This is what the research for plan 14 favors for ticket ids. It needs a different mechanism in every test framework, and the reader has to open code to see the history.
- **One history file for the whole layer.** The simplest to read by machine, but every plan edits it, so plans running at the same time would conflict in it.

## Consequences

- A `Check` and its row in the map can drift apart, so a `Check` has to confirm that they match.
- The per-plan `Coverage Maps` go away. What one plan asked for is found by filtering the maps of every `Area`.
