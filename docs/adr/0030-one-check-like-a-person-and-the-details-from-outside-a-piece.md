---
status: accepted
---

# One Check works like a person, and the detailed cases test a piece from outside

Each thing the user approved gets one `Check` that uses the real thing as a person would. Its detailed cases are tested on one module, through its `Seam`. A `Check` never looks inside a module, unless the request is about that exact file. We chose this because only the first kind proves what the user will see, only the second is fast enough to cover every odd case, and a `Check` of the inside fails when code is tidied although nothing broke.

This supersedes [ADR 0014](0014-cross-verification-keeps-a-seam-map-and-decides-in-two-tiers.md), with its two-tier weighing. Its Seam Map goes too: `Checks` use the modules the plan names, and are grouped by `Area`. The `Layer View` still shows how the `Areas` fit together.

## Considered Options

- **Everything through the whole app.** It gives the most confidence, but it is slow and fails at random more often. [Google](https://abseil.io/resources/swe-book/html/ch11.html) aims for about 5% of its tests.
- **A fixed mix, such as Google's 80/15/5.** The guides disagree on the numbers: [Kent C. Dodds](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications) puts most of the effort into several pieces working together.
- **Weigh several ways for every `Check`.** Careful but very slow, and the rule above already settles most of them.

## Consequences

- `/cross-verification` compares at least 3 ways only when it sets up a project's first `Checks`, when the rule gives no clear answer, or when a `Check` was fooled or rejected. It picks without asking and leaves one line saying why.
- `Checks` use only the modules the plan names. If it names none, they test the whole thing from outside, so that `Checks` written before the code never force a design on it.
- Once built, every `Non-negotiable` is broken on purpose in a throwaway copy. A `Check` that still passes is made stricter.
