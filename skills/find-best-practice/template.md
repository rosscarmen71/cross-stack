# Output Template: best-practice

```
### best-practice

Overall: <one line on the user's whole plan, and what to change>      ← only when the request holds the user's plan

#### What it would follow
<what it would follow, and why, naming the Findings it rests on>

#### What is mostly agreed
<Finding F<n>: one agreed practice, with its sources>
  Your idea: "<part of the plan>" → <comment>. <why>      ← beside the question it belongs to
<… one Finding per agreed practice>

#### Where people disagree: <the question>
<each camp, in the camp block of source-rules.md>
<… one heading per disagreement explained in full>

Smaller disagreement, one line: <the question>. <why picking either side changes little>. <its link>
Where it looked for people who disagree: <the places searched>

#### Official rules (kept apart from advice)
<Finding F<n>: <name>, <version or body>: what it requires, MUST or SHOULD, with its sources>

#### Not covered
  Your idea: "<part of the plan>" → Nothing to compare with. Counts as neither a mistake nor a match.
```

* **Order:** what it would follow, what is mostly agreed, each disagreement, official rules. Only brainstorming and the cases with no camps, below, change it.
* **What it would follow:** when what is common and what is recommended differ, it names both and says which it would follow and why. When each camp is right in different cases, it says which fits the user's case, or when to use each if there is no case yet.
* **Each disagreement:** its camps follow the camp block in `../cross-research/source-rules.md` (`## Camp Block`), in full or as one line and a link.
* **Official rules:** standards, laws and official specs only, never mixed into advice. A part with none says so in one line.
* **The user's plan:** only when the request holds one. The section opens with the `Overall:` line. Each part of the plan gets one `Your idea:` line beside the question it belongs to, with exactly one of these comments: `Matches` (with a link to someone who does it), `Change it`, `Keep it`, `People disagree` (with the camp it is closest to), or `Nothing to compare with`. A part no question covers goes under `#### Not covered`, which is left out otherwise.
* **Brainstorming:** no pick. The section is only this:

  ```
  ### best-practice

  #### Directions people take
  <the direction's drawing block>
  <Finding F<n>: one direction, with why people take it, with its sources>
  <… one Finding per direction>
  ```

* **Drawing:** each camp starts with its drawing block, as the camp block shows, and so do each direction when brainstorming and the one way when nearly everyone agrees. How to write one is in `../cross-research/source-rules.md` (`## Drawing Block`).
* **No camps.** The section opens with which case it is, in place of `#### What it would follow` and `#### Where people disagree`. Official rules still follow, kept apart:

  ```
  #### Nearly everyone agrees
  <the one way, with the same parts as a camp>
  Where it looked for people who disagree: <the places searched>

  #### Hardly anyone has written about it
  Where it looked: <the places searched>
  Closest thing (similar, not the same): <Finding F<n>>
  What it would try (a guess): <the guess>
  What would change its mind: <the fact that would>
  ```

* **Closest fit:** when the brief marks `best-practice` as the closest fit, the heading reads `### best-practice (closest fit)`.
