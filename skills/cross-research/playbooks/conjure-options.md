# Conjure Options

## When To Use
The brief gives a part the Output Type `options`: given by the caller, inferred, or as the closest fit. It is inferred from "what are my choices" or "which approach".

An `options` section compares the viable choices, and recommends one.

This file is read by the researcher sub-agent for one part's `options` section. You get the part's question, its Output Type and its Research Scope, and this file. Every rule shared by all sections, such as the Finding format and how sources are labelled, is in the scope playbook, which the Research Agent applies.

## Steps
1. **Read the part's question and its Research Scope.** Note the decision the options serve, and take the comparison criteria from it: what the caller needs, such as new dependencies, effort, speed or cost. For a `broad` part with no decision yet, take the criteria the field's sources use to tell the options apart.
2. **List the candidate options** from a first `WebSearch`, using your own search terms.
3. **Look first at each option's official docs.** Search with `WebSearch` in standard mode. Switch to extended mode only when the results are thin, niche or recent. Open every page you would cite with `WebFetch`, and read each criterion off the option's own docs. Never use the `deep-research` skill.
4. **Then look at practitioner comparisons**, for what the official docs leave out or play down.
5. **Keep the viable options**: 2–5 in a `broad` part, 1–5 in a `narrow` part. Drop an option that fails a hard need of the decision, and say in one line why it was dropped.
6. **Fill the table**: one row per option, one column per criterion, and a last column with the Finding ids each row rests on.
7. **Recommend one option**, and name the Findings the recommendation rests on.
8. **Write the section** in the Output Shape below, then run the Checks.

## Output Shape
```
### options

<the Findings behind the table, one per fact used>

| Option | <criterion 1> | <criterion 2> | … | Findings |
|---|---|---|---|---|
| A. <option> | … | … | … | F1, F2 |
| B. <option> | … | … | … | F2, F3 |

**Recommendation: <option>**. <why, in one or two sentences>. It rests on <Finding ids>.
```

* **Count:** a comparison table of 2–5 options × criteria from the decision in a `broad` part. In a `narrow` part, at least 1 option and at most 5.
* **Each option:** one row, with a cell for every criterion taken from the decision, and the Finding ids it rests on.
* **Ends with:** one recommendation that names the Findings it rests on.
* **Closest fit:** when the brief marks `options` as the closest fit, the heading reads `### options (closest fit)`.

## Checks
Before handing the section back, check each line. Fix any that fails.
* Each option's official docs were searched before the practitioner comparisons.
* The heading is `### options`, or `### options (closest fit)` when the brief marks it so.
* The comparison table has 2–5 options in a `broad` part, or 1–5 in a `narrow` part, and its criteria come from the decision.
* Every cell rests on a Finding, and every row names its Finding ids.
* The section ends with exactly one `**Recommendation: <option>**` line, which names the Findings it rests on.
