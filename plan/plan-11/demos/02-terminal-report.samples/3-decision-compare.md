## Part 1 (narrow): Debate or majority vote for checking research
**TL;DR** Practitioners split: majority vote is the dominant practice, and multi-agent debate is a major second school that pays off mainly when the debaters run on different models. Your plan is aligned on agents and rounds, diverges on models, and is contested on using debate at all. No camp covers its reply format.

### standards
Kind: SCHOOLS OF THOUGHT (2 camps) · Level: decision

#### Schools of thought
| Camp | Who | Holds when | Status | Confidence | Sources · newest |
|---|---|---|---|---|---|
| A — Majority vote (F1) | Smit et al., OpenAI | answers can be counted | Dominant | high | 3 · 2025-02 |
| B — Multi-agent debate (F2) | Liang et al. | debaters run on different models | Major school | medium | 2 · 2025-02 |

**Camp A — Majority vote** · F1 · Dominant · high
This camp asks the same question several times and keeps the answer most runs agree on. Smit et al. and OpenAI support it: two studies found that debate often fails to beat it, and OpenAI's deep research scored higher when it took the consensus of 64 samples. It holds when answers can be counted, such as yes/no or a number. Camp B objects that a vote can't fix a mistake every sample shares.
_Why high: three independent sources agree, all primary, none stale._
- [Zhang et al.](https://arxiv.org/html/2502.08788v3) · primary (paper) · 2025-02
- [Introducing deep research](https://openai.com/index/introducing-deep-research/) · primary (maker's post) · vendor · 2025-02
- [Smit et al.](https://proceedings.mlr.press/v235/smit24a.html) · primary (paper) · 2024

**Camp B — Multi-agent debate** · F2 · Major school · medium
This camp has agents argue over each other's answers. Liang et al. champion it because an agent that is sure of its answer stops finding new ideas on its own, and an opponent forces it to look again. It holds when debaters run on different models, which Zhang et al. call the most reliable fix. Camp A objects that debate costs more and often gains nothing.
_Why medium: two papers support debate, but only one tests different models._
- [Zhang et al.](https://arxiv.org/html/2502.08788v3) · primary (paper) · 2025-02
- [Liang et al.](https://aclanthology.org/2024.emnlp-main.992) · primary (paper) · 2024-11

**Consensus across camps:** One answer from one run is not enough to trust (F1, F2).
Why: both methods exist because a single run can be confidently mistaken.

**Decision rule**
- if every agent must run on the same model → Camp A
- if the agents can run on at least 2 different models → Camp B

Why: mixing models is what makes debate worth its extra cost.

#### Your plan vs. standard
| Aspect | Standard | Yours | Verdict | Why the standard does it |
|---|---|---|---|---|
| Method | Camp A votes, Camp B debates (F1, F2) | debate | ~ contested | voting is cheaper; debate can correct a shared mistake |
| Agents | 3 (F3) | 3 | ✓ aligned | each extra agent adds cost |
| Rounds | 2 (F3) | 2 | ✓ aligned | long debates cost more and get harder to follow |
| Models | different models (F2) | same model | ✗ diverges | debaters on one model tend to agree too early |
| Reply format | none found | JSON | ○ not covered | none found |

**Agents and Rounds: ✓ aligned.** Your 3 agents and 2 rounds are the setup in the best-known debate study (F3). It stays small because each extra agent adds cost, and long debates cost more and get harder to follow.

**Method: ~ contested.** You chose debate. Camp A votes because voting is cheaper, and Camp B debates because debate can correct a shared mistake (F1, F2).

**Models: ✗ diverges.** The standard for debate is different models; yours all run on the same model. The standard does this because debaters on one model tend to agree too early (F2). Keeping one model gains you a simpler setup, and risks a debate that settles on a shared mistake.

**Reply format: ○ not covered.** Your debaters reply in JSON. No standard was found for this, so there is nothing to compare it with.

**F3** · low: The best-known debate study uses 3 agents and 2 rounds.
_Why low: one primary source, and it is stale._
- [Du et al.](https://arxiv.org/abs/2305.14325) · primary (paper) · 2023-05 ⚠ stale

#### What would change this
- If your answers are free text that can't be counted, majority vote doesn't apply.

**What this means for your decision**: Camp A if you stay on one model, Camp B if you can mix models. For your case: Camp A, because your plan runs every debater on the same model. It rests on F1; F2 and F3 are context.

_Camp Challenger found no missed camp_
