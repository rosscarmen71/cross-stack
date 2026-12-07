# Sub-plan: Best-practices rewrite

**plan-id:** 18  ·  **task-id:** 18.3  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 18.1

## Goal
Rewrite the best-practices playbook and give it a template, so that its reports show camps for situations S1–S5.

## Why
- **Why the user wants this:** The user often decides what to build and wants to compare it with what is normal. Many topics have a few common approaches rather than one best practice.
- **Why this result:** The result can be understood at a glance, and the text explains why each camp thinks what it does.
- **Why this approach:** One researcher per camp lets each camp be argued from its own best sources. Keeping the plan away from researchers stops them from simply agreeing with it.

## Out of scope
- Recognising the situations in a request (18.4).
- The other Output Types.
- A `research-best-practices` skill.

## Permissions
- Never run `/cross-research` or start `cross-research-chef`, in a Check, a demo or an Evidence run, until the user says it is ready.
- Never create, change or delete `skills/cross-research/playbooks/conjure-prototypes.md`.

## Final State
`conjure-best-practices.md` tells the Research Agent how to find and argue the camps, and `templates/best-practices.md` lays out the report for every situation and edge case.

### Final Verification
- `plan/plan-18/task-3-demos/01-sample-reports.html` (+ `01-sample-reports.spec.md`). S1, S2, S4 and thin evidence as plain Markdown. Made with the `interactive-prototype` playbook.
- `plan/plan-18/demos/01-results-gallery.html` (+ `01-results-gallery.spec.md`). All five situations and the edge cases. Where its layout and a sample differ, the sample wins.
- `skills/cross-research/playbooks/templates/best-practices.md` exists, uses the exact strings of final verification item 22 of the plan, and covers S1–S5, CONSENSUS, EMERGING and THIN EVIDENCE.
- `conjure-best-practices.md` has a `## Researchers` section: one mapping researcher, then one per camp, for 2–5 camps, with no debate.
- That section states the limit: at most 8 agents in a part, or 10 when the existing top-up for too few sources runs.
- No researcher prompt has a place for the user's plan or `Context:`, and the gap table is built after the Link Checker.
- The mapping researcher stops when one more round of searches finds no new camp, after at least 2 rounds.
- The Steps rank sources as primary, then practitioner, then forum. Listicles, SEO pages and vendor marketing count as forum level, and are never a practice's only support.
- The report checker passes every sample and fails each broken copy listed in the spec.

## Current Delta
- `conjure-best-practices.md` returns a flat list of 3–7 practices with Who, Why and Trade-off, ending with "Common vs. contested".
- It is written for a single researcher, with no mapping, no camps and no stopping rule.
- It has no template.

## How
- Rewrite `## Steps`, `## Output Shape` and `## Checks`. In `## When To Use`, change only what the five situations need.
- `## Output Shape` becomes one line that points to the template.
- For S1, the part's question describes the topic only and leaves the user's plan out. The Research Agent alone compares the plan, from its brief.
- Beyond 5 camps, the smallest merge into a final `Other approaches` camp, with a one-line note each.

### How out of scope
- The Camp Challenger and the Link Checker, which come from the scope playbooks (18.1).

## Context
- [triggers] The user compares plans with best practice while deciding what to build, and asks for common approaches while brainstorming.

## Other Specs
- The files in `task-3-demos/samples/` are fixed good samples for the report checker.
