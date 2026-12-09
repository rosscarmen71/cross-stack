# When An Agent Asks

An agent that plans or builds, or `/cross-critique`, has a design choice that other parts depend on. It reads this playbook and follows it itself, then gets one answer back and carries on. Nothing is saved and no page is made.

## Input

The asking agent writes down, for itself:

```
Caller: <the skill or agent asking>
Question: <the one design choice>
Approved: <the plan, Sub-plan or Task the user approved, or "none">
Mode: <hands-on | hands-off, for a build>
```

## 1. Check

* **The plan already decides it** (its Sub-plan, its `How`, or a decision record): the answer is "Follow the plan", with where it says so. Stop.
* **Nothing else depends on the choice**, or it is a plain bug: it is not a design question. Make the smallest sensible choice and carry on. `/cross-critique` asks nothing about a plain bug.

## 2. Look

Read the parts the choice touches. When a tool decides the answer, read the tool maker's own guide on the point and name it in the answer.

## 3. Design Twice

* If you can start agents and the question is not really small (one file, easy to undo, nothing else depending on its shape), read `../../architect/SKILL.md` and run only its Phase A and Phase B with several designers, each in its own folder under `<tmp>/cross-design-<YYYYMMDD-HHMMSS>/`, never a git worktree. `arena` may run its judge, pick a base and graft, since the asking agent needs one answer. Stop at the chosen sketch. Never architect's Phase C going straight on, its Phase D or Phase E. Building the answer is the asking agent's own work, after this playbook ends [principle-use-helpers-on-purpose].
* If you cannot start agents, design it twice yourself: two answers of really different shape, compared on the principles in `SKILL.md`, in order [principle-shaping-or-settled-work].

## 4. Answer

Give one answer, in this form:

```
Answer: <the one choice>
Why: <one line>
Sketch:
  <the code-level sketch: the pieces, their names, what passes between them>
Changes what the user approved: <no | yes: what they would get that differs>
```

Name the choice in your plan or your report, such as "Design choices made during the build: <answer> (asked /cross-design; the plan left it open)".

## 5. Flag

If the answer changes what the user approved, the user is asked, and that change waits for their yes. Never narrow or widen an approved plan, Sub-plan or Task on your own. Hands-on: ask right away, and keep building the rest. Hands-off: build the choice closest to what they approved, and make the answer and the question the first thing in the report [principle-shaping-or-settled-work].

## When `/cross-critique` Asks

It asks whether something about how the code is organized is really a problem. Steps 2 and 3 run the same, then the answer is:

```
Really a problem: <yes | no>: <one line why>
One better way: <one way, not a whole design; only on yes>
```

On "no", no ticket is made. On "yes", the ticket carries the one better way.
