## Part 1 (broad): How a research-agent skill is usually structured
**TL;DR** Research-agent skills share four steps: plan, search, synthesize, then check the citations. They split on the search step: one camp fans it out to parallel workers, and the other keeps a single agent with the whole context.

### standards
Kind: SCHOOLS OF THOUGHT (2 camps) · Level: in between

#### Typical parts
| Part | Camp A — Lead + workers | Camp B — Single agent |
|---|---|---|
| Plan | a lead splits the question into sub-questions | the same agent writes a plan |
| Search | 3–5 workers in parallel | one loop, with its history compressed |
| Synthesize | the lead merges what the workers return | the agent writes as it goes |
| Check citations | a separate final pass | a separate final pass |

Both camps start with a plan. In Camp A, a lead splits the question into sub-questions; in Camp B, the same agent writes a plan and follows it. Search is the real split: Camp A runs 3–5 workers in parallel, while Camp B runs one loop, with its history compressed as it grows. To synthesize, Camp A's lead merges what the workers return, and Camp B's agent writes as it goes. Both check citations in a separate final pass.

#### Schools of thought
| Camp | Who | Holds when | Status | Confidence | Sources · newest |
|---|---|---|---|---|---|
| A — Lead + workers (F1) | Anthropic, Stanford STORM | the sub-questions are independent | Major school | medium | 3 · 2025-09 |
| B — Single agent (F2) | Cognition | each step depends on the one before | Major school | medium | 3 · 2025-10 |

**Camp A — Lead + workers** · F1 · Major school · medium
This camp splits the question and searches the pieces in parallel. Anthropic and Stanford STORM use it because each worker gets its own context and can go deep without crowding the others. It holds when the sub-questions are independent, such as "compare five vendors". Camp B objects that workers make conflicting assumptions and never tell each other.
_Why medium: no source tests the two shapes head to head, so the link to quality is an inference._
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) · practitioner (eng blog) · vendor · 2025-06
- [STORM](https://arxiv.org/abs/2402.14207) · primary (paper) · 2024-02
- [Fan-out research in production](https://example.com/fanout-talk) · practitioner (talk) · 2025-09

**Camp B — Single agent** · F2 · Major school · medium
This camp keeps one agent that sees everything. Cognition argues for it because every decision is then made with the full context, so the pieces fit together. It holds when each step depends on the one before, such as tracing one claim back through several papers. Camp A answers that one context window can't hold a broad search.
_Why medium: no source tests the two shapes head to head, so the link to quality is an inference._
- [Don't build multi-agents](https://cognition.com/blog/dont-build-multi-agents) · practitioner (eng blog) · vendor · 2025-06
- [Why do multi-agent LLM systems fail?](https://arxiv.org/abs/2503.13657) · primary (paper) · 2025-03
- [Back to one agent](https://example.com/one-agent-blog) · practitioner (blog) · 2025-10

**Consensus across camps:** Both plan before searching and check citations in a separate pass (F1, F2).
Why: the agent that wrote a claim is the least likely to notice that its source doesn't support it.

**Decision rule**
- if the question splits into parts that can be answered separately → Camp A
- if each step needs the result of the one before → Camp B

Why: workers save time only when they don't have to wait for, or agree with, each other.

#### What would change this
- An independent head-to-head test of the two shapes. None was found.

**Map of the field**
- Camps: A and B, as in Schools of thought above.
- Key sources: F1, F2
- Open debates: whether workers can share enough context to avoid conflicting assumptions.

_Camp Challenger found no missed camp_
