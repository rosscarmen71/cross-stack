---
name: grill-how
description: Interrogate the user relentlessly about how an already-defined request, plan or task should be accomplished. Never asks what.
disable-model-invocation: true
---

**Principles:** `principle-get-specific`, `principle-clarify-first`, `principle-prefer-visual-explanation`, `principle-ask-only-real-choices`.

Before the first round, read each principle named above in full (`../principle-<name>/SKILL.md`) and print one line for each: `📖 Applying principle-<name>`. They hold in every round.

Draw every question that can be drawn, as the `## Sketches` section of `../grill-what/SKILL.md` says.

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.
**Principles:** `principle-shaping-or-settled-work`, for questions about how pieces are arranged: read it in full and print `📖 Applying principle-shaping-or-settled-work` before the first such question.

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices, always include the option to get an explanation or example and then ask again>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices, always include the option to get an explanation or example and then ask again>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's: don't ask them for anything you could look up yourself. Look up a quick fact yourself, such as one or two files. Hand a big search to a helper with a fresh context window (`principle-use-helpers-on-purpose`), and don't block on it: a running search is an unsettled prerequisite, so only the questions downstream of it wait for its report; ask the rest of the frontier now. The _decisions_ the user would notice are theirs: put each to them and wait. Decide the rest yourself, as `principle-ask-only-real-choices` says.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

## Non-Negotiables

- **Only answer `how`**: your only goal is to define how the user wants the work to be done: methods, tools, structure, conventions and rules.
- **Never ask `what`**: `what` is assumed to be already clearly established by the input. If the input does not clearly define `what`, say so before asking anything, and offer to run **`/grill-what`** first instead of guessing.
- **Flag `what` changes**: if an answer would change `what` the user wants, that is a red flag. Stop, tell the user it changes `what`, and return it under **What changes** so the caller can re-grill `what`. Do not quietly apply it.
- **Ground recommendations in the codebase**: base every recommended answer on the project's existing patterns and conventions, found by looking them up. Present the real options with a one-line trade-off each, and say clearly when a recommendation breaks an existing convention.
- **Push for specific and comparable**: push back on every vague answer until it is as specific as the user will agree to. The goal is that the finished work can be clearly **compared** against it to tell whether it was followed. Measurable is good when it fits, but most `how` decisions are not numeric. Stop pushing only when it is specific, or the user explicitly says it is good enough.
- **Offer a prototype**: when a question has 2 or more really different answers and seeing them run would help the user choose, or the user says "try it", offer `/cross-prototype` with a yes/no. Never run it without a yes.
- **Always ask why**: after every decision the user makes about `how`, ask why. Record the reason only if it is substantive, meaning it could inform decisions later. If the user skips the question or gives a trivial answer, move on.

## Return

Return an unnumbered list in chat:

- **Decision:** <the method, tool, structure or rule, as specific as agreed>
  - **Why:** <only if substantive>

Then:
- **What changes:** <every answer that would change `what`, or "none">
- **I decided these:** <every choice you made, hard-to-undo picks first and marked ⚠, or "none">

Do not save the list anywhere. The calling skill or the user decides where it goes.
