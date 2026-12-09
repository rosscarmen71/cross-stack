---
status: accepted
---

# Shared research rules live in the scope playbooks, and a fresh Link Checker verifies every citation

Changed on 2026-12-08: the rules for trusting and checking sources are written once, not in both scope playbooks, because `find-best-practice` and `research-options` follow them too. The plan that builds those skills decides where. The word caps go, as [ADR 0017](0017-a-school-of-thought-is-not-a-conflict.md) says. The Link Checker stays.

Changed on 2026-12-09: the shared rules now live once in `skills/cross-research/source-rules.md`, and each scope playbook keeps only its part ending and its distinct-source count.

The rules every research report must follow (the source bar, source kinds and dates, confidence labels, the no-source, conflict and missing-facts notices, the TL;DR, the part ending and the word caps) are written once in each of the two scope playbooks, `scope-narrow.md` and `scope-broad.md`. The eight `conjure-<type>.md` playbooks hold only their type's search method and section shape. We chose this because the brief of ADR 0008 always lists exactly one scope playbook per part, so the rules reach every run without a file the brief does not name, and a later edit touches two adjacent files rather than seven. Every cited link is then opened by a fresh Link Checker, a sub-agent that did not write the claims, which keeps, downgrades or drops each Finding. We chose this because a researcher checking its own citations is the most likely way a made-up or misread source reaches the user.

## Considered Options

- **One shared rules file that every conjure playbook points to.** One copy of the rules, but a tenth file outside the brief that every playbook must remember to load.
- **The rules copied into each conjure playbook.** Each file reads on its own, but seven copies drift.
- **Researchers check their own links.** Cheaper, but the same agent marks its own work, which ADR 0003 rejects for verification.

## Consequences

- A change to a shared rule is made in both scope playbooks, and the two must stay the same wherever they share a rule.
- Every run costs one more sub-agent (the Link Checker), which sees only the claims and their links, never the brief's pasted context.
- `skills/cross-research/SKILL.md` and the Research Agent's definition keep describing the report in general terms; the playbooks carry the detail.
