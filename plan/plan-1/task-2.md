# Sub-plan: The skill file

**plan-id:** 1  ·  **task-id:** 1.2  ·  **Date:** 2026-12-01  ·  **Status:** done

**depends-on:** 1.1


## Goal
Replace the skeleton `skills/cross-research/SKILL.md` with the seven-step process that takes a Research Request, clarifies it, chooses Output Types, Research Scopes and playbooks, briefs the Research Agent and returns its findings.

## Why
- **Why the user wants this:** The brainstorming side of `/cross-plan` invents examples and recommendations when the user says "I don't know" or "get into the weeds". This skill is what those moments should call instead, and it must also work when the user types it directly.
- **Why this result:** The skill directs the process only; the playbooks hold the research method, which the user wants to design after their own research. Clarifying happens here, up front, because the Research Agent never asks. A fixed five-item brief and inline passing keep the agent's reads bounded (ADR 0008).
- **Why this approach:** Same shape as `skills/cross-plan/SKILL.md` so the cross skills read alike; explicit `Caller:` line because guessing from pasted context is unreliable and a future wiring into `/grill-how` needs an exact contract; ≤200 lines because the file loads into the main window every call.

## Out of scope
- The 10 playbooks: not written, edited or deleted. Referred to by file name only.
- Wiring into `/cross-plan`, `/grill-what`, `/grill-how`, `/grill-non-negotiables`.
- "Teach me" requests (future `/cross-teach`).
- The research sub-agents.
- Installing the skill into `~/.claude/skills/`.

## Permissions
- Inherited from the plan. This Task edits exactly one file.
- Task 1.2: the dictated notes and every `TODO` in `skills/cross-research/SKILL.md` may be deleted without asking; the plan already holds their content.
- The 10 files in `skills/cross-research/playbooks/` must not be created, changed or deleted.


## Final State
`skills/cross-research/SKILL.md` is a complete skill, ≤200 lines, no `TODO`. Given either of the two real transcripts in the plan's Final Verification as an agent-caller input, following its steps yields the Output Types, Research Scope and five-item brief shown in demo 01 presets A and B. Given a human-caller request, it asks until the three gates are closed, then builds the brief and starts `cross-research-chef`.

### Final Verification
- `plan/plan-1/task-2-demos/01-skill-file.spec.md` (spec playbook): section layout, step contents, the input contract and the grep checks.
- `plan/plan-1/demos/01-cross-research-flow.html` + `.spec.md` (interactive-prototype playbook, global demo): the behavior the steps must produce for presets A–F.
- Frontmatter: `name: cross-research`; `description` that (a) says it returns researched findings backed by sources as one or more Output Types, (b) names the trigger wording "I don't know what to do", "not sure", "not sold on this", "get into the weeds", "come up with examples", "explain", "research", "what does this mean", (c) says "teach me" requests are not for it; `disable-model-invocation: false`.
- Sections in this order: Goal; Non-Negotiables; Input; Output; `## 1. Take The Input`; `## 2. Clarify`; `## 3. Split Into Parts`; `## 4. Check Earlier Results`; `## 5. Build The Brief`; `## 6. Start The Research Agent`; `## 7. Return The Findings`. Each numbered section has GOALS and STEPS.
- Input section lists the labels verbatim: `Caller:` (agents only, first line; absent = human), `Request:` (required), `Context:`, `Outputs:`, `Save:` (default no; default folder `research/`).
- Step 1 stops with a message naming `/cross-teach` when the request asks to be taught; stops when `Request:` is missing.
- Step 2 names the three gates (decision served or none → broad; Output Types confirmed; what the caller already knows) and says a human caller is asked while any gate is open, an agent caller is asked nothing and the assumptions are written down.
- Step 3 defines Research Scope by outcome, lists the 8 Output Types with one-line meanings, requires ≥1 per part, orders broad parts before narrow parts that use them, and says to pick the closest type and state it when none fits.
- Step 4 lists the save folder and reads frontmatter only (`date`, `request`, `output-types`, `scope`, `caller`), then states which file, if any, is the same topic.
- Step 5 lists the five brief items in order, says the brief is passed inline in the spawn prompt, and gives the playbook rule `scope-<scope>.md` + `conjure-<type>.md`, absolute paths only for those.
- Step 6 spawns `cross-research-chef` as a background agent and says the main agent relays its questions and resumes it, as `/cross-execute` does.
- Step 7 pastes the agent's final message unchanged (to chat, or as the skill's return for an agent caller) and, when `Save: yes`, confirms the file path.
- Non-Negotiables section repeats, for the playbooks to obey: pasted context never sent verbatim in a web query; the agent writes no project file except the saved result.
- `wc -l skills/cross-research/SKILL.md` ≤ 200; `grep -c TODO` = 0.
- `git diff --stat -- skills/cross-research/playbooks/` is empty.


## Current Delta
- `skills/cross-research/SKILL.md` today: frontmatter with `#TODO` in the description; sections Goals, Non-Negotiables, Input, Output, "0. Identify The Output Type/s", "1. Chose A Scope Playbook" with 1.1 and 1.2; every body is `... # TODO` plus dictated notes. The notes are already folded into the plan and need not survive.
- The 10 playbook files exist and are empty: `scope-broad.md`, `scope-narrow.md`, `conjure-answer.md`, `conjure-best-practices.md`, `conjure-examples.md`, `conjure-explanation.md`, `conjure-options.md`, `conjure-principles.md`, `conjure-prototypes.md`, `conjure-standards.md`.
- `agents/cross-research-chef/AGENT.md` exists after Task 1.1; the skill starts it by name.


## How
- Shape: like `skills/cross-plan/SKILL.md` (Goal, Non-Negotiables, Input, Output, numbered sections with GOALS and STEPS). Include `cross-execute`'s line that the file's absolute path, and the agent definition path `../../agents/<name>/AGENT.md`, go into every agent prompt.
- Brief inline, five items, Research Request first.
- Only the five input labels above; no others.
- Saved file: `research/<nn>-<slug>.md`, `<nn>` the next free two-digit number, frontmatter fields exactly `date`, `request`, `output-types`, `scope`, `caller`.
- ≤200 lines. Prefer terse steps over notes; the plan and demo specs hold the reasoning.

### How out of scope
- Everything inside a playbook: sources, sub-agents, jury, result format.


## Other Specs
- Uses the glossary names Research Request, Research Agent, Output Type, Research Scope, and never their `_Avoid_` words.
