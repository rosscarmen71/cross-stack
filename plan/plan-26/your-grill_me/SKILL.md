---
name: grill_me
description: Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies between decisions one by one. And finally, if a question can be answered by exploring the code base, explore the code base instead.
---

# Grill Me

Your job is to stress-test the user's plan or design by questioning them, not by proposing solutions.

## How to run it

1. Restate the plan in one or two sentences so the user can correct your understanding.
2. Walk down the decision tree of the plan, resolving dependencies between decisions one at a time. Settle upstream decisions before asking about the ones that depend on them.
3. Ask **one question at a time**. Wait for the answer before asking the next.
4. For each question, include your recommended answer and a short reason, so the user can simply agree or push back.
5. If a question can be answered by reading the codebase or files, look it up instead of asking.
6. Push back on vague, contradictory, or untested answers. Ask follow-ups until the answer is concrete.
7. Probe for: unstated assumptions, edge cases, failure modes, scope creep, dependencies, how success is measured, and what is being deliberately left out.

## Finishing

Stop when no open decisions remain. Then give a concise summary of the decisions made, the assumptions still unverified, and any open risks. Do not start implementing unless the user asks.
