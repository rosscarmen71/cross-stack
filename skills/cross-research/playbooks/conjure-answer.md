# Conjure Answer

## When To Use
The brief gives a part the Output Type `answer`: given by the caller, inferred, or as the closest fit. It is inferred from "which one should I use" or "tell me".

An `answer` section gives one direct answer, with its evidence.

This file is read by the researcher sub-agent for one part's `answer` section. You get the part's question, its Output Type and its Research Scope, and this file. Every rule shared by all sections, such as the Finding format and how sources are labelled, is in the scope playbook, which the Research Agent applies.

## Steps
1. **Read the part's question and its Research Scope.** Write down the one thing the answer must settle.
2. **Look first for the primary source that settles it fastest**: the official page, spec, release note or source file that states the answer outright. Search with `WebSearch` in standard mode, using your own search terms. Switch to extended mode only when the results are thin, niche or recent. Open the page with `WebFetch`. Never use the `deep-research` skill.
3. **Then find one confirming source** that agrees with the first. When it does not agree, keep both and show them as the scope playbook says.
4. **Write the answer in at most 2 sentences.** It answers the question directly, with no hedging the evidence does not call for.
5. **Note what would change the answer**: the fact, version or need that, if different, gives another answer.
6. **Write the section** in the Output Shape below, then run the Checks.

## Output Shape
Lay out the section as `templates/answer.md` gives. When the sources show camps, show each with the camp block in `source-rules.md`.

## Checks
Before handing the section back, check each line. Fix any that fails.
* The primary source that settles the question was searched for first, then one confirming source.
* The heading is `### answer`, or `### answer (closest fit)` when the brief marks it so.
* The section opens with `**Answer:**`, in at most 2 sentences.
* The evidence follows the answer and names its Findings.
* The section ends with the confidence, and with what would change the answer.
