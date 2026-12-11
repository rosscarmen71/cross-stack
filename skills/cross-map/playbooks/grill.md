# Grill

## When To Use

The ticket's question needs a decision from the user, and talking is enough to make it. This is the default type.

## Steps

1. Open the interview's `SKILL.md` and follow it, and call the Skill tool for `domain-modeling`. Use `grill-what` when the question is what the user wants, `grill-how` when it is how to do something already settled, and `grilling` for anything else.
2. Grill on this ticket's question only. Ask in rounds: every question the user can already answer comes together, each with a recommended answer. A question that depends on another waits for the next round.
3. Read the decision back to the user. It is decided only when they confirm it.
4. If the decision is lasting, write it up as `domain-modeling` says: an ADR for a real trade-off that is hard to reverse, a glossary entry for a term. A one-off choice gets neither. Then follow `map-pr.md` with what the user said yes to.

## Leaves Behind

* **Decided:** the user's decision as the answer, with links to any ADR or glossary entry.
* **Not decided:** notes with what was settled, what is open and the user's reasons.
* **Either way:** the user's words in full, as `SKILL.md` "The user's words" says, put in as they were said, not left for the end.

## Never

* Answer your own question, or take a recommended answer as the user's when they did not give one.
* Commit the ADR or glossary entry anywhere but the map's PR.
