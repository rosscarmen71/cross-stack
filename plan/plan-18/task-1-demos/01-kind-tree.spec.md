# Spec: Which Kind does a section get?

## Behaviors
- **Given** a best-practices part, **when** its situation is S4 (field-wide), **then** the Kind line is FIELD with a count of its areas by Kind, and each area gets its own Kind from the rest of this tree.
- **Given** any other section, **when** only forum-level sources were found (forum posts, listicles, SEO pages, vendor marketing), **then** the Kind is THIN EVIDENCE, with confidence low.
- **Given** reliable sources that disagree, **when** both sides could be right under different conditions, **then** the Kind is SCHOOLS OF THOUGHT with the number of camps, and no winner is named.
- **Given** reliable sources that disagree, **when** they disagree on a fact, so one of them is wrong, **then** the Kind is CONSENSUS, and the ⚖ Sources disagree block shows both sides and names the stronger one.
- **Given** reliable sources that do not disagree, **when** the topic is an approach, every reliable source is 24 months old or newer, and fewer than 2 independent sources report real use, **then** the Kind is EMERGING, with confidence low.
- **Given** reliable sources that do not disagree, **when** the topic is a fact, or an approach with older sources or at least 2 independent reports of real use, **then** the Kind is CONSENSUS, with no camps.

## Rules
- Both scope playbooks state this logic, worded the same in each.
- The Research Agent sets the Kind after the Link Checker's verdicts are applied, so a dropped source can change it.
- Every Output Type section has the `Kind:` line as the first line under its `### <type>` heading.
- "Real use" means a source that says who uses the approach in their own work.
- Order of agents in a part: researchers, then one Camp Challenger, then one Link Checker.
- The Camp Challenger gets only the claims and their sources. It never gets the question, the brief or `Context:`. It runs on Sonnet when the Research Agent runs on Opus, and on Opus otherwise.
- Every part has one Camp Challenger line, before the Link Checker line: `_Camp Challenger added <n> camp(s) (<ids>) · found <n> counter-claim(s)_` or `_Camp Challenger found no missed camp_`.
- Each section is ≤ 700 words in a narrow part and ≤ 1,200 in a broad part, tables left out.
- A narrow part with camps cites ≥ 2 independent sources per camp and ≤ 10 in total. Any other narrow part cites 3–6, and a broad part 8–15.

## Examples
| Input | Expected output |
|-------|-----------------|
| Squash or merge commits: each side has reliable sources and fits different teams | `Kind: SCHOOLS OF THOUGHT (2 camps)`, no winner named |
| Two docs pages give different default timeouts for the same version | `Kind: CONSENSUS`, plus `⚖ Sources disagree` naming the stronger side |
| Storing passwords: OWASP and NIST agree | `Kind: CONSENSUS` |
| Only a forum thread and a listicle were found | `Kind: THIN EVIDENCE`, confidence low |
| One 2026 engineering blog describes a new way to test agents, and nobody else reports using it | `Kind: EMERGING`, confidence low |

## Not shown in the demo
- How the Camp Challenger searches, and the wording of its prompt.
- A section can hold both camps and a factual conflict. The Kind is then SCHOOLS OF THOUGHT, and the ⚖ block is still shown.
