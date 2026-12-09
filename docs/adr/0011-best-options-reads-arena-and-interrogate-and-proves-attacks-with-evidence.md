---
status: deprecated
---

# /best-options reads /arena and /interrogate, and proves attacks with evidence

The `Best-Option Filter` is one skill, `/best-options`, called with one line at each place a cross skill offers options: the demo menu, new demo ideas, grill questions with 3 or more options, prototype approaches and the Task breakdown. It follows `/arena`'s Phases A–B (frame a rubric, fan out drafters), then attacks the drafts as `/interrogate` does, then follows `/arena`'s Phases D–E (pick a base, graft). It runs once per grill round rather than once per question, and its models come from the `arena runners` and `interrogate reviewers` lines of the pstack models rule. We chose this because neither skill fits on its own. An agent cannot call `/arena` (`disable-model-invocation: true`). `/interrogate` keeps only findings proven by a run, but a question's options have nothing to run. So an attack on an option survives only when evidence backs it: a quote from the plan or the user's answers, a fact from the codebase, or a probe. `/arena` and `/interrogate` stay unchanged and are read, the way principles are.

## Considered Options

- **A principle read at each moment.** Every caller would repeat the drafting and attacking steps, so the filter would be shallow and drift between callers.
- **Edit `/arena` and `/interrogate` to add an "options mode".** It would change two adapted pstack skills for one caller, against editing existing skill text minimally.
- **Filter each question separately.** About 6 agents per question, roughly 8 times the cost of one pass per round, for the same quality per question.

## Consequences

- The filter also runs when a grill skill is used outside `/cross-plan`.
- When every runner is a Claude model, `/arena`'s cross-family judge has no eligible model, so Phase C is skipped and the report says so.
