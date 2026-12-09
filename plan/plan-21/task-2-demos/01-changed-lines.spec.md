# Spec: Every line that changes

## Behaviors
- **Given** any door below, **when** Claude tries to start it with the Skill tool by itself, **then** Claude Code refuses.
- **Given** an open `/cross-map`, `/cross-plan` or interview wrapper, **when** a step names another door, **then** that door opens with no question, by reading its `SKILL.md`.
- **Given** `/cross-execute` builds a plan, **when** it starts `cross-verification-chef`, **then** that agent runs `/cross-verification` by reading its `SKILL.md`.

## Rules
**1. The lock: one line added to the header of each door.**

| File | Added |
|---|---|
| `skills/cross-execute/SKILL.md`, `skills/cross-verification/SKILL.md`, `skills/cross-prototype/SKILL.md`, `skills/grill-what/SKILL.md`, `skills/grill-how/SKILL.md`, `skills/grill-non-negotiables/SKILL.md`, `skills/grill-what-with-docs/SKILL.md`, `skills/grill-how-with-docs/SKILL.md`, `skills/third-party/matt_pocock/grilling/SKILL.md` | `disable-model-invocation: true` |
| `skills/cross-research/SKILL.md` | `disable-model-invocation: false` → `true` |
| `skills/cross-mode/SKILL.md` (empty) | a header only: `name: cross-mode`, a one-line description, `disable-model-invocation: true` |

**2. Descriptions: the "start me" lines go.**

| File | Before | After |
|---|---|---|
| `cross-research` | …Use when someone says "I don't know what to do", "not sure", … or "what does this mean". Not for "teach me"… | the same, without the "Use when someone says …" sentence |
| `cross-prototype` | …Use for "prototype this", "try it", … and when the user asks to see a saved prototype again. Not for building the real thing. | the same, without the "Use for …" sentence |
| `grilling` | …Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases. | …Grill the user relentlessly about a plan, decision, or idea. |

**3. Steps: "call the Skill tool" becomes "open its SKILL.md".** Only the words about how the door is started change. `domain-modeling` is a part and keeps the Skill tool.

| File | Before | After |
|---|---|---|
| `cross-map/SKILL.md` Ticket Types, Grill | Always call the Skill tool for the interview and for "domain-modeling". | Always open the interview's `SKILL.md` and follow it, and call the Skill tool for "domain-modeling". |
| `cross-map/SKILL.md` Ticket Types, Prototype | …by calling the Skill tool with "cross-prototype". | …by opening `cross-prototype`'s `SKILL.md` and following it. |
| `cross-map/SKILL.md` Ticket Types, Research | …by calling the Skill tool with "cross-research". | …by opening `cross-research`'s `SKILL.md` and following it. |
| `cross-map/SKILL.md` step 2.1 | Call the Skill tool for `grilling` and `domain-modeling`… | Open `grilling`'s `SKILL.md` and follow it, and call the Skill tool for `domain-modeling`… |
| `cross-map/playbooks/grill.md` step 1 | Call the Skill tool for the interview and for `domain-modeling`. | Open the interview's `SKILL.md` and follow it, and call the Skill tool for `domain-modeling`. |
| `cross-map/playbooks/prototype.md` step 2 | Call the Skill tool for `cross-prototype`: | Open `../../cross-prototype/SKILL.md` and follow it: |
| `cross-map/playbooks/research.md` step 3 | Call the Skill tool for `cross-research`. It runs in the background… | Open `../../cross-research/SKILL.md` and follow it. It runs in the background… |
| `grill-what-with-docs/SKILL.md` | Call the Skill tool twice, for "grill-what" and "domain-modeling". | Open `../grill-what/SKILL.md` and follow it, and call the Skill tool for "domain-modeling". |
| `grill-how-with-docs/SKILL.md` | the same, for "grill-how" | the same, for `grill-how` |
| `cross-plan/SKILL.md` Non-Negotiables | (none) | one new line: **Running a skill.** "Run the `/<skill>` skill" means open its `SKILL.md` and follow it. The Skill tool cannot start it. |

**4. Helper agents: one line each** in `agents/cross-execute-chef`, `cross-execute-sub-chef`, `cross-runner-chef`, `cross-judge-chef`, `cross-verification-chef` and `cross-research-chef` `AGENT.md`: "Open only the doors your brief or your steps name, by reading their `SKILL.md`, and never offer one." `cross-verification-chef` also says "running `/cross-verification`" means reading its `SKILL.md`.

## Examples
| Input | Expected output |
|-------|-----------------|
| A `/cross-map` grill ticket | `grill-what` opens with no question |
| `/cross-plan` step 1.1 | `grill-what` opens with no question |
| A fresh chat: "I don't know what to do about login" | No door starts |

## Not shown in the demo
- Where a door the build is not changing names another door in plain words, such as `/cross-research` naming `/cross-prototype`: those are offers and need no change.
