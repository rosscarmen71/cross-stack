# Spec: How the adapted poteto-mode routes a request

## Behaviors
- **Given** the adapted poteto-mode is running in Claude Code, **when** the request is a read-only question about how code works, **then** it follows the Investigation playbook and runs /how with parallel explorers.
- **Given** the adapted poteto-mode is running in Claude Code, **when** the request is a read-only question about why code is the way it is, **then** it follows the Investigation playbook and runs /why with parallel investigators.
- **Given** the adapted poteto-mode is running in Claude Code, **when** the work is a standing multi-day program for a fleet of agents, **then** it follows its Orchestrate playbook, runs the workers locally in separate worktrees, and says so.
- **Given** the adapted poteto-mode is running in Claude Code, **when** the work is large, cross-cutting or to be left unattended, **then** it follows the figure-it-out playbook, even if a narrower playbook fits.
- **Given** the adapted poteto-mode is running in Claude Code, **when** the request is a reported bug, **then** it first reproduces the bug on the real surface with control-ui or control-cli, then follows the Bug fix playbook to a root cause and a proven fix.
- **Given** the adapted poteto-mode is running in Claude Code, **when** the request is a measured slowness, **then** it follows the Perf issue playbook and vets every measurement with benchmark-checklist before reporting it.
- **Given** the adapted poteto-mode is running in Claude Code, **when** the request is new or changed behavior, **then** it follows the Feature playbook, names the data shape first, and uses architect for code that crosses a function boundary.
- **Given** the adapted poteto-mode is running in Claude Code, **when** the request is a behavior-preserving change to structure, **then** it follows the Refactoring playbook.
- **Given** the adapted poteto-mode is running in Claude Code, **when** it meets a which-approach question whose answer could be observed by running something, **then** it follows the Prototype playbook and lets the result decide instead of asking the user.
- **Given** the adapted poteto-mode is running in Claude Code, **when** the work spans phases or stacked PRs, **then** it follows the Multi-phase plan playbook, runs the work locally instead of on a cloud machine, and says so.
- **Given** the adapted poteto-mode is running in Claude Code, **when** no bundled playbook fits the request, **then** it follows the figure-it-out playbook.

## Rules
- Before routing, poteto-mode restates the user's goal and the problem in its own words in its first message, as the pstack original does.
- Once a playbook is matched, its steps are copied into the to-do list word for word before any task-specific to-dos; a skipped step stays with `skip: <reason>`.
- Every playbook named here exists in the adapted poteto-mode, with nothing Cursor-only left in it.

## Examples
| Input | Expected output |
|-------|-----------------|
| "how does the verification hook decide what to refuse?" | Investigation → /how |
| "the Plan View stops refreshing after a save" | reproduce in the real Plan View with control-ui, then Bug fix |
| "migrate every skill to the new glossary words" | figure-it-out |
| "run this whole migration over the next week with a fleet of agents" | Orchestrate, workers run locally in worktrees, says so |
| "split this into 4 stacked PRs" | Multi-phase plan, run locally, says so |

## Not shown in the demo
- Playbooks left off the tree to keep it readable: Hillclimb, Runtime forensics, Trace forensics, Visual parity, Authoring or modifying a skill, Eval, Babysit, Shipping, Autonomous run, Autopilot-full, Autopilot-stack, Session pickup, Pause safely, Worktree cleanup, Opening a PR. They are adapted too; Shipping also runs locally and says so.
- The non-negotiables poteto-mode applies along every route (unslop for prose, deslop before commit, no-comments before review, show-me-your-work for long runs).
- How poteto-mode tells the request types apart; the tree shows the outcome of that judgment.
