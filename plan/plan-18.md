
# Plan: Best-practices research with schools of thought

**id:** 18  ·  **Date:** 2026-12-03  ·  **Status:** discarded

>Note: all plans within a project must have a unique numeric `id`.

>Note: the `date` of the plan is the date that the plan was created by the user unless otherwise specified.

>Note: the status options are as follows:
* `writing in progress`: the plan is not completed being written, you are currently in the process of writing the plan or creating the demos and verification specifications.
* `draft`: the plan is done being written, but has not been approved to be acted upon yet.
* `approved`: the plan has been approved and may be acted upon.
* `in progress`: one or more agents (or a person) are currently working to fulfill the plan. 
* `paused`: the plan was previously `in progress`, however, progress has been put on hold for the time being. The plan has had some work towards it, but is not complete and is not currently being worked on.
* `done`: the plan has been fully executed and approved by the user as being completed, meaning that all of the requirements have successfully been met.
* `discarded`: the plan is no longer wanted. All progress towards the plan, user or agent wise should be halted and not resumed.

## Goal
Rewrite `/cross-research`'s best-practices research so that it serves five situations: S1 compare my plan with best practice, S2 choose between options, S3 how X is generally built, S4 field-wide grounding, and S5 brainstorming. The situations span three levels: field-wide, in between, and a specific decision. It always reports schools of thought (camps), or says CONSENSUS or EMERGING when there are none. Six Output Types (answer, options, best-practices, principles, explanation and examples) also get their own output template (plan 11 writes the one for `standards`, and `prototypes` leaves research under ADR 0010), and a shared schools-of-thought rule in the scope playbooks makes every Output Type look for camps.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** The user often has to decide what to build and wants to compare what they plan with what is normal practice; while brainstorming, they also want to know what is normal. For many topics there is no single best practice, only a few approaches in common use, so the research must show the schools of thought instead of one flat answer.
- **Why this result:** Each camp needs a text explanation (how it works, and the case for it) because the glanceable fields alone don't explain why a camp thinks what it does.
- **Why this approach:** The user accepted every recommendation in step 3.1 without adding reasons of their own. The reasons on record are in ADRs 0017 and 0020.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- The "want me to research best practices first, then compare?" offer when the user says "compare this with best practice". It belongs to `/cross-mode`'s compare playbook (`skills/cross-mode/playbooks/compare.md`), which plan 13 is likely to own.
- `prototypes`: no template, and `conjure-prototypes.md` is not touched. ADR 0010 and plan 4 remove it from research.
- The standard-practices / `standards` research method, owned by plan 11. That includes `conjure-standards.md`, `templates/standards.md` and the layout of a `standards` section. This plan reaches `standards` only through the shared scope rules.
- A separate `research-best-practices` skill. Every call goes through `/cross-research`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Never run `/cross-research` or start `cross-research-chef`, in a Check, a demo or an Evidence run, until the user says it is ready.
- Never create, change or delete `skills/cross-research/playbooks/conjure-prototypes.md`.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`/cross-research` returns best-practices research that is organised by schools of thought, for all five situations (S1 compare my plan, S2 choose between, S3 how X is generally built, S4 field-wide, S5 brainstorm). Each result opens with a Kind label (SCHOOLS OF THOUGHT, CONSENSUS, EMERGING, THIN EVIDENCE, or FIELD for a field-wide result split into areas). Outside field-wide results, each camp gives glanceable fields followed by a plain-text explanation, and the result ends with what the camps agree on and a decision rule. S1 adds a gap table against the user's plan, and S2 adds a recommendation. Six Output Types write from their own output template, plan 11 adds the one for `standards`, and every one of them looks for camps through a shared rule in the scope playbooks.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
**Demos**
- `plan/plan-18/demos/01-results-gallery.html` + `01-results-gallery.spec.md`: what a best-practices result looks like for S1–S5 and for the CONSENSUS, EMERGING and thin-evidence edge cases. Each camp has fields plus "How it works" and "The case for it". Made with the `interactive-prototype` playbook.
- `plan/plan-18/demos/02-output-templates.slides.html` + `02-output-templates.spec.md`: the output template for each of the 6 Output Types this plan covers and the shared schools-of-thought block, with what is new highlighted. Made with the `slides` playbook.
- The Task demos: `plan/plan-18/task-1-demos/01-kind-tree.html`, `task-2-demos/01-sample-reports.html`, `task-3-demos/01-sample-reports.html` and `task-4-demos/01-situation-tree.html`, each with its spec. Each one is described in its Sub-plan. Where a global demo's layout and a sample report differ, the sample report wins.

