---
status: accepted
---

# Checks are written Task by Task, and the builder adds its own tests

Just before each `Task` is built, a `Verification Handler` writes its `Checks` from the approved plan. The builder never sees them, and they decide whether the `Task` passes. The builder also writes `Builder Tests` as it works, one small test and then the code for it, as Matt Pocock's `tdd` does. We chose both because each catches what the other misses: a separate agent catches a builder that misunderstood the plan, and the builder catches surprises that nobody could foresee.

This changes two earlier records. [ADR 0001](0001-red-first-verification-layer.md) has every `Check` written before any work starts. They are still written first and still have to fail first, but per `Task`. [ADR 0005](0005-only-a-verification-handler-changes-the-verification-layer.md) forbids builders to write tests at all. They still never see or change the `Verification Layer`.

## Considered Options

- **All `Checks` before any work.** The later ones are guesses about things that do not exist yet, and they arrive as one pile of about 3,000 lines.
- **Only a separate agent writes tests.** Cheaper than both, but its tests are written before the surprises come up.
- **Only the builder writes tests, as Matt does.** Cheapest, but a builder that misunderstands the plan writes a test with the same mistake, and it grades its own work.
- **`Checks` in a PR of their own.** Half of all PRs would have nothing to try.

## Consequences

- This costs the most of the options, and there are more tests to keep.
- A fresh `Judge` runs both kinds, and checks that the `Builder Tests` are honest. Passing them never makes up for a failing `Check`.
- Both go into the `Task PR`, with the test code folded shut and a plain list of what is and is not tested in the description.
