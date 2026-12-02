# Conjure Best Practices

## When To Use
The brief gives a part the Output Type `best-practices`: given by the caller, inferred, or as the closest fit. It is inferred from "get into the weeds" or "dig into", where it runs after `principles` and before `standards`.

A `best-practices` section gives what practitioners do, and why.

This file is read by the researcher sub-agent for one part's `best-practices` section. You get the part's question, its Output Type and its Research Scope, and this file. Every rule shared by all sections, such as the Finding format and how sources are labelled, is in the scope playbook, which the Research Agent applies.

## Steps
1. **Read the part's question and its Research Scope.** For a `narrow` part, note the task, choice or problem the practices must serve. For a `broad` part, note the field.
2. **Look first in named projects' docs and engineering blogs, and in conference talks.** Search with `WebSearch` in standard mode, using your own search terms. Switch to extended mode only when the results are thin, niche or recent. Open every page you would cite with `WebFetch`. Never use the `deep-research` skill.
3. **Then look in forums, only to confirm that a practice is common.** A forum post never introduces a practice on its own.
4. **For each practice, note** who does it (named projects, teams or organisations), why they do it, and what it costs them: the trade-off.
5. **Sort what is common from what is contested.** A practice is common when several named practitioners do it. It is contested when named practitioners do it differently or argue against it.
6. **Write the section** in the Output Shape below, then run the Checks.

## Output Shape
```
### best-practices

<Finding F<n>: the practice in one line, with its sources>
  Who: <named projects, teams or organisations>. Why: <one line>. Trade-off: <one line>.
<… one Finding per practice>

Common vs. contested: <what is common, and what is contested, by Finding id>
```

* **Count:** 3–7 practices in a `broad` part. In a `narrow` part, at least 1 practice and at most 7.
* **Each practice:** who does it (named), why, and the trade-off.
* **Ends with:** what is common and what is contested.
* **Closest fit:** when the brief marks `best-practices` as the closest fit, the heading reads `### best-practices (closest fit)`.

## Checks
Before handing the section back, check each line. Fix any that fails.
* The named projects' docs, engineering blogs and conference talks were searched before any forum, and forums only confirm that a practice is common.
* The heading is `### best-practices`, or `### best-practices (closest fit)` when the brief marks it so.
* The count is within 3–7 in a `broad` part, or 1–7 in a `narrow` part.
* Every practice names who does it, why, and its trade-off.
* The section ends with "Common vs. contested".