**How it is checked:** without running `/cross-research`, which the user has said is not ready. Checks read the text of the playbooks, templates, `SKILL.md` and the agent definition. A report checker runs on fixed sample reports in Markdown, one per example request in the two spec files: the good samples must pass, and copies with one rule broken must fail. A live run is added only once the user says `/cross-research` is ready.

**Rules and specs**
1. A `/cross-research` run with the `best-practices` Output Type returns a `### best-practices` section whose first line is `Kind:` with exactly one of SCHOOLS OF THOUGHT (n camps), CONSENSUS, EMERGING, THIN EVIDENCE, or FIELD (n areas: …) in S4 only, plus the level (field, in between, decision).
2. When Kind is SCHOOLS OF THOUGHT, every camp has: Who (named), Premise, Wins when, Costs, Observed at, Date, Confidence, then "How it works" and "The case for it", each 2–4 sentences. The fields come first and the text comes right under them.
3. A best-practices result with camps, other than S4, has "Consensus across camps" and a "Decision rule" (if <condition> → <camp>), each with a Why of 1–3 sentences.
4. S1 (compare my plan) adds a "Your plan vs. practice" table: Your choice · Closest camp · Verdict · Why (sources) · What to do. Verdict is one of aligned / diverges / contested / not covered. Every "aligned" cites a Finding, and "not covered" is never worded as wrong.
5. S2 (choose between) ends with "Recommendation for your case" naming one option, with a Why of 2–4 sentences and a confidence.
6. S4 (field-wide) splits the field into areas. Each area has its own Kind, Who, Observed at, Date, Confidence and a Why. In an area with camps, each camp is one line (the full camp blocks of items 2 and 21 do not apply), and the area ends with a Decision rule and its Why.
7. A result fails if:
   - it names one best practice where named practitioners disagree;
   - in S1, it calls a choice aligned without a cited source;
   - a forum post, listicle, SEO page or vendor post is the only support for a practice;
   - a practice or camp has no Date or no "Observed at";
   - thin evidence is not labelled as such.
8. Edge cases:
   - When named practitioners agree, the Kind is CONSENSUS, with one practice and no invented camps.
   - Kind is EMERGING, with low confidence, when an approach's reliable sources are all 24 months old or newer and fewer than 2 independent sources report real use.
   - When only forum-kind sources are found, the Kind is THIN EVIDENCE, stated plainly, with low confidence.
   - In S1, a choice that no camp covers is marked "not covered".
9. Each of 6 Output Types (answer, options, best-practices, principles, explanation, examples) has its own output template file at `skills/cross-research/playbooks/templates/<type>.md`. Its conjure playbook's `## Output Shape` points to it, and the brief lists it for every type that runs. Every section opens with a `Kind:` line and shows camps the way demo 02 shows for its type.
10. Every item a reader must judge (a camp, option, principle, explanation or case) carries 2–4 sentences of explanation text, as its template names it. Camp headings are `Camp A — <name>` in every template.
11. `scope-broad.md` and `scope-narrow.md` carry one shared rule: every Output Type looks for schools of thought and sets the Kind line.
12. The existing Finding format (`F<n>`), confidence labels (`high / medium / low`, with their existing rules, except the stale rule for formal standards in item 28) and source kinds (`primary / practitioner / forum`) are kept, not replaced.
13. This plan does not create, change or delete `conjure-prototypes.md` or a `prototypes` template. Removing `prototypes` from research belongs to plan 4 (ADR 0010).
14. An agent caller is still asked nothing, and a human caller is still asked only before the Research Agent starts.
15. No skill named `research-best-practices` exists. **Verify by:** no `skills/research-best-practices/` folder.

**Non-negotiables (`what`, step 3.2)**
16. A result never names one winner when named practitioners disagree. It shows camps and a decision rule. **Verify by:** the S3 sample report has ≥ 2 camps and no single "best".
17. In S1, every `aligned` verdict cites a Finding id. **Verify by:** every gap row marked aligned has an `F<n>`.
18. A forum post, listicle, SEO page or vendor marketing page is never the only support for a practice. **Verify by:** each camp or practice cites ≥ 1 primary or practitioner source.
19. Every camp and practice has a `Date` and an `Observed at`. **Verify by:** both fields are present on every camp.
20. Thin evidence is always labelled. **Verify by:** the Terraform sample report has `Kind: THIN EVIDENCE` with confidence low.
21. Every judged item has explanation text of 2–4 sentences per part, and every `How it works` contains at least one concrete example (a number, a named tool or a command). **Verify by:** a sentence count per part, and an example present.
22. Exact strings, as in `01-results-gallery.spec.md` → Rules:
   - the Kind values `SCHOOLS OF THOUGHT (<n> camps)`, `CONSENSUS`, `EMERGING`, `THIN EVIDENCE`, and `FIELD (<n> areas: …)` for S4 only;
   - `Camp A — <name>` headings in every template;
   - the camp field names and their order;
   - `Consensus across camps` and `Decision rule`, each with `Why:`;
   - the S1 table columns and the four verdicts;
   - `Recommendation for your case`.
   **Verify by:** an exact string match on each sample report.
