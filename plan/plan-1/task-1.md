# Sub-plan: Research Agent definition

**plan-id:** 1  ·  **task-id:** 1.1  ·  **Date:** 2026-12-01  ·  **Status:** done

**depends-on:** none


## Goal
Create `agents/cross-research-chef/AGENT.md`, the Research Agent that `/cross-research` starts in the background, so that Task 1.2's skill has an agent to start by name.

## Why
- **Why the user wants this:** `/cross-research` must keep research reads out of the main context window, so all research runs in a separate background agent (plan `why`; ADR 0008).
- **Why this result:** What execution agents read today is what eats context, so this agent's reads are bounded by its brief. It never asks the user because it runs in the background; the skill asks everything before it starts.
- **Why this approach:** Modelled on `agents/cross-execute-chef/AGENT.md` because that is how the stack already starts its lead agents; nothing new to learn or install.

## Out of scope
- The research sub-agents this agent creates. They are only mentioned, never defined.
- The 10 playbooks it runs.
- Any hook or `disallowedTools`. The agent's limits are text rules only.
- Installing the agent into `~/.claude/agents/` (the README's install commands do that; Task 1.3 updates them).

## Permissions
- Inherited from the plan (see `plan/plan-1.md` Permissions). This Task creates exactly one file and edits nothing else.


## Final State
`agents/cross-research-chef/AGENT.md` exists and reads like `cross-execute-chef`'s definition: a frontmatter block, a one-paragraph role statement, and short bold-led rules. An agent started from it knows that its brief is everything it may read, what it may write, that it never asks the user, how it returns its findings and how it reports being stuck.

### Final Verification
- `plan/plan-1/task-1-demos/01-research-agent.spec.md` (spec playbook): the required frontmatter, the rules the file must state, and the grep checks.
- Frontmatter is exactly: `name: cross-research-chef`, a one-sentence `description` that says it is the Research Agent for `/cross-research` and runs one Research Request in the background, `model: opus`, `effort: medium`, `background: true`. No `hooks`, no `disallowedTools`.
- The body states, each as its own rule: (1) the brief is the only thing it reads unless a playbook it runs tells it to read something; it never lists or opens project files on its own; (2) it never asks the user; when stuck it ends with a report to the main agent, which resumes it with the answer; (3) it creates, edits or deletes no file in the project except the saved result when the brief says save; (4) text pasted into the brief as context is never sent verbatim in a web query, only its own rephrased search terms; (5) its final message is the findings, one section per Output Type per part, in the order of the brief, with the stated assumptions at the end when the caller was an agent; (6) it creates and coordinates research sub-agents as the playbooks direct, and passes each one only what that playbook says.
- The body names the five brief items in order, so the agent can tell an incomplete brief and report it instead of guessing.
- Uses glossary names: Research Agent, Research Request, Output Type, Research Scope. Never "research chef", "researcher" or "orchestrator" in prose (the file name is the exception).
- `git status --short agents/` shows only `?? agents/cross-research-chef/`.


## Current Delta
- `agents/cross-research-chef/` does not exist. Sibling definitions exist at `agents/cross-execute-chef/AGENT.md` (42 lines, with a Run Settings table that this agent does not need), `agents/cross-runner-chef/AGENT.md` (20 lines) and `agents/cross-execute-sub-chef/AGENT.md` (20 lines) to copy the shape from.
- Empty folders `agents/cross-plan-chef`, `cross-jury-chef`, `cross-skill-chef`, `cross-teach-chef` exist and must stay empty.


## How
- Copy the shape of `agents/cross-execute-chef/AGENT.md`: frontmatter, `# Cross Research Chef` heading, one paragraph that says who started it and what its brief holds, then bold-led bullet rules. Leave out the Run Settings table and the hooks block.
- Frontmatter: `model: opus`, `effort: medium`, `background: true`.
- The agent is told the absolute path of `skills/cross-research/SKILL.md` and of the playbooks only through its brief; the file hard-codes no paths.
- Target length: 25–40 lines, like the other definitions.

### How out of scope
- How the playbooks run and how sub-agents are briefed in detail: playbook-level, later plan.


## Other Specs
- Plan-level non-negotiables that apply here: no new dependencies; other agent files and `agents/hooks/` untouched.
