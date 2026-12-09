---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea.
disable-model-invocation: true
---

**Principles:** `principle-get-specific`, `principle-clarify-first`, `principle-prefer-visual-explanation`, `principle-ask-only-real-choices`.

Before the first round, read each principle named above in full (`../../../principle-<name>/SKILL.md`) and print one line for each: `📖 Applying principle-<name>`. They hold in every round.

Draw every question that can be drawn, as the `## Sketches` section of `../../../grill-what/SKILL.md` says.

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's: don't ask them for anything you could look up yourself. Look up a quick fact yourself, such as one or two files. Hand a big search to a helper with a fresh context window (`principle-use-helpers-on-purpose`), and don't block on it: a running search is an unsettled prerequisite, so only the questions downstream of it wait for its report; ask the rest of the frontier now. The _decisions_ the user would notice are theirs: put each to them and wait. Decide the rest yourself, as `principle-ask-only-real-choices` says.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.