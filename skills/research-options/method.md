# Method: research-options

## When To Use
The brief gives a part of kind `options`: from `research-options`, or from `/cross-research`.

An `options` section finds the 2 to 4 strongest, really different ways to do one thing, says what it left out and why, and picks one for the user's case. Each way comes with who uses it and the best thing to read on it.

This file is read by the researcher sub-agent for the part's `options` section. You get the part's question, its Research Scope and this file. Every rule shared by all sections is in `../cross-research/source-rules.md`, which the Research Agent applies.

**For the Research Agent, before the part runs:** when knowing what others do could change the pick, or when you are unsure whether it could, the pick needs best practice first.
* When the brief already has a `best-practice` part on the same topic, or its context holds a best-practice report on it, reuse those Findings. Run nothing new.
* Otherwise, add a `best-practice` part on the same topic, with the same Research Scope, and run it first. Use `../find-best-practice/method.md` as its method and `../find-best-practice/template.md` as its layout. It is returned as its own part, before this one.
* Pass its Findings into this part, cited as `Part <n>·F<k>`, as `source-rules.md` (step 12) passes broad Findings into a narrow part.

## Steps
1. **Read the part's question and its Research Scope.** Note the user's case: the task, plan or problem the choice serves. Take the criteria from the choice: what the user needs, such as cost, effort or growth. For a `broad` part with no case yet, take the criteria the field's sources use to tell the ways apart.
2. **Look for the strongest, really different ways.** List the candidates from a first `WebSearch`, using your own search terms. Search for the people who know best, and for the best thing to read on each way, such as the maker's own guide or a respected team's write-up.
3. **Look first at each way's official docs.** Search with `WebSearch` in standard mode. Switch to extended mode only when the results are thin, niche or recent. Open every page you would cite with `WebFetch`, and read each criterion off the way's own docs. Never use the `deep-research` skill. Then look at named teams' write-ups and comparisons, for what the official docs leave out or play down.
4. **A way earns a place** only if a respected team uses it and wrote about how it went, or a trusted source shows it working on a similar problem.
5. **Leave out** near-copies of another way, ways nobody shows working, and ways that cannot work for the user's case. Give each one line saying why.
6. **Keep 2 to 4 ways, and never more than 5.** When only one good way holds up, show it and say there is no real second. Never add a filler way.
7. **For each way, gather** how it works, who uses it, when it is good, what it costs, and what to read first. Who uses it names the teams or projects, by Finding id. What to read first is the best thing to read on that way.
8. **Use the best-practice Findings** when the brief passes them in as `Part <n>·F<k>`. Say whether they agree with the pick or change it.
9. **Make one pick for the user's case**, with why. It rests only on Findings with 2 or more independent sources, as `source-rules.md` requires. For a `broad` part with no case yet, say which way fits which case, and still name the one you would start with.
10. **Describe each way in words.** Never compare the ways in a ratings table.
11. **Return what the Output Shape needs**, then run the Checks.

## Output Shape
Lay out the section as `template.md` gives.

## Checks
Before handing the section back, check each line. Fix any that fails.
* Each way's official docs were searched before named teams' write-ups and comparisons.
* Every kept way is used by a respected team that wrote about how it went, or a trusted source shows it working on a similar problem.
* There are 2 to 4 ways, never more than 5, and no near-copies. With one good way, the section says there is no real second.
* Every way has how it works, who uses it, when it is good, what it costs, and what to read first.
* Every way left out has one line saying why.
* There is exactly one pick, with why, and it names the Findings it rests on.
* When best practice could change the pick, or you were unsure, its Findings were used and the pick says whether they agree.
* No ratings table.
