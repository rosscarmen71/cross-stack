# Spec: Best-practices results gallery

## Behaviors
- **Given** a best-practices request where named practitioners disagree, **when** `/cross-research` returns, **then** the section starts with the Kind label `SCHOOLS OF THOUGHT`, the level and the number of camps, and gives one block per camp with: Who, Premise, Wins when, Costs, Observed at, Date, Confidence.
- **Given** a request where named practitioners agree, **when** it returns, **then** the Kind label is `CONSENSUS` and one practice is given, with no camps invented.
- **Given** a request on a topic too new to have settled camps, **when** it returns, **then** the Kind label is `EMERGING` and the confidence is low.
- **Given** a request where only weak sources (forum posts, listicles, SEO pages, vendor posts) were found, **when** it returns, **then** it says plainly that the evidence is thin, and the confidence is low.
- **Given** any camp outside S4, **when** it returns, **then** under its fields it has two parts of 2–4 sentences each: "How it works" (in plain words, with a concrete example) and "The case for it" (the camp's own best argument, steelmanned).
- **Given** a decision rule, consensus, S2 recommendation, S1 gap-table row, S4 area, or a single CONSENSUS/EMERGING/thin-evidence practice, **when** it returns, **then** it carries a text explanation of why (a "Why" line, or a "What to do" column for gap rows).
- **Given** a result with camps, **when** it returns, **then** it ends with "Consensus across camps" (what every camp agrees on) and a "Decision rule" of the form "if <condition> → <camp>".
- **Given** S1 (compare my plan), **when** it returns, **then** the camps output is followed by a "Your plan vs. practice" table with one row per choice in the plan: Your choice, Closest camp, Verdict, Why (sources).
- **Given** S2 (choose between options), **when** it returns, **then** the camps output ends with "Recommendation for your case", naming one option, with its confidence.
- **Given** S4 (field-wide), **when** it returns, **then** the field is split into areas, and each area has its own Kind label (CONSENSUS, SCHOOLS OF THOUGHT or EMERGING), Who, Observed at, Date, Confidence and Why. Each camp in an area is one line, not a full camp block.
- **Given** any result, **when** it returns, **then** every source is listed with its existing kind (primary, practitioner or forum) and a date.

## Rules
- The glanceable fields come first; the explanation text sits right under them and is always shown (nothing is folded in the chat output).
- Each explanation part is 2–4 sentences.
- The Kind line reads `Kind: ` followed by exactly one of: `SCHOOLS OF THOUGHT (<n> camps)`, `CONSENSUS`, `EMERGING`, `THIN EVIDENCE`. In S4 only, it reads `FIELD (<n> areas: <count> <Kind> · …)`, and each area opens with its own Kind.
- Camp headings are `Camp A — <name>`, `Camp B — <name>`, and so on. Fields appear in this order: `Who` · `Premise` · `Wins when` · `Costs` · `Observed at` · `Date` · `Confidence`, then `How it works` · `The case for it`.
- 2–5 camps. Beyond 5, the smallest merge into a final `Other approaches` camp, with a one-line note each.
- A decision rule is written as `if <observable condition> → Camp <X>`, with at least one per camp. Each condition points to exactly one camp, and every condition can be checked in the user's situation (a number, or a fact about the team or app). "If it fits your needs" never counts as a condition.
- S2's `Recommendation for your case` names exactly one option. When the evidence is too thin to choose, it says so and names the one fact that would decide it.
- Every `How it works` contains at least one concrete example: a number, a named tool or a command.
- The output is Markdown that reads correctly in a plain terminal: no HTML, and no colour needed to tell labels apart. The demo's colours are for the demo only.
- Confidence uses the existing /cross-research labels: high, medium, low (with their existing rules in the scope playbooks).
- Gap-table verdicts are exactly one of: aligned, diverges, contested, not covered.
- Every "aligned" verdict cites at least one source.
- "Not covered" is used when no camp speaks to a choice, and is never worded as "wrong".
- A practice is never named the single best practice when named practitioners disagree.
- A forum source, listicle, SEO page or vendor post is never the only support for a practice.
- Every practice or camp has a Date and an "Observed at".

## Examples
| Input | Expected output |
|-------|-----------------|
| S1: "Compare my retry design with best practice. My plan: retry 5× fixed 1 s; idempotency keys; no circuit breaker; retry every error." | SCHOOLS OF THOUGHT, 2 camps (backoff + jitter; retry budgets + breakers), each with How it works + The case for it, consensus with Why, decision rule with Why, gap table with a What to do column: fixed delay ✗ diverges, idempotency ✓ aligned (cited), no breaker ~ contested, retry every error ✗ diverges |
| S2: "Redis or Postgres for a job queue, 1 server, ~1k jobs/day?" | SCHOOLS OF THOUGHT, 2 camps, decision rule, "Recommendation for your case: Postgres queue", confidence medium |
| S3: "How are CLI plugin systems usually structured?" | SCHOOLS OF THOUGHT, 3 camps (in-process, subprocess on PATH, RPC), consensus, decision rule |
| S4: "Best practices in HTTP API design" | `Kind: FIELD (5 areas: 2 CONSENSUS · 2 SCHOOLS OF THOUGHT · 1 EMERGING)`; areas: error format CONSENSUS, pagination CONSENSUS, versioning SCHOOLS OF THOUGHT, style SCHOOLS OF THOUGHT, AI-agent APIs EMERGING |
| S5: "Brainstorming: what do people usually do for onboarding?" | SCHOOLS OF THOUGHT, 3 camps (tour, learn by doing, checklist), consensus, decision rule |
| "Best practice for storing passwords?" | CONSENSUS, one practice (slow salted hash), high |
| "Best practice for evaluating LLM agent tool-use in CI?" | EMERGING, low, vendor post flagged |
| "Naming Terraform modules in a 3-person monorepo?" | Thin evidence stated plainly, low, only weak sources listed |

## Not shown in the demo
- The sample content is illustrative and was not researched; real runs must cite real, opened sources.
- The demo renders as an HTML page. The real output is Markdown in chat (the `### best-practices` section), with the same fields and labels.
- How the research is done (source hierarchy, steelman researcher per camp, blind-first comparison, stopping on saturation) is in `how`, not shown here.
- The output templates for the other 7 Output Types are not shown here.
