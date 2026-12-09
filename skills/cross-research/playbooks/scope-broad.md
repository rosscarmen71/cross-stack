# Research Scope

## When To Use

The Research Agent (`cross-research-chef`) runs this playbook once for every part of the brief whose Research Scope is this file's scope: `scope-narrow.md` for a `narrow` part, `scope-broad.md` for a `broad` part. The brief lists exactly one scope playbook per part. Every rule that all research reports share is written once, in `source-rules.md` at the root of this skill (ADR 0009), and this file holds only what differs by scope. The `conjure-<type>.md` playbooks hold only each Output Type's search method, and `templates/<type>.md` its section shape.

Run the parts in the order of the brief. A broad part runs before the narrow parts that use its findings.

## Steps

Follow every step and check of `source-rules.md`. This file gives only the two values steps 13 and 15 of `source-rules.md` take for a broad part.

13. **Write the part ending.** End the part with `**Map of the field**`, in three lines: `Camps:` the schools of thought or practice, and who is in each. `Key sources:` the sources to read first, by name or Finding id. `Open debates:` the questions the sources still disagree on.

15. **Check the distinct sources.** A broad part cites 8–15 distinct sources.

## Output Shape

* **The part ending:**

  ```md
  **Map of the field**
  - Camps: <camp> · <camp> · …
  - Key sources: <sources or Finding ids>
  - Open debates: <debate> · <debate> · …
  ```

## Checks

Before returning the part, check every line below as well as the checks of `source-rules.md`. Fix the part until each holds.

- [ ] The part ends with `**Map of the field**`: camps, key sources and open debates.
- [ ] The part cites 8–15 distinct sources, or fewer only alongside `No reliable source found`.
