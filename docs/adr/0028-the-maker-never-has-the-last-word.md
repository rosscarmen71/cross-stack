---
status: accepted
---

# The maker never has the last word

The agent that made something never decides that it works. A fresh agent does, in every cross skill, without hearing the maker's reasoning, and the only exception is a change to nothing but wording, such as a typo. It also looks for cheating when every `Check` passes, because code can be fitted to a `Check` without the `Check` being touched. We chose this because honest checking is the user's first reason for using agents at all, ahead of better work, speed and usage.

This extends [ADR 0003](0003-a-fresh-judge-runs-every-verification.md) and [ADR 0005](0005-only-a-verification-handler-changes-the-verification-layer.md), which cover `/cross-execute` only and have the `Judge` investigate failures only.

## Considered Options

- **Let the maker check its own work.** Anthropic's [advice for Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) is not to use sub-agents for this, because the model checks itself. It is cheaper, but Anthropic also found that [agents go easy on their own work](https://www.anthropic.com/engineering/harness-design-long-running-apps).
- **Rely on telling agents not to cheat.** Strict wording nearly stopped one model in [ImpossibleBench](https://arxiv.org/html/2510.20270v1) and barely helped in [METR's tests](https://metr.org/blog/2025-06-05-recent-reward-hacking).
- **Hide the `Checks` everywhere.** It nearly ends cheating but makes honest work harder, so only `/cross-execute` does it. Elsewhere the maker may read `Checks` and add new ones, but not change existing ones.

## Consequences

- What the user judges themselves, such as a plan or a prototype, needs no fresh agent first. The user has the last word.
- A small change gets one fresh agent, as in pstack. Changing what a skill tells an agent to do is never only wording, because the skill then acts differently.
- A suspected cheat that the `Judge` cannot prove does not fail the `Task`. It is one line on the `Task PR`.
- For each finished `Task` and once at the very end, the `Judge` reads the new code next to the plan, tries something the `Checks` did not, and fails the work only for a cheat it can prove by running something.
- Every changed `Check` is reviewed by a second fresh agent before anyone relies on it, including one changed in the middle of a `Task`. The plan must have asked for the change, or it must be a repair that still demands the same thing ([ADR 0027](0027-one-set-of-checks-describes-today-and-a-plan-lists-what-it-changes.md)). It may not check less, and it must fail when the code is broken on purpose.
- After a failed fix, a fresh agent takes over with a list of what was tried, and must try something different. When the run asks the user is in [ADR 0033](0033-fixes-have-no-limit-and-a-run-asks-only-at-a-dead-end.md).
- No protection catches everything: in ImpossibleBench, AI reviewers found 42 to 65% of the cheating on realistic tasks. That is why several are used together.
