---
status: accepted
---

# A Camp Challenger on a different model looks for missed Schools of Thought

Changed on 2026-12-09: the Camp Challenger is now the camp-hunter step of `skills/cross-research/source-rules.md`, the one file of shared research rules.

When people could disagree about the topic of a research part, of any Output Type, it gets one more fresh sub-agent after its researchers: the Camp Challenger. The Research Agent judges this, and uses one when unsure. A plain fact gets none. It sees only the researchers' claims, never the brief. It looks for Schools of Thought they missed and for evidence against their claims, and its new Findings go through the Link Checker like any other. It runs on a different model from the Research Agent's: Sonnet when the Research Agent runs on Opus, and Opus otherwise. We chose this because deep research tools stay one-sided on contested questions most of the time. Agents on the same model tend to agree too early. An independent check on another model catches a missed camp more cheaply than a debate.

## Considered Options

- **A Camp Challenger for every part.** Our earlier design. It also slows down plain facts, where there is nobody to find. Replaced on 2026-12-08 by the agent's judgment.
- **Camp-first search method only, no extra agent.** Costs nothing, but the agent that found the camps would be the one checking its own blind spots.
- **One researcher per camp (STORM-style), plus a challenger.** Draws on more varied sources, but costs 3–6 more agents per part, and the camps must be guessed before any search.
- **Debate between researchers.** Published studies find it often does not beat independent sampling, and it converges early when every agent runs on the same model.

## Consequences

- A part on which people could disagree costs one more sub-agent. The rule lives with the other shared research rules (ADR 0009).
- The Link Checker still runs every time.
- `find-best-practice` also gets a camp-first search method, so the Camp Challenger checks a map that already exists rather than drawing one from nothing.
