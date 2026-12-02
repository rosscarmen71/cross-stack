# Conjure Principles

## When To Use
The brief gives a part the Output Type `principles`: given by the caller, inferred, or as the closest fit. It is inferred from "get into the weeds" or "dig into", where it runs first, before `best-practices` and `standards`.

A `principles` section gives the underlying ideas that guide decisions in the part's topic.

This file is read by the researcher sub-agent for one part's `principles` section. You get the part's question, its Output Type and its Research Scope, and this file. Every rule shared by all sections, such as the Finding format and how sources are labelled, is in the scope playbook, which the Research Agent applies.

## Steps
1. **Read the part's question and its Research Scope.** For a `narrow` part, note the task, choice or problem the principles must serve. For a `broad` part, note the field.
2. **Look first in foundational papers, books and official design docs.** Search with `WebSearch` in standard mode, using your own search terms. Switch to extended mode only when the results are thin, niche or recent. Open every page you would cite with `WebFetch`. Never use the `deep-research` skill.
3. **Then look in practitioner essays**, to confirm a principle and to find ones the foundational sources leave out.
4. **Keep only principles, not practices.** A principle is a rule that holds whatever tool or project you use, together with the reason it holds. "Do X with tool Y" is a practice, and belongs to `best-practices`.
5. **For each principle, note** its rule in one line, why it holds, and the sources that state it.
6. **Pick which principles bear on the request**, and why each one does.
7. **Write the section** in the Output Shape below, then run the Checks.

## Output Shape
```
### principles

<Finding F<n>: the principle's rule in one line, with its sources>
  Why it holds: <one line, sourced>
<… one Finding per principle>

Bearing on the request: <which principles, by Finding id, bear on the request, and how>
```

* **Count:** 3–7 principles in a `broad` part. In a `narrow` part, at least 1 principle and at most 7.
* **Each principle:** a one-line rule, why it holds, and its source.
* **Ends with:** which principles bear on the request, named by Finding id.
* **Closest fit:** when the brief marks `principles` as the closest fit, the heading reads `### principles (closest fit)`.

## Checks
Before handing the section back, check each line. Fix any that fails.
* The foundational papers, books and official design docs were searched before the practitioner essays.
* The heading is `### principles`, or `### principles (closest fit)` when the brief marks it so.
* The count is within 3–7 in a `broad` part, or 1–7 in a `narrow` part.
* Every principle has a one-line rule, why it holds, and a source.
* No item is a practice tied to a tool or a project.
* The section ends with "Bearing on the request", naming the principles that bear on it by Finding id.
