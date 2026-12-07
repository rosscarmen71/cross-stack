---
status: accepted
---

# A Camp Challenger on a different model looks for missed Schools of Thought

Every research part, of every Output Type, gets one more fresh sub-agent after its researchers: the Camp Challenger. It sees only the researchers' claims, never the brief. It looks for Schools of Thought they missed and for evidence against their claims, and its new Findings go through the Link Checker like any other. It runs on a different model from the Research Agent's: Sonnet when the Research Agent runs on Opus, and Opus otherwise. We chose this because deep research tools stay one-sided on contested questions most of the time. Agents on the same model tend to agree too early. An independent check on another model catches a missed camp more cheaply than a debate.

## Considered Options

- **Camp-first search method only, no extra agent.** Costs nothing, but the agent that found the camps would be the one checking its own blind spots.
- **One researcher per camp (STORM-style), plus a challenger.** Draws on more varied sources, but costs 3–6 more agents per part, and the camps must be guessed before any search.
- **Debate between researchers.** Published studies find it often does not beat independent sampling, and it converges early when every agent runs on the same model.

## Consequences

- Every part costs one more sub-agent. The rule lives in both scope playbooks (ADR 0009).
- The `standards` playbook also gets a camp-first search method, so the Camp Challenger checks a map that already exists rather than drawing one from nothing.
