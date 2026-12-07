# Spec: Sample standard-practice reports

## Behaviors
- **Given** a field-level request, **when** the report returns, **then** its Level is `field` and it maps 2–5 camps, what they agree on and a decision rule.
- **Given** a request for how a kind of thing is usually structured, **when** the report returns, **then** its Level is `in between` and a `#### Typical parts` table shows how each camp builds each part.
- **Given** a decision where the camps split, **when** the report returns, **then** `**What this means for your decision**` states the condition for each camp, then "For your case: …, because …".
- **Given** a request to compare, with the plan or idea in `Request:` or `Context:`, **when** the report returns, **then** `#### Your plan vs. standard` has one row per aspect, each with exactly one verdict and the reason the standard does it that way.
- **Given** a plan that is aligned on every aspect, **when** the report returns, **then** the comparison table is still shown.
- **Given** a topic where practitioners agree, **when** the report returns, **then** the Kind is `CONSENSUS`, the heading reads `#### Schools of thought: One school, consensus`, and the report lists what was searched for a competing camp.
- **Given** a topic with no established practice, **when** the report returns, **then** the TL;DR says "No established practice", the Kind is `THIN EVIDENCE` or `EMERGING`, the report lists what was searched, and `#### Closest neighbouring practice` labels its entries as neighbours.
- **Given** a request with "compare with standard practice", "compare this with standard practice", "standard practice" or "what's standard for…", **when** Output Types are inferred, **then** `standards` is chosen.

## Rules
- Section order: `Kind: … · Level: …`, Typical parts, Schools of thought, Closest neighbouring practice, Formal standards, Your plan vs. standard, What would change this. Only the Kind line, Schools of thought and What would change this are always present.
- Every table is followed directly by text that explains it in full. With every table deleted, the report still states every fact the tables held.
- Each camp has one paragraph of 3–6 sentences: what it does, why its champions hold it, when it holds, and what the other camps say against it. Its confidence reason and its sources come right after.
- Camp Status is the first of these that fits:
  1. **Dominant:** ≥ 3 independent sources, ≥ 1 of them primary, and more than any other camp. Never when every source is vendor or forum.
  2. **Major school:** ≥ 2 independent sources that are neither vendor nor forum, and a named champion.
  3. **Emerging / hype:** newest source ≤ 24 months old, and either every source is vendor or forum, or no source reports production use.
  4. **Minority:** everything else.
- With 2 or more camps, the report has `Consensus across camps` and a `Decision rule` (`if <observable condition> → Camp <X>`, at least one per camp), each with a `Why:`.
- A verdict is exactly one of `✓ aligned`, `✗ diverges`, `~ contested`, `○ not covered`. Every `aligned` cites a Finding.
- A `diverges` paragraph says what the standard does, why, and what the plan gains and risks. It contains none of "acceptable", "fine", "should change" or "wrong".
- Formal standards keep MUST apart from SHOULD, in the standard's own words, and end with `Covered?`.
- Counts: 2–5 camps (or 1 with `CONSENSUS`, or none when nothing is established), 3–8 typical parts, 1–8 aspect rows, ≥ 1 bullet in What would change this.
- The TL;DR, confidence labels, source tags, stale mark, word caps, part endings and Camp Challenger line follow the shared rules in the scope playbooks (plan 18).

## Examples
| Input | Expected output |
|-------|-----------------|
| "What's standard practice in AI agent evaluation?" | `SCHOOLS OF THOUGHT (3 camps)`, Level field, statuses Dominant, Major school and Minority |
| "What's standard for structuring a research-agent skill?" | `SCHOOLS OF THOUGHT (2 camps)`, Level in between, 4 typical parts. Both camps are Major school, because they tie on sources |
| "Compare this with standard practice: debate or majority vote …? My plan: 3 debaters, 2 rounds, all on the same model, replies in JSON." | `SCHOOLS OF THOUGHT (2 camps)`, Level decision. Method contested, agents and rounds aligned, models diverges, reply format not covered |
| "What's standard for serving a web app: HTTPS or plain HTTP?" | `CONSENSUS`, Level decision, RFC 9325 with MUST and SHOULD apart, `Covered? partly` |
| "What's standard practice for versioning Claude Code skill playbooks?" | `THIN EVIDENCE`, "No established practice", two neighbours |

## Not shown in the demo
- The samples are illustrative. Links to `example.com` are placeholders, and the samples cite fewer sources than the shared source counts ask for, so those counts are not checked on them.
- How the search is done, and that researchers never see the user's plan.
- A plan that is aligned on every aspect, and a report with Kind `EMERGING`.