23. 2–5 camps. Beyond 5, the smallest merge into a final `Other approaches` camp. **Verify by:** the camp count in each sample report.
24. A decision rule is written as `if <observable condition> → Camp <X>`, with at least one per camp. Each condition points to exactly one camp, and none is "if it fits your needs". **Verify by:** reading each rule line.
25. S2's recommendation names exactly one option, or says the evidence is too thin and names the one fact that would decide it. **Verify by:** the S2 sample report.
26. The output is plain Markdown that reads correctly in a terminal: no HTML, and no colour needed. **Verify by:** no `<` tags in the output, and every label is present as text.
27. Today's behavior is kept:
   - an agent caller is asked nothing;
   - a human caller is asked only before research starts;
   - research writes no project file;
   - pasted context never goes into a web query;
   - the Link Checker runs;
   - `F<n>`, `high / medium / low` and `primary / practitioner / forum` stay.
   **Verify by:** the existing plan_5 Checks pass after the Verification Handler updates them.

**Added 2026-12-06, from plan 11**
28. A formal standard is `⚠ stale` only once a newer one replaces it, whatever its age. Every other source keeps the 36-month rule. **Verify by:** a text check that steps 8 and 9 and the Checks of both scope playbooks say this, worded the same.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
**`skills/cross-research/playbooks/conjure-best-practices.md`**
- Its Output Shape is a flat list of 3–7 practices with Who / Why / Trade-off, ending with "Common vs. contested". It has no Kind line, no camps, no How it works / The case for it text, no consensus or decision rule with a Why, no S1 gap table, no S2 recommendation and no S4 areas, and none of the CONSENSUS / EMERGING / THIN EVIDENCE edge cases.
- Its Steps search docs, blogs and talks first and use forums only to confirm. There is no named source hierarchy that demotes listicles, SEO pages or vendor posts, no researcher per camp, no blind-first step for S1, and no stop on saturation.

**Output templates**
- No output template file exists for any Output Type. Each type's shape is written inline in its `conjure-<type>.md` under `## Output Shape`.
- `conjure-prototypes.md` is empty (0 bytes). Plan 4 (paused) deletes it under ADR 0010, and this plan leaves it alone.

**`skills/cross-research/playbooks/scope-broad.md` and `scope-narrow.md`**
- `scope-broad` already ends each part with `**Map of the field**` and a `Camps:` line. `scope-narrow` never asks for camps, and neither file has a `Kind:` line rule.
- Plan 11 needed shared rules in these two files too. Resolved 2026-12-06: this plan makes every shared change, and plan 11 runs after it.
- ⚠ Word caps: each Output Type section is capped at ≤ 400 words in a narrow part and ≤ 900 in a broad part (tables left out). A 3-camp best-practices section with 2 × 2–4 sentences per camp, plus consensus and decision rule each with a Why, is about 550–700 words, which is over the narrow cap.
- ⚠ Conflicts vs. camps: step 8, outcome 4 ("⚖ Sources disagree") always names the stronger side. That clashes with "never name one winner when named practitioners disagree", unless a factual conflict is told apart from a school of thought.
- A narrow part cites 3–6 distinct sources. One steelman researcher per camp with 3 camps leaves 1–2 sources per camp.

**`skills/cross-research/SKILL.md`**
- Step 3 infers `best-practices` only from "get into the weeds" or "dig into". Phrases for S1–S5 ("compare this with best practice", "best practice for …", "how is X usually built", "what do people usually do", "X or Y?") infer nothing or infer other types.
- The brief has no field for the situation (S1–S5) or the level. S1's plan can only arrive as free text in `Context:`.

