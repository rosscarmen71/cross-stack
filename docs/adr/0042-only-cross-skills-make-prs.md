---
status: accepted
---

# Only cross skills make PRs

Without a plan, a cross skill that finishes a job that changes the project opens a PR, and only the user merges it. Every other skill leaves its changes in the user's folder. We chose this so that the user can use the other skills while building without worrying that one opens PRs. PRs during a plan are covered by [ADR 0035](0035-one-narrow-task-is-one-pr.md) and [ADR 0039](0039-only-the-user-brings-a-plan-into-the-project.md).

| Skill | PR without a plan |
|---|---|
| `/cross-mode` | One for each finished job |
| `/cross-map` | At most one open for each map. Each chat adds its decision records and glossary terms |
| `/cross-verification` | One for a project's first `Checks`, or for bringing existing ones up to par |
| `/cross-plan`, `/cross-research`, `/cross-critique`, `/cross-design`, `/cross-prototype` | None |

## Considered Options

- **`/correct` and `maintain-verification-skill` open their own PRs**, as pstack's versions do. It saves a step, but breaks the one rule the user has to remember.
- **`/cross-map` leaves its files in the user's folder.** This is what it does today, and 25 changed files piled up.
- **A PR for a plan as soon as it is approved.** The user would approve the same plan twice, and a dropped plan would have to be taken back out.

## Consequences

- `/cross-mode` opens PRs for another skill's changes when the user asks. For `/correct`, that is one for each repeated mistake.
- Saved research stays on the user's computer. Research for a map goes into its ticket in full, not onto a side branch, so later chats keep the detail. On a public project, anyone can read it.
- A plan that is not built yet has no copy on GitHub.
