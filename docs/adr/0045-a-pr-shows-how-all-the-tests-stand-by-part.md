---
status: accepted
---

# A PR shows how all the tests stand, by part, and leaves the Task's own tests to the Tests part

Every Task PR and the Plan PR carry a `Layer Snapshot` under the judge's `Tests in plain words` block: one Markdown row per `Area` with its counts and what changed since the Baseline verdict, then the problems that were already there before the PR. The Tests part already says, in words, what this Task tests, so the snapshot only counts and never names a thing that block names. The judge writes it with `show-layer --snapshot`, because the builder never sees a `Check`.

## Considered Options

- **Only the Task's own Checks.** Repeats the Tests part, and still never says how everything else stands.
- **A picture of the page.** Unreadable in email and to a screen reader, and one more file to keep per PR.
- **A tenth part of the PR.** Plan 36's nine parts stay as approved; the snapshot lives inside `## Tests` and `## Checked together`.
