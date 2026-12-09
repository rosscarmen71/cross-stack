---
status: accepted
---

# Only the user brings a plan into the project

A `Plan PR` is merged only after the user has looked at it and approved it, and no Run Setting changes that. They merge it on GitHub, or tell the run to merge that open PR. A run has two modes. `Hands-on`, the default, means the user also approves every `Task PR`. `Hands-off` means the run merges the `Task PRs` itself. We chose this because tests cannot tell whether a result is what the user meant, and taking a plan back out of the project costs far more than the one click it saves.

This replaces the `Plan merge approval` setting, and the `hands-off` default of `Task merge approval`.

## Considered Options

- **`Hands-off` merges the `Plan PR` too.** It saves a click and lets a waiting plan start overnight, but the project would hold work the user has never seen.
- **A third mode between the two.** Not needed once the `Plan PR` always waits for the user.
- **Build a waiting plan on top of one the user has not approved.** Faster, but a rejected plan could waste the whole next one. The user may want a setting for this later.
- **Stop building while a `Task PR` waits.** Nothing would be redone, but the run would stand still overnight. A `Task` is small, so little is lost when an earlier one changes.
- **Update the `Task PRs` on top after every fix.** They would be redone for each round of changes. Once, after the user approves the PR below, is enough.

## Consequences

- Merging is the approval. The run does not ask again, and merging the `Plan PR` marks the plan done. A yes given before the `Plan PR` is open does not count.
- The run notices merges itself, and deletes the branch of a merged PR on GitHub and locally, as [ADR 0015](0015-a-merge-is-read-from-github-and-run-branches-are-deleted-only-when-their-tip-matches.md) describes. It does not delete the branch of a PR closed without merging until the user says what they want.
- The run never updates the user's own folder after a merge, so the next plan has to start from the latest version on GitHub.
- A requested change goes into the same `Task PR`. The PRs on top of it become drafts until it is approved, and new `Tasks` that need it wait. A change to the `Plan PR` gets a small PR of its own into the `Plan Branch`.
- If the project changes while the `Plan PR` is open, the `Plan Branch` takes that in and is verified again.
