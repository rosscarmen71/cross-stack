# Conjure Examples

## When To Use
The brief gives a part the Output Type `examples`: given by the caller, inferred, or as the closest fit. It is inferred from "come up with examples", "different ways" or "what do others do". It is also inferred from "not sold on this", "is this how it's done" or "would I need …", where it runs after `standards`.

An `examples` section gives real cases, with references.

This file is read by the researcher sub-agent for one part's `examples` section. You get the part's question, its Output Type and its Research Scope, and this file. Every rule shared by all sections, such as the Finding format and how sources are labelled, is in the scope playbook, which the Research Agent applies.

## Steps
1. **Read the part's question and its Research Scope.** Note what the cases must show: how others handled the request's task, choice or problem for a `narrow` part, or the range of approaches in the field for a `broad` part.
2. **Look first at public repos (source code), case studies and postmortems.** Search with `WebSearch` in standard mode, using your own search terms. Switch to extended mode only when the results are thin, niche or recent. Open every page you would cite with `WebFetch`. For a repo, link the file that shows what they did, not only the repo's front page. Never use the `deep-research` skill.
3. **Then look at blog write-ups**, for cases with no public code or report.
4. **Keep real cases only.** A case is something a named project, team or person actually did. A made-up or "for instance" case is never an example.
5. **For each case, note** what they did, the link that shows it, and how it relates to the request.
6. **Find the pattern across the cases**: what they share, and where they differ and why.
7. **Write the section** in the Output Shape below, then run the Checks.

## Output Shape
```
### examples

<Finding F<n>: who did what, with the link that shows it>
  Relation: <how this case relates to the request, in one line>
<… one Finding per case>

Pattern: <what the cases share, and where they differ, by Finding id>
```

* **Count:** 3–6 real cases in a `broad` part. In a `narrow` part, at least 1 case and at most 6.
* **Each case:** what they did, its link, and how it relates to the request.
* **Ends with:** the pattern across the cases.
* **Closest fit:** when the brief marks `examples` as the closest fit, the heading reads `### examples (closest fit)`.

## Checks
Before handing the section back, check each line. Fix any that fails.
* The public repos, case studies and postmortems were searched before the blog write-ups.
* The heading is `### examples`, or `### examples (closest fit)` when the brief marks it so.
* The count is within 3–6 in a `broad` part, or 1–6 in a `narrow` part.
* Every case is real and has what they did, its link, and how it relates to the request.
* The section ends with "Pattern", naming the cases by Finding id.
