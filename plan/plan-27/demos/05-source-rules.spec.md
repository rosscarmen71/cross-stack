# Spec: The rules for trusting sources

These are the rules that `/cross-research`, `find-best-practice` and `research-options` all follow, written once.

## Behaviors
- **Given** any finding in any research report, **when** the report is returned, **then** it has at least one source, or a `from brief` citation quoting the pasted fact it rests on.
- **Given** a researcher wrote a finding, **when** the part is finished, **then** a fresh agent that did not write it opens every link, and keeps, downgrades or drops the finding by whether the page says what the finding claims.
- **Given** a link is dead or doesn't say what the claim says, **then** that source is removed, and a finding with no source left is dropped.
- **Given** people could disagree about a part's topic, or the Research Agent is unsure, **then** one extra agent on a different model looks for camps the researchers missed and for evidence against their claims, seeing only their claims and never the brief.
- **Given** a plain fact that people could not disagree about, **then** no camp-hunting agent runs.
- **Given** sources disagree on a fact and one side must be wrong, **then** both sides are shown with their sources, and the stronger one is named with a reason.
- **Given** sources disagree on an approach and each side wins in different cases, **then** they are shown as camps, not as a conflict.
- **Given** nothing reliable was found, **then** the point says "No reliable source found", after at least 3 differently worded searches and 1 thorough search, and any reasoning beside it is labelled as unsourced with low confidence.
- **Given** a point about the user's own project with no facts pasted in, **then** the report says exactly which facts were missing, and never opens project files to find them.

## Rules
- Every source shows its kind (`primary`, `practitioner` or `forum`) and its date, as `YYYY-MM` or `YYYY`.
- A source more than 36 months older than the run is marked as old. On a fast-moving topic, such as software, AI, the web or security, it lowers the finding's confidence one step.
- Every finding has a confidence label (`high`, `medium` or `low`) and a one-line reason.
- A recommendation, a pick or "what it would follow" rests only on findings with at least 2 independent sources. Two pages from the same author, organisation or docs site count as one.
- No report relies only on a company selling the thing it recommends. A maker's guide to using its own tool still counts.
- Names and links are never left out.
- A guess never looks like a fact.
- Text pasted in as context is never sent word for word in a web search.
- No word limits.
- The rules live in one file. Each research skill, playbook and agent that needs them points to that file, and none copies them.

## Examples
| Input | Expected output |
|-------|-----------------|
| A finding whose only link returns "page not found" | The finding is dropped, and the part's last line says so |
| A 2021 blog post about a web framework, in a 2026 run | Marked as old, and the finding's confidence drops one step |
| "How many agents can Claude Code run at once?" | No camp-hunting agent |
| "Should several agents write code at once?" | One camp-hunting agent, on a different model |
| A pick resting on one vendor's blog alone | Not allowed: the blog stays as context only |

## Not shown in the demo
n/a
