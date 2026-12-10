# Source Rules

## When To Use

The Research Agent (`cross-research-chef`) follows this file for every part of every research report, whatever its Research Scope. It holds every rule that all research reports share, written once (ADR 0009). The part's scope playbook, `playbooks/scope-narrow.md` or `playbooks/scope-broad.md`, gives only how the part ends and how many distinct sources it cites. The `conjure-<type>.md` playbooks hold only each Output Type's search method, and `playbooks/templates/<type>.md` its section shape.

## Steps

1. **Read the part.** Note its question, its Research Scope, its Output Types in run order (each given, inferred or closest fit), and any broad Findings the brief passes into it. Note the run date (today's date) as `YYYY-MM-DD`.

2. **Sort out the points about this project.** A point is about this project when it asks about this project's own code, files, conventions or past decisions. Never open, list or search project files to answer one: use only what the brief's context pasted in.
   * The brief holds the facts: answer the point from the brief, and cite it as `from brief`, quoting or naming the pasted fact it rests on.
   * The brief lacks the facts: do not guess. The part carries the notice `⚠ The brief lacked the facts needed`, which names exactly what is missing (the file, the decision record, the commit or the setting) and says to paste it into `Context:` for a sourced answer. General points that do not depend on those facts are still researched.

3. **Write the part's question in your own words.** It must not repeat ≥ 8 consecutive words of the brief's `Context:`. This rewritten question is the only form of the request a sub-agent ever sees. Pasted context never leaves the machine verbatim, in a prompt or in a web query.

4. **Start one researcher per Output Type.** Spawn one `general-purpose` sub-agent per Output Type of the part, all at once in the background, on the Research Agent's own model. Never use the `deep-research` skill. Each researcher's whole prompt is the template below, filled in. It gets only the part's question, its Output Type, its Research Scope and the text of `conjure-<type>.md`, never the brief's raw `Context:`, the caller's answers or any other part (`principle-use-helpers-on-purpose`).

   ```md
   You are a researcher for one part of a /cross-research run. You read no project file and write no file.

   - Question: <the part's question, from step 3>
   - Output Type: <type>
   - Research Scope: <narrow or broad>
   - Run date: <YYYY-MM-DD>

   Method for this Output Type (follow its steps, and return what its Output Shape needs):
   <the full text of conjure-<type>.md>

   Output Shape for this Output Type:
   <the full text of templates/<type>.md>

   Rules:
   - Search with WebSearch in standard mode first. Use extended mode only when results are thin, niche or recent. Open pages with WebFetch. Use no other research tool and never the deep-research skill.
   - Write your own short search terms. Never paste the question whole into a query.
   - Cite only pages you opened, and only for what the page itself says. Never cite from memory.
   - Label each source primary, practitioner or forum, and give its date as YYYY-MM, or YYYY when only the year is known. Take the date from the page.
   - Look for ≥ 2 independent sources (a different author or organisation) for every claim. Two pages from one author, organisation or docs site count as one.
   - When sources disagree, keep both sides and say so. Never drop the weaker side.
   - Say "No reliable source found" for a point only after ≥ 3 differently worded standard searches plus 1 extended-mode search. List those queries.

   Return, as Markdown:
   - Claims: one line each, each with its sources as [title](url) · kind · date, and the sentence from each page that supports it.
   - Conflicts: each point where sources disagree, with both sides and their sources.
   - No reliable source found: each such point, with the queries you ran.
   - Queries: every web query you ran, marked standard or extended.
   ```

5. **Number the Findings.** Turn the researchers' claims into Findings with ids `F1…Fn`, numbered through the whole part across all its Output Type sections, in run order. Findings from the brief (step 2) are numbered with them. Merge two claims that say the same thing into one Finding with all their sources.

6. **Start the camp-hunter when people could disagree.** Run this step when people could disagree about the part's topic, or when you are unsure whether they could. Skip it for a plain fact that people could not disagree about. After every researcher of the part has returned, spawn one fresh `general-purpose` sub-agent in the background, on Sonnet when the Research Agent runs on Opus, and on Opus otherwise. It gets only the researchers' claims, never the question, the brief or any researcher's notes. It looks for camps the researchers missed and for evidence against their claims. Its whole prompt is the template below, filled in. Number its claims as Findings after the researchers' ones (step 5). They go to the Link Checker (step 7) like every other Finding.

   ```md
   You are the camp-hunter for one /cross-research part. You read no project file and write no file.

   Below are the claims the researchers made. Find what they missed:
   - Missed camps: other schools of thought or practice on this topic, who is in each, and why they do it that way.
   - Evidence against: sources that contradict a claim.

   Rules:
   - Search with WebSearch in standard mode first. Use extended mode only when results are thin, niche or recent. Open pages with WebFetch. Use no other research tool and never the deep-research skill.
   - Cite only pages you opened, and only for what the page itself says. Never cite from memory.
   - Label each source primary, practitioner or forum, and give its date as YYYY-MM, or YYYY when only the year is known.

   Return, as Markdown:
   - Missed camps: one line each, with its sources as [title](url) · kind · date, and the sentence from each page that supports it.
   - Evidence against: the claim's id, then what contradicts it, with its sources in the same form.
   - Queries: every web query you ran, marked standard or extended.

   <one line per claim: F<k>: <claim>>
   ```

7. **Start one fresh Link Checker.** Spawn one more `general-purpose` sub-agent, on the Research Agent's own model, after every researcher of the part, and the camp-hunter when it ran, has returned. It did not write the claims, and it gets only the claims and their links, never the question, the brief or any researcher's notes. Its whole prompt is the template below, filled in. Findings cited `from brief` and Findings passed in from a broad part are not sent to it (`principle-maker-never-has-the-last-word`).

   ```md
   You are the Link Checker for one /cross-research part. You read no project file and write no file.

   Open every link below with WebFetch. For each link, say:
   - ok: the page exists and says what the claim says;
   - wrong: the page exists but does not say what the claim says;
   - dead: the page does not open.
   Also give the date the page shows, as YYYY-MM or YYYY, when it differs from the one listed.
   Then give each Finding one verdict: keep, downgrade (with the reason) or drop (with the reason). Drop a Finding when none of its links is ok. Judge only from the opened pages. Never search for other sources.

   <one block per Finding: F<k>: <claim>, then each of its links as [title](url) · date>
   ```

8. **Apply the Link Checker's verdicts.** Remove every source that is not `ok`, and correct its date where the Link Checker found another. A Finding with no source left is dropped. A Finding that lost sources has its confidence set again from what is left. Only sources that passed the Link Checker reach the report: that is what "checked against an opened link" means. Renumber the Findings so the ids stay `F1…Fn` with no gap, and update every reference to them.

9. **Give every point exactly one of these 8 outcomes:**
   1. **From brief:** about this project, and the brief holds the facts. Cited `from brief` (step 2).
   2. **Missing facts:** about this project, and the brief lacks the facts. The `⚠ The brief lacked the facts needed` notice (step 2).
   3. **No reliable source:** nothing reliable was found after the search minimum. Write `No reliable source found` for the point. Any reasoning you add is labelled `Unsourced reasoning` with confidence `low`, and is never presented as fact.
   4. **Conflict:** reliable sources disagree, and one side must be wrong. Before you call it a conflict, ask: could both sides be right under different conditions? If so, they are camps, not a conflict: show each side with the camp block (`## Camp Block`), and give its points their other outcomes. Otherwise write the `⚖ Sources disagree` block: both sides, each with its sources, then the stronger side named with a reason (primary over practitioner over forum, newer over stale, more independent sources over fewer, a measured result over an anecdote).
   5. **Basis of a recommendation:** a recommendation or decision line (a pick, or what the report would follow) rests on it, and it has ≥ 2 independent sources. It is used, and named there by id.
   6. **Single-source context:** a recommendation would rest on it, but it has only 1 source, or only sources from one author, organisation or site. It stays as context, is never used to recommend, and the line that would have used it says it is single-source context only.
   7. **Stale:** its newest source is more than 36 months before the run date, on a fast-moving topic. The Finding is kept, the source is marked `⚠ stale` and its confidence is lowered one step.
   8. **Normal:** its sources are reliable, agree and are current. Shown with each source's kind and date and a confidence label with its reason.

   The stale check also applies to points in outcomes 4 to 6. A "fast-moving topic" is software, AI/ML, web or security.

10. **Set the sources and confidence of each Finding.**
   * **Sources.** Every Finding has at least 1 linked source, or a `from brief` citation. "Independent" means a different author or organisation: two pages from the same author, organisation or docs site count as one. No report relies only on a company selling the thing it recommends. A maker's guide to using its own tool still counts. Names and links are never left out.
   * **Kind.** `primary`: the standard, spec, official docs, source code, paper or the maker's own statement. `practitioner`: a named person's or team's account of their own practice, such as an engineering blog, a talk, a book, a tutorial or a case study. `forum`: Q&A sites, discussion threads, comments and social posts. Within a Finding, list sources primary first, then practitioner, then forum, newest first within a kind.
   * **Date.** Every source shows its date as `YYYY-MM`, or `YYYY` when only the year is known. A source dated more than 36 months before the run date is marked `⚠ stale` after its date.
   * **Confidence.** Every Finding has a label, `high`, `medium` or `low`, and a one-line reason. `high`: ≥ 2 independent sources agree, at least one primary, none stale. `medium`: one primary source, practitioner sources only, or an inference from the sources. `low`: forum sources only, stale sources only, or unsourced reasoning. A stale source on a fast-moving topic lowers the label one step.

11. **Write each Output Type section** in the shape its `conjure-<type>.md` → `Output Shape` gives, which is the layout file the brief lists for it (`templates/<type>.md`, or a small skill's `template.md`), under the heading `### <type>`, or `### <type> (closest fit)` when the brief marks it closest fit. In a broad part the item counts of that shape are minimums and maximums. In a narrow part each section needs only at least 1 item, and the maximums still hold. Every recommendation and every decision line names by id every Finding it rests on, and each of those Findings has ≥ 2 independent sources. Show every conflict: never leave one out. No section has a word limit. Explain every word a newcomer would not know where it is first used.

12. **Broad Findings in a narrow part.** When the brief passes a broad part's Findings into a narrow part, or a `best-practice` part's Findings into an `options` part of the same scope (read as the broad and the narrow part), the narrow part cites each one as `Part <n>·F<k>`, with `<n>` the broad part's number and `<k>` its id there. It is not researched or link-checked again, it keeps its sources and confidence from the broad part, and its sources count toward the narrow part's distinct sources. A recommendation may rest on it when it has ≥ 2 independent sources.

13. **Write the part ending** that the part's scope playbook gives.

14. **Write the TL;DR last.** Open the part with `**TL;DR**` and 2–3 sentences that state what the Findings and the ending say. It makes no claim that no Finding supports. Each part has its own TL;DR, and the report has no overall TL;DR.

15. **Check the distinct sources.** Count the distinct sources the part cites, including those of `Part <n>·F<k>` Findings. Pages from one author, organisation or docs site count as one, and `from brief` does not count. The part's scope playbook gives how many distinct sources it cites.
    * Too few: start one more researcher (step 4) for the thinnest Output Type, naming the gaps in its question, and check its new Findings with a fresh Link Checker (steps 7 and 8). If the part is still short, it must carry `No reliable source found` for the points that lack sources. Fewer sources are allowed only alongside that notice.
    * Too many: drop the lowest-confidence Findings, or their weakest sources, until the count fits. Never drop a Finding a recommendation or decision line rests on, or a side of a conflict.

16. **Add the Link Checker line.** When the Link Checker dropped Findings in this part, the part's last line is `_Link Checker dropped <n> finding(s): <reasons>_`. When nothing was dropped, there is no such line.

17. **Return the part** in the Output Shape below, and go on to the next part of the brief. After the last part, when the caller is an agent, add the `## Assumptions` section that lists the assumptions the brief states. It is always the last section of the report.

## Output Shape

* **One part**, in Markdown, in this order:

  ```md
  ## Part <n> (<scope>): <the part's question, as a short title>
  **TL;DR** <2–3 sentences>

  <⚠ The brief lacked the facts needed notice, only when step 2 found missing facts>

  ### <type>                      ← or: ### <type> (closest fit)
  <the section, in the shape of conjure-<type>.md → Output Shape, built from Findings and notices>

  ### <next type>
  …

  <the part ending>

  _Link Checker dropped <n> finding(s): <reasons>_   ← only when Findings were dropped
  ```

* **A Finding:**

  ```md
  **F3** · medium: SSE keeps one connection open, and some proxies buffer it.
    _Why medium: primary source, but proxy behaviour varies._
    - [MDN: Using server-sent events](https://…) · primary · 2026-05
    - [Forum thread: SSE behind nginx](https://…) · forum · 2022-06 ⚠ stale
  ```

* **A Finding answered from the brief:**

  ```md
  **F1** · high: The plan view serves files with Python's standard library only.
    _Why high: stated in the pasted context._
    - from brief: "serve-plan.py uses http.server and no third-party package"
  ```

* **The notices**, with these exact strings:

  ```md
  **⚠ The brief lacked the facts needed**: <what the question is about>. Missing: <exactly what is missing>. Paste it into `Context:` to get a sourced answer.

  **No reliable source found** for <the point>.
    _Unsourced reasoning · low: <the reasoning, if any>._

  **⚖ Sources disagree**: <the point>
    - Side A: <claim> · <its sources, as [title](url) · kind · date>
    - Side B: <claim> · <its sources, as [title](url) · kind · date>
    - Stronger: <A or B>. <why>
  ```

* **A recommendation or decision line** names its Findings by id:

  ```md
  **Recommendation: A**. It rests on F1 and F2 (≥ 2 independent sources each). F3 is single-source context only.
  ```

* **After the last part**, for an agent caller only:

  ```md
  ## Assumptions
  - <one line per assumption the brief states>
  ```

## Camp Block

When sources disagree and both sides could be right under different conditions (step 9, outcome 4), each side is a camp. Every kind of research shows camps the same way, so the camps can be read side by side.

* When picking the other camp would change what the user does, explain each camp in full with these seven parts, in this order, after its drawing block (`## Drawing Block`):

  ```md
  **Camp <n>: <a short name>**
  <its drawing block>
  - How it works: <what the camp does>
  - Why they do it: <its reasons, by Finding id>
  - Good when · bad when: <the cases it fits, and the cases it does not>
  - What the other camp says: <the other camp's case against it>
  - How common: <how many people or projects do it, by Finding id>
  - How good its reasons are: <how strong its evidence is, and why>
  - Read first: <the source to read first, as [title](url) · kind · date>, then the other sources
  ```

* When picking either camp changes little for the user, give the disagreement one line and a link. Leave no camp out.
* A camp's reason is never only "most people do it" or "it is better".

## Drawing Block

A drawing block is a short plain-text picture of how one camp works. The Report Page draws it, and the saved `.md` still reads well without it being drawn.

* **Who gets one.** Every camp explained in full, the one way when nearly everyone agrees, each way of an `options` section, and each direction when brainstorming. It comes first, before the text it draws. A disagreement given one line, a one-fact answer and a part where hardly anyone has written about it get no drawing block.
* **How it is written.** A fenced block opened with ```` ```drawing <kind> ````, where the kind is one of exactly these four:
  * `steps`: things that happen in order, such as signing in. One line of items joined by `->`.
  * `tree`: how things are arranged, such as folders or menus. One item per line, indented by two spaces per level.
  * `before-after`: what a change does. Exactly two lines, the first starting `before:` and the second `after:`.
  * `screen`: what someone sees, such as a page or a form. One line per row, with each box written as `[ text ]`.
* **What it shows.** Only what that camp's "How it works" says, never anything new.
* **One kind per disagreement.** Every camp of one disagreement, every way of one `options` section and every direction of one brainstorm uses the same kind, so they can be compared line by line.

````md
**Camp 1: Passkeys first**
```drawing steps
Tap "Sign in" -> Fingerprint -> Signed in
```
- How it works: The phone or laptop keeps a secret key, and checks it whenever you unlock with your fingerprint.
````

## Checks

Before returning the part, check every line below. Fix the part until each holds.

- [ ] The part opens with its own `**TL;DR**` of 2–3 sentences, and the report has no overall TL;DR.
- [ ] Finding ids run `F1…Fn` through the whole part, with no gap.
- [ ] Every Finding has at least 1 linked source or a `from brief` citation quoting or naming the pasted fact, and none is presented as fact without one.
- [ ] Every source shows its kind (`primary`, `practitioner` or `forum`) and its date (`YYYY-MM` or `YYYY`), listed primary first, then practitioner, then forum.
- [ ] Every source more than 36 months before the run date is marked `⚠ stale`, and on a fast-moving topic its Finding's confidence is lowered one step.
- [ ] Every Finding has a confidence label (`high`, `medium` or `low`) and a one-line reason.
- [ ] Every cited link was opened by the Link Checker and says what its Finding claims. No citation is made up.
- [ ] Every recommendation and decision line names by id every Finding it rests on, and each of those has ≥ 2 independent sources. Single-source Findings appear only as context.
- [ ] Every conflict between sources is shown as `⚖ Sources disagree`, with both sides, their sources and the stronger side with a reason.
- [ ] Sides that could both be right under different conditions are shown as camps with the camp block, not as a conflict.
- [ ] Every camp, way or direction explained in full starts with a drawing block of one of the four kinds, written as `## Drawing Block` says, and all of one disagreement use the same kind.
- [ ] When people could disagree about the part's topic, or you were unsure, one camp-hunter ran on the other model and saw only the claims. For a plain fact, none ran.
- [ ] No recommendation rests only on a company selling the thing it recommends.
- [ ] Every word a newcomer would not know is explained where it is first used.
- [ ] `No reliable source found` is used only after ≥ 3 differently worded searches plus 1 extended-mode search, and any reasoning beside it is labelled unsourced and `low`.
- [ ] Every point about this project that the brief has no facts for carries `⚠ The brief lacked the facts needed`, naming exactly what is missing.
- [ ] No prompt to a sub-agent and no web query holds ≥ 8 consecutive words of the brief's `Context:`.
- [ ] Each Output Type section follows its `conjure-<type>.md` → `Output Shape`, under `### <type>` or `### <type> (closest fit)`.
- [ ] Broad Findings used in a narrow part are cited as `Part <n>·F<k>`, and were not researched or link-checked again.
- [ ] The part ends with the ending its scope playbook gives, and cites the distinct sources it gives.
- [ ] The `Link Checker dropped <n> finding(s): <reasons>` line is the part's last line when Findings were dropped, and absent otherwise.
- [ ] For an agent caller, `## Assumptions` is the last section of the report.
- [ ] No project file was created, edited or deleted by you or your sub-agents.
