---
status: accepted
---

# Helpers are used on purpose, with no limits of our own

An agent starts a `Helper` every time that would make the result clearly better, even if it costs more, and never just because it can. A rule about when to split decides this, at every level, instead of a limit on how many agents run or how deep they go. Claude Code's own limits are the safety net. We chose this because the user's big jobs lost quality when one agent did them alone, while every handoff can lose details, so what matters is whether a split helps and not how many agents there are.

This supersedes [ADR 0019](0019-slot-budgets-replace-parallel-entries.md), which gave every agent a share of a fixed limit.

## The rule

- **Making:** do it yourself unless you can name what a `Helper` would make better.
- **Looking up:** hand off big searches, and do quick ones yourself.
- **Splitting:** only into separate parts that share no files and whose shared choices are already made. It takes 3 or more parts of real work, or 2 big ones.
- **Helpers of `Helpers`:** the same test. An agent hands down pieces of its job, never the whole, and stays responsible for the result.

## Considered Options

- **Hard limits, such as 10 agents at once and 4 levels.** Predictable, but there is no agreed number to copy, and neither pstack nor Matt Pocock's skills build one. Matt [leaves it to the tool](https://github.com/mattpocock/skills/blob/main/.out-of-scope/subagent-recursion.md).
- **Only one agent ever writes.** [Cognition's advice](https://cognition.com/blog/multi-agents-working), because parallel writers make choices that clash. Making the shared choices first deals with that, and plans already make most of them.

## Consequences

- In `/cross-plan`, the agent that interviewed the user writes every `Sub-plan` itself, however many there are. The user chose this over `Helpers` writing first drafts, which would know only what was written down.
- 3 to 5 `Helpers` for one agent is advice, not a limit. `Parallel entries` stays as it is.
- When Claude Code refuses to start an agent, a `Helper`'s piece is done by the agent that wanted it. A check waits for a place and is never skipped.
- A `/cross-execute` run already uses the 3 levels Claude Code allows by default, so a `Helper` there whose part is too big tells its builder, who splits it.
- A run starts by saying only what is certain, and never estimates how many agents it will use.
- Every rule and block an agent is under must reach the `Helpers` below it, which Claude Code does not do by itself for an agent's own hooks. [ADR 0018](0018-typed-helpers-carry-inherited-rules.md) says how they do.
