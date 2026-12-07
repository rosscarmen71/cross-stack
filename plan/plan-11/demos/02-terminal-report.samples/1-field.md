## Part 1 (broad): Standard practice in AI agent evaluation
**TL;DR** There is no single standard: practitioners fall into three camps. Scoring outputs against a written rubric with an LLM judge is the dominant practice, and starting from traces of the live product is a major second school. Static benchmarks are a minority view for product teams.

### standards
Kind: SCHOOLS OF THOUGHT (3 camps) · Level: field

#### Schools of thought
| Camp | Who | Holds when | Status | Confidence | Sources · newest |
|---|---|---|---|---|---|
| A — Rubric + LLM judge (F1) | Anthropic, model-eval researchers | you can write down what "good" means | Dominant | high | 3 · 2026-02 |
| B — Production traces (F2) | eval consultants, product teams | the product has real traffic | Major school | medium | 2 · 2025-09 |
| C — Static benchmarks (F3) | academic labs | you compare models, not products | Minority | medium | 1 · 2024-10 |

**Camp A — Rubric + LLM judge** · F1 · Dominant · high
This camp writes down what a good output looks like and has a strong model score each output against it. Anthropic and model-eval researchers use it because it works on open-ended outputs that no exact-match test can check. It holds when you can write down what "good" means, for example "every claim has a source". Camp B objects that a rubric only catches the failures you thought of in advance.
_Why high: three independent sources agree, two of them primary, none stale._
- [Judging LLM outputs with LLMs](https://example.com/judge-paper) · primary (paper) · 2024-06
- [Eval guide](https://example.com/eval-docs) · primary (official docs) · 2026-02
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) · practitioner (eng blog) · 2025-06

**Camp B — Production traces** · F2 · Major school · medium
This camp reads real traces from the live product first, groups the failures it sees, and only then writes checks for them. Eval consultants and product teams hold it because real users hit failures nobody predicted. It holds when the product has real traffic, so it can't help before launch. Camp A answers that you can't wait for production before you evaluate.
_Why medium: two independent sources, both practitioner accounts._
- [Look at your data first](https://example.com/traces-blog) · practitioner (blog) · 2025-03
- [Error analysis in practice](https://example.com/traces-talk) · practitioner (talk) · 2025-09

**Camp C — Static benchmarks** · F3 · Minority · medium
This camp runs agents on a fixed public task set and compares the scores. Academic labs use it because everyone gets the same test, so results can be compared across papers. It holds when you compare models, not products. Camps A and B object that a high public score says little about whether your own product works.
_Why medium: one primary source._
- [A benchmark for tool-using agents](https://example.com/bench-paper) · primary (paper) · 2024-10

**Consensus across camps:** Every camp tests on a fixed set of cases and re-runs it after each change (F1, F2, F3).
Why: without the same cases each time, nobody can tell an improvement from luck.

**Decision rule**
- if the product has not launched yet → Camp A
- if the product is live and you can read its traces → Camp B
- if you are choosing between models, not testing a product → Camp C

Why: each camp needs something the others don't: a rubric, real traffic, or a shared public test.

#### What would change this
- "Standard practice" is taken to mean product teams. For model labs, Camp C would rank higher.
- A widely adopted formal evaluation standard would add a Formal standards section.

**Map of the field**
- Camps: A, B and C, as in Schools of thought above.
- Key sources: F1, F2
- Open debates: whether a rubric should be written before or after reading real traces.

_Camp Challenger added 1 camp(s) (F3) · found 2 counter-claim(s)_
