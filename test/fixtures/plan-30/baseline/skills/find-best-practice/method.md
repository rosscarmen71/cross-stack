# Method: find-best-practice

## When To Use
The brief gives a part of kind `best-practice`: from `find-best-practice`, or from `/cross-research`. Best and standard practice are one kind of research (ADR 0037).

A `best-practice` section says what people do, the camps they fall into, which one it would follow and why, and the official rules, kept apart from advice. When the request holds the user's plan, it comments on the plan beside each question.

This file is read by the researcher sub-agent for the part's `best-practice` section. You get the part's question, its Research Scope and this file. Every rule shared by all sections is in `../cross-research/source-rules.md`, which the Research Agent applies.

## Steps
1. **Read the part's question and its Research Scope.** Note the user's case: the task, choice or plan the findings must serve. Note whether the request holds the user's plan or idea, and whether the user is brainstorming.
2. **Look for the camps first.** Search for where people disagree about the topic, as well as for what they do, so that every camp is on the map before you go deep into any one.
3. **Search the sources in this order:**
   1. **Official rules and standards**: standards bodies (IETF, W3C, ISO, ECMA), laws and official specs. Read the requirement in the standard itself, and keep its own strength: MUST is a requirement, SHOULD is a recommendation, and the two are never merged.
   2. **The maker's own guide** for the tool, platform or library the question is about.
   3. **Named teams' write-ups and talks**: engineering blogs, case studies and conference talks by named projects, teams or organisations.
   4. **Forums, only to confirm that something is common.** A forum post never brings in a practice or a camp on its own.
4. **Sort what you found into three groups:** what is mostly agreed, each disagreement with its camps, and the official rules, kept apart from advice. For each disagreement, note the conditions under which each side holds, so the Research Agent can tell camps from conflicts with the test in `source-rules.md` (step 9, outcome 4).
5. **For each camp, gather what the camp block needs** (`source-rules.md`, `## Camp Block`), including how common it is and how good its reasons are. For how common, name the projects, teams or surveys that show it. For how good its reasons are, weigh the evidence behind them as `source-rules.md` weighs sources.
6. **Judge each disagreement:** would picking the other side change what the user does? The camp block says how each case is shown.
7. **Decide what it would follow, and why.**
   * When what is common and what is recommended differ, name both, and say which it would follow and why.
   * When each camp is right in different cases, say which camp fits the user's case, or when to use each if there is no case yet.
   * When the user is brainstorming, make no pick. List the directions people take, each with why they take it.
8. **When there are no camps, say which case it is first.**
   * **Nearly everyone agrees:** say so, explain the one way with the same parts as a camp, and say where you looked for people who disagree. Never invent a second camp.
   * **Hardly anyone has written about it:** say so, then where you looked, the closest thing (marked as similar, not the same), what you would try (marked as a guess), and what would change your mind.
9. **Compare the user's plan**, when the request holds one. Split it into its parts. Put each part beside the question it belongs to: something mostly agreed, a disagreement, or an official rule. Give each part exactly one of these five comments:
   * **Matches**: it does what the usual way does. Always give a link to someone who does it.
   * **Change it**: it differs from the usual way, and the reason behind the usual way is true for the user too.
   * **Keep it**: it differs from the usual way, but the reason behind the usual way is not true for the user.
   * **People disagree**: name the camp it is closest to.
   * **Nothing to compare with**: no source covers it. It counts as neither a mistake nor a match.

   Then write one line on the whole plan, and what to change, if anything.
10. **Return what the Output Shape needs**, then run the Checks.

## Output Shape
Lay out the section as `template.md` gives.

## Checks
Before handing the section back, check each line. Fix any that fails.
* Where people disagree was searched for, as well as what they do.
* Official rules and standards were searched first, then the maker's own guide, then named teams' write-ups and talks. Forums only confirm that something is common.
* Official rules are kept apart from advice, each with its own strength: MUST or SHOULD.
* Every camp has what the camp block needs, including how common it is and how good its reasons are.
* There is one line on what it would follow and why, or, when brainstorming, directions with why and no pick.
* With no camps, the section says "nearly everyone agrees" or "hardly anyone has written about it" first, and a guess or a similar thing is labelled as such.
* When the request holds the user's plan, each part has exactly one of the five comments, "Matches" always has a link, and one line sums up the plan.
