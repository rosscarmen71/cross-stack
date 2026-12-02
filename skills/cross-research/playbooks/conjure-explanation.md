# Conjure Explanation

## When To Use
The brief gives a part the Output Type `explanation`: given by the caller, inferred, or as the closest fit. It is inferred from "does X guarantee …", "why", "what does this mean" or "explain".

An `explanation` section says why a finding is what it is. It is not a lesson.

This file is read by the researcher sub-agent for one part's `explanation` section. You get the part's question, its Output Type and its Research Scope, and this file. Every rule shared by all sections, such as the Finding format and how sources are labelled, is in the scope playbook, which the Research Agent applies.

## Steps
1. **Read the part's question and its Research Scope.** Name the finding to be explained in one line: the behaviour, guarantee or choice the question asks about.
2. **Look first at specs, source code and official docs.** Search with `WebSearch` in standard mode, using your own search terms. Switch to extended mode only when the results are thin, niche or recent. Open every page you would cite with `WebFetch`. Never use the `deep-research` skill.
3. **Then look at expert explainers**, for the steps the specs and docs leave implicit.
4. **Build the causal chain**: the ordered steps from the root cause to the finding, each step one line that follows from the one before. Every step rests on its own Finding. A step you cannot source is never filled in by guesswork.
5. **Write the "so what"**: one line on what the finding means for the request.
6. **Write the section** in the Output Shape below, then run the Checks.

## Output Shape
```
### explanation

Finding: <the finding being explained, in one line>

<the Findings behind the chain>

1. <first step of the causal chain> (F<n>)
2. <next step, following from step 1> (F<n>)
<… one line per step, each naming its Finding>

So what: <one line on what this means for the request>
```

* **Count:** one finding, then a causal chain with every step sourced, of at least 1 step, in any part.
* **Each step:** one line that follows from the step before, naming the Finding it rests on.
* **Ends with:** a one-line "so what".
* **Closest fit:** when the brief marks `explanation` as the closest fit, the heading reads `### explanation (closest fit)`.

## Checks
Before handing the section back, check each line. Fix any that fails.
* The specs, source code and official docs were searched before the expert explainers.
* The heading is `### explanation`, or `### explanation (closest fit)` when the brief marks it so.
* The section opens with the finding being explained, in one line.
* Every step of the causal chain follows from the one before and names its Finding.
* The section ends with a one-line "So what".
* Nothing in it teaches the topic beyond the chain.