**Verification Layer and docs**
- `test/plan_5/test_task_2_conjure.py` asserts today's Output Shape phrases for each conjure playbook, including best-practices' "Common vs. contested". `test/plan_5/test_task_1_scope.py` asserts the scope endings and the 400/900 word caps. Both will fail on the new shapes and need updating by a Verification Handler.
- `test/plan_1/test_plan_level.py` and `test/plan_5/test_plan_level.py` guard `conjure-prototypes.md` as byte-identical and empty. That is consistent with this plan, which leaves it alone.
- `GLOSSARY.md` has no entries for Kind, school of thought / camp, or output template.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- **No `research-best-practices` skill.** Every call goes through `/cross-research`. (from initial request; decided in 3.1)
- **Split with plan 11 (agreed 2026-12-06).** This plan owns `scope-broad.md` and `scope-narrow.md` and runs first. Plan 11 depends on plan 18 (ADR 0012) and owns everything about `standards`: `conjure-standards.md`, `templates/standards.md` and its layout, to which it adds the `Kind:` line. The shared scope rules plan 11 had decided are carried out here: the Camp Challenger with its report line, the fine source tag with the `vendor` flag, and "look for camps and say whether any were found". Every shared rule is worded the same in both scope playbooks (ADR 0009).
- **Conflict vs. camps (ADR 0017).** Step 8 of both scope playbooks gets a new outcome, "Camps", beside "Conflict":
  - Conflict: sources disagree on a fact, and the stronger side is named, as today.
  - Camps: sources disagree on an approach that wins under different conditions. No winner is named; the disagreement goes into camp blocks and a decision rule.
  - The test is "Could both sides be right under different conditions?"
- **Word caps:** each Output Type section is ≤ 700 words in a narrow part and ≤ 1,200 in a broad part, tables left out. This replaces 400 and 900, and applies to every Output Type.
- **Source count:** a narrow part whose Kind is SCHOOLS OF THOUGHT cites at least 2 independent sources per camp, and at most 10 in total. Otherwise a narrow part cites 3–6 distinct sources, as today, and a broad part 8–15.
- **Finding camps, with no debate:**
  1. `best-practices` only: a mapping researcher finds the camps, or finds that there are none. Then one steelman researcher per camp runs in parallel and finds that camp's best sources and the case for it. No researcher sees another's work.
  2. Every other Output Type keeps its one researcher, which also looks for camps and says whether any were found.
  3. Every part, of every Output Type: one Camp Challenger (ADR 0016) runs after the researchers and before the Link Checker. It is a fresh sub-agent on a different model from the Research Agent's (Sonnet when that is Opus, Opus otherwise). It sees only the claims, never the brief, and looks for missed camps and counter-evidence.
  4. The Link Checker runs as today, and covers the Challenger's Findings too. The Research Agent then sets the `Kind:` line.
  - Every part ends with a Camp Challenger line, before the Link Checker line: `_Camp Challenger added <n> camp(s) (<ids>) · found <n> counter-claim(s)_` or `_Camp Challenger found no missed camp_`. (from initial request: perspective and adversarial researchers)
- **Source tags.** Every source keeps its band and adds a fine tag in brackets, e.g. `· primary (paper) · 2025-03`. A vendor writing about its own product also carries `· vendor`.
- **Stale standards.** In steps 8 and 9 and the Checks of both scope playbooks, a formal standard is `⚠ stale` only once a newer one replaces it, whatever its age. Every other source keeps the 36-month rule. Plan 11 relies on this.
- **Blind-first for S1.** The mapping and steelman researchers never receive the user's plan. Only the Research Agent sees it, through `Context:`, and it builds the gap table after the Link Checker.
- **Saturation.** The mapping researcher stops when one more round of searches finds no new camp, after at least 2 rounds, within the source caps above.
- **Source hierarchy (in `conjure-best-practices.md` Steps).** It maps onto the existing kinds: primary > practitioner > forum. Listicles, SEO pages and vendor marketing count as forum level, and are never a practice's only support. A vendor's docs about its own product stay primary, tagged `vendor`. (from initial request)
- **Situations in `SKILL.md` step 3.** These phrases infer `best-practices`:
  - "compare … with best practice" → S1
  - "X or Y", "which should I" → S2, which also adds `options`
  - "how is X usually / generally built" → S3
  - "best practices for / in …" → S4 when the part is broad (a whole field), S3 when it is narrow (one specific problem)
  - "what do people usually do", "brainstorming" → S5
  - Each part in brief item 3 carries `situation: S<n>` next to its Research Scope, and the brief keeps exactly five items.
