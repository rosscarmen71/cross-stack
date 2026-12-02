---
status: proposed
---

# Research runs in a background Research Agent with a fixed brief

Every call of `/cross-research`, however small, is carried out by a Research Agent started in the background with a brief of exactly five items: the Research Request, the caller's context pasted in as text, the parts with their Research Scope and Output Types in run order, the save decision and path, and the absolute paths to the skill file and only the playbooks that will run. The agent reads nothing beyond that brief unless a playbook it runs tells it to, and it never asks the user; the skill asks every clarifying question before the agent starts. We chose this because what an agent reads is what eats the context window, and research is the activity most likely to read widely. Keeping the reads in a separate agent keeps the main conversation small, and fixing the brief keeps the agent from going to look at the project on its own.

## Considered Options

- **Research inline in the main chat for small requests.** Cheaper for a one-line question, but every source read lands in the user's context, and "small" cannot be judged before the research is done.
- **A brief that lists project paths for the agent to explore.** Lets the agent find its own context, but makes its reads unbounded. Instead the skill pastes in the exact text the agent needs.

## Consequences

- `/cross-research`'s own steps end when the agent is started; the main agent only relays the agent's final message unchanged, and its questions if it is stuck.
- Anything the Research Agent needs from the project must be gathered by the skill or by a playbook, never by the agent deciding to look.
- Extends the split of ADR 0004: how the research is done lives in the agent and its playbooks, not in the caller.
