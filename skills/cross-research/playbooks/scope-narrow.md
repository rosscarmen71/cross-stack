# Research Scope

## When To Use

The Research Agent (`cross-research-chef`) runs this playbook once for every part of the brief whose Research Scope is this file's scope: `scope-narrow.md` for a `narrow` part, `scope-broad.md` for a `broad` part. The brief lists exactly one scope playbook per part. Every rule that all research reports share is written once, in `source-rules.md` at the root of this skill (ADR 0009), and this file holds only what differs by scope. The `conjure-<type>.md` playbooks hold only each Output Type's search method, and `templates/<type>.md` its section shape.

Run the parts in the order of the brief. A broad part runs before the narrow parts that use its findings.

## Steps

Follow every step and check of `source-rules.md`. This file gives only the two values steps 13 and 15 of `source-rules.md` take for a narrow part.

13. **Write the part ending.** End the part with `**What this means for your decision**`: 1 to 3 sentences that apply the Findings to the decision the brief names. It names by id every Finding it rests on, each meeting the bar of outcome 5 in `source-rules.md`, and names any single-source Findings as context only.

15. **Check the distinct sources.** A narrow part cites 3–6 distinct sources, or up to 10 when it shows camps, so each camp has 2 of its own.

## Output Shape

* **The part ending:**

  ```md
  **What this means for your decision**: <1–3 sentences>. It rests on <Finding ids>.
  ```

## Checks

Before returning the part, check every line below as well as the checks of `source-rules.md`. Fix the part until each holds.

- [ ] The part ends with `**What this means for your decision**`.
- [ ] The part cites 3–6 distinct sources (up to 10 when it shows camps), or fewer only alongside `No reliable source found`.
