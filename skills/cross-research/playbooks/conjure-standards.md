# Conjure Standards

## When To Use
The brief gives a part the Output Type `standards`: given by the caller, inferred, or as the closest fit. It is inferred from "not sold on this", "is this how it's done" or "would I need …", where it runs first, before `examples`. It is also inferred from "get into the weeds" or "dig into", where it runs after `principles` and `best-practices`.

A `standards` section gives the formal or de facto standards that apply, and what they require.

This file is read by the researcher sub-agent for one part's `standards` section. You get the part's question, its Output Type and its Research Scope, and this file. Every rule shared by all sections, such as the Finding format and how sources are labelled, is in the scope playbook, which the Research Agent applies.

## Steps
1. **Read the part's question and its Research Scope.** Note the case the standards must cover: the request's task, choice or problem for a `narrow` part, or the field for a `broad` part.
2. **Look first at standards bodies (IETF, W3C, ISO, ECMA) and official vendor specs.** Search with `WebSearch` in standard mode, using your own search terms. Switch to extended mode only when the results are thin, niche or recent. Open every page you would cite with `WebFetch`, and read the requirement in the standard itself. Never use the `deep-research` skill.
3. **Then look at the docs of the dominant tools**, as de facto standards, when no formal standard covers the case or when the tools go beyond one.
4. **For each standard, note** its name, its version or the body that publishes it, whether it is formal or de facto, and what it requires. Keep its own words: MUST is a requirement, SHOULD is a recommendation, and the two are never merged.
5. **Decide whether the request's case is covered**: fully, partly (say which part is not) or not at all.
6. **Write the section** in the Output Shape below, then run the Checks.

## Output Shape
```
### standards

<Finding F<n>: <name>, <version or body> (formal | de facto): what it requires, MUST vs. SHOULD, with its sources>
<… one Finding per standard>

Covered? <yes | partly | no>: <what the standards cover of the request's case, and what they leave out, by Finding id>
```

* **Count:** at least 1 standard in any part. A standard may take more than one Finding when it has several requirements that matter.
* **Each standard:** its name, its version or body, formal or de facto, and what it requires, with MUST kept apart from SHOULD.
* **Ends with:** whether the request's case is covered.
* **Closest fit:** when the brief marks `standards` as the closest fit, the heading reads `### standards (closest fit)`.

## Checks
Before handing the section back, check each line. Fix any that fails.
* The standards bodies and official vendor specs were searched before the dominant tools' docs.
* The heading is `### standards`, or `### standards (closest fit)` when the brief marks it so.
* There is at least 1 standard.
* Every standard has its name, its version or body, formal or de facto, and what it requires.
* Every requirement keeps the standard's own strength: MUST or SHOULD.
* The section ends with "Covered?", saying whether the request's case is covered.
