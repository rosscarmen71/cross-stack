---
status: accepted
---

# Fixes have no limit, and a run asks only at a dead end

When a `Check` keeps failing, `/cross-execute` does what pstack does: it does not count fixes. It undoes what did not help, changes its approach, and asks the user only at a `Dead End` or when the choice is really theirs. We chose this because the user wants a run to solve problems as pstack does, which interrupts them less, and accepts that a stuck part can use much more time and usage before they hear about it.

This replaces the limit of 3 failed fixes in [ADR 0028](0028-the-maker-never-has-the-last-word.md), and the `Fix attempts` Run Setting in [ADR 0006](0006-problem-handling-belongs-to-the-execution-agent.md). The rest of both stands.

## Considered Options

- **Ask after 3 failed fixes.** Predictable in cost, but it stops for problems that a fourth, different approach would solve.
- **A fixed order in which each fix is more serious than the last.** It spends extra agents on a set try, whether or not the problem needs them. pstack brings them in only when a fix does.
- **A second agent checks every claim that something cannot be done.** pstack asks for proof instead, and the user sees that proof.
- **Warn later agents about a repeated mistake.** An agent can skip a warning, so pstack adds something that catches the mistake.

## Consequences

- Every fix starts by proving the cause, and is the smallest change, made everywhere the same fault appears. When two fixes fail on the same assumption, that assumption is tested before a third.
- A fresh agent still makes each new fix, knowing what was tried, and a fresh `Judge` still decides whether it worked. Reshaping something only to pass a `Check` is a failed fix.
- A run never lowers the goal to call it finished.
- The user hears about a stuck part right away, and everything that does not depend on it keeps building. After their answer, a fresh agent continues with it and the list of what was tried.
- When a mistake happens a second time, the run adds something automatic that catches it, in a PR of its own that the user can refuse. `/correct` still runs only when the user types it.
