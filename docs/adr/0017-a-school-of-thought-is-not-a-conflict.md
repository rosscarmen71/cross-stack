---
status: accepted
---

# A School of Thought is not a conflict, so research names no winner

Changed by [ADR 0037](0037-best-and-standard-practice-are-one-kind-of-research.md): research now says which way it would follow and why, except when brainstorming. Camps are still never treated as a conflict. A report now opens with what it would follow, not with a `Kind` line. The word caps below no longer hold, because each camp is explained in full. The key points in the chat stay short.

The scope playbooks tell two kinds of disagreement apart. In a **conflict**, sources disagree on a fact and one of them is wrong, so the stronger side is named, as before. In **camps**, sources disagree on an approach and each side wins under different conditions. Camps go into `School of Thought` blocks with a decision rule ("if <condition> → <camp>"), and no winner is named. The test is: "Could both sides be right under different conditions?" We chose this because the user wants to see the common approaches and when each one fits. Naming one winner where practitioners really differ hides exactly that.

## Consequences

- Every `Output Type` section opens with a `Kind` line, so the reader knows at once whether there are camps.
- The word caps rise to ≤ 700 (narrow) and ≤ 1,200 (broad) per section, and a narrow part with camps cites at least 2 independent sources per camp, up to 10, so that each camp can be argued on its own sources.