- **Output Templates (ADR 0020).** This plan writes 6 files at `skills/cross-research/playbooks/templates/<type>.md`: answer, options, best-practices, principles, explanation and examples, each laid out as demo 02 shows. Plan 11 writes the seventh, `templates/standards.md`; until then `conjure-standards.md` keeps its inline `## Output Shape`. Each of the 6 `conjure-<type>.md` → `## Output Shape` becomes a one-line pointer to its template, and its search method stays. `SKILL.md` step 5 lists, in brief item 5, the template of each type that runs and has one. The researcher prompt in both scope playbooks pastes the template after the text of `conjure-<type>.md`, because the `## Output Shape` it is told to follow is now only a pointer.
- **Adapt existing text minimally.** Change only the lines of the conjure playbooks, the scope playbooks and `SKILL.md` that conflict with this plan or that it needs. Rewrite `conjure-best-practices.md`'s Steps and Output Shape, which this plan replaces.
- **Old Checks.** The `test/plan_5` Checks that assert today's shapes ("Common vs. contested", the 400/900 caps, the Output Shape phrases) are updated by a Verification Handler to match the new templates, and never deleted or weakened (ADR 0005).
- **Non-negotiable: blind-first.** No researcher prompt contains the user's S1 plan. **Verify by:** a text check that the researcher prompt templates have no slot for the plan or `Context:`, and that the gap table is built after the Link Checker.
- **Non-negotiable: run cost.** A best-practices part runs at most 8 agents: 1 mapping researcher, 5 steelman researchers (one per camp, following the 2–5 camp limit), 1 Camp Challenger and 1 Link Checker. The one exception is the existing top-up for a part with too few sources (scope step 14), which adds 1 researcher and 1 fresh Link Checker, so never more than 10. There is no time limit. **Verify by:** a text check that the playbooks state these limits.
- **Non-negotiable: `conjure-prototypes.md` is not touched.** **Verify by:** the existing byte-identical guard Checks in plan_1 and plan_5.
- **Non-negotiable: old Checks are updated, never deleted or weakened.** **Verify by:** the Verification Handler's diff, which removes no assertion without replacing it with one at least as strict.
- **No live run (the user's standing rule).** No Check, demo or Evidence run calls `/cross-research` or starts `cross-research-chef` until the user says it is ready. **Verify by:** no Check in the Verification Layer starts either one.
- **Glossary.** `GLOSSARY.md` gains Kind, School of Thought, Output Template and Situation (written during planning).

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [scope] This plan adapts the user's earlier prompt for rewriting the standard-practices playbook (now plan 11, a separate plan), retargeted to the best-practices playbook (`skills/cross-research/playbooks/conjure-best-practices.md`).
- [triggers] A common situation: the user is deciding what to build and wants to compare their plan with best practice ("compare this with best practice"), and the agent may offer to research the best practices first and then compare.
- [triggers] Another situation: while brainstorming, the user wants to know the best practices for things.
- [scope-levels] Requests can be at three levels: field-wide, a specific decision (choosing between things), or in between ("how is this generally built for a specific kind of thing").
- [scope] Schools of thought go beyond this playbook: a shared schools-of-thought rule goes into the scope playbooks (`scope-broad.md`, `scope-narrow.md`) so every Output Type looks for camps.
- [scope] The user wants an output template for every Output Type, not only best-practices. Plan 11 writes the one for `standards`.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 18.1 | Shared schools-of-thought rule | `plan/plan-18/task-1.md` | skills/cross-research/playbooks/scope-broad.md<br>skills/cross-research/playbooks/scope-narrow.md |  | no |
| 18.2 | Templates for five Output Types | `plan/plan-18/task-2.md` | skills/cross-research/playbooks/templates/answer.md<br>skills/cross-research/playbooks/templates/options.md<br>skills/cross-research/playbooks/templates/principles.md<br>skills/cross-research/playbooks/templates/explanation.md<br>skills/cross-research/playbooks/templates/examples.md<br>skills/cross-research/playbooks/conjure-answer.md<br>skills/cross-research/playbooks/conjure-options.md<br>skills/cross-research/playbooks/conjure-principles.md<br>skills/cross-research/playbooks/conjure-explanation.md<br>skills/cross-research/playbooks/conjure-examples.md | 18.1 | yes |
| 18.3 | Best-practices rewrite | `plan/plan-18/task-3.md` | skills/cross-research/playbooks/templates/best-practices.md<br>skills/cross-research/playbooks/conjure-best-practices.md | 18.1 | yes |
| 18.4 | Skill and agent wiring | `plan/plan-18/task-4.md` | skills/cross-research/SKILL.md<br>agents/cross-research-chef/AGENT.md | 18.2, 18.3 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
