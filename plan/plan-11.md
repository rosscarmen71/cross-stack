
# Plan: Standard practice research with schools of thought

**id:** 11  ·  **Date:** 2026-12-03  ·  **Status:** discarded

**Depends-on Plans:** 18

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
Make `/cross-research`'s `standards` Output Type research **Standard Practice**: formal specs, de facto conventions and what practitioners commonly do, always sorted into **Schools of Thought** (camps). It works at three levels: a field, how a kind of thing is generally built (in between), and a specific decision. When the caller asks for it, it compares their plan or idea with Standard Practice. The work is a rewritten `conjure-standards.md`, a new output template `templates/standards.md`, and new triggers in `/cross-research`. Plan 18 runs first and owns everything the Output Types share.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** The user often has to decide what to build and wants to compare their idea with standard practice, or learn the standard practice while brainstorming. For many topics there isn't one standard practice but a few approaches in common use, so research must sort them into schools of thought rather than present one answer.
- **Why this result:** The tables are for a quick overview, and the text must explain everything as if the tables weren't there (step 1.3).
- **Why this approach:** The user agreed to give plan 18 the shared parts because it already covers the other Output Types, so this split needs the least rework. ADR 0016 records why a Camp Challenger looks for missed camps, and ADR 0020 why templates are separate files.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- A separate `research-standard-practice` skill, or a command the user types directly. Every call goes through `/cross-research`.
- Making other skills (such as `/grill-how` or `/cross-plan`) offer "want me to research the standard practice and compare it?". `/cross-research` is not ready yet.
- Everything plan 18 owns: `scope-broad.md`, `scope-narrow.md`, the other Output Types' playbooks and templates, the `Kind:` line, the Camp Challenger, the fine source tags, the word caps and the rule that every Output Type looks for camps.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- None.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
When `/cross-research` gets a request about standard practice, at any of the three levels and with or without a plan to compare, it returns a Markdown report that opens with the answer. The report always maps the Schools of Thought, giving each camp a status, a confidence and dated sources, and lists formal standards only when some exist. In compare mode it sets the user's plan against the standard, aspect by aspect, and leaves the decision to the user. Every table is followed by text that explains it fully. Consensus, split decisions and "no established practice" are each stated plainly.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
**Demos**
- `plan/plan-11/demos/01-sample-reports.slides.html` (+ `01-sample-reports.spec.md`). The report anatomy, five sample reports (field, in between, decision + compare, one school, nothing established) and a legend of statuses and verdicts. Made with the `slides` playbook.
- `plan/plan-11/demos/02-terminal-report.slides.html` (+ `02-terminal-report.spec.md`). The same five reports as they read in the terminal. Their raw Markdown is in `plan/plan-11/demos/02-terminal-report.samples/`. Made with the `slides` playbook.

**Rules**
1. **Range.** A `standards` report covers formal specs (MUST kept apart from SHOULD, in the standard's own words), de facto conventions and common practice.
   - A formal standard is `⚠ stale` only once a newer one replaces it, whatever its age. The shared stale rule in the scope playbooks carries this exception, so plan 18 has to add it.
2. **Three levels.** Each level gives its own result:
   - Field: a map of the camps, what they agree on and where they differ.
   - In between: the typical parts, and how each camp builds each part.
   - Decision: the options, the camp behind each one, and what that means for the caller's case.
3. **Section order.** The part opens with its shared `**TL;DR**` (2–3 sentences, answer first). In compare mode the TL;DR gives the verdicts on the plan. The `### standards` section then has, in this order:
   1. `Kind: <Kind> · Level: <field | in between | decision>`
   2. `#### Typical parts`: in-between level only, and only when there is an established practice.
   3. `#### Schools of thought`: always present.
   4. `#### Closest neighbouring practice`: only when nothing is established.
   5. `#### Formal standards`: only when some exist. It ends with today's `Covered?` line.
   6. `#### Your plan vs. standard`: compare mode only.
   7. `#### What would change this`
4. **One school.** When practitioners agree, the Kind is `CONSENSUS`, the heading reads `#### Schools of thought: One school, consensus`, and the report lists what was searched for a competing camp.
5. **Camps.** Each camp is headed `Camp A — <name>` and is a numbered Finding with: who holds it (named), when it holds, its Camp Status, its confidence with a reason, its sources, and the date of its newest source.
6. **Agreement and decision rule.** With 2 or more camps, Schools of thought ends with `Consensus across camps` and a `Decision rule` of the form `if <observable condition> → Camp <X>`, at least one per camp, each with a `Why:`.
7. **Prose for every table.** Every table is followed directly by text that explains it in full. With every table deleted, the report still states every fact the tables held. Each camp gets a paragraph of 3–6 sentences: what it does, why its champions hold it, when it holds, and what the other camps say against it.
8. **Compare mode.** One row per aspect of the plan: Aspect · Standard · Yours · Verdict · Why the standard does it.
   - The verdict is exactly one of `✓ aligned`, `✗ diverges`, `~ contested` or `○ not covered`, as in plan 18.
   - Every `aligned` cites a Finding.
   - Each `diverges` has a paragraph on what the standard does, why, and what the plan gains and risks.
   - When every row is aligned, the table is still shown.
9. **Split decisions.** At decision level, when the camps split, the shared ending `**What this means for your decision**` states the condition for each camp, then "For your case: …, because …". It never names an unconditional winner.
10. **Nothing established.** The TL;DR says "No established practice", the Kind is `THIN EVIDENCE` or `EMERGING`, the report lists what was searched, and the closest practice is labelled as a neighbour, not the standard.
11. **Plain Markdown.** The report reads fully in a terminal, with no HTML and no reliance on colour. A saved result holds the same Markdown.
12. **Routing.** In `/cross-research`, "compare with standard practice", "compare this with standard practice", "standard practice" and "what's standard for…" infer `standards`. Compare Mode is on only when the request asks to compare and the plan or idea is in `Request:` or `Context:`. A plan that is only passed along as background never turns it on. When the user asks to compare but gives no plan, they are asked for it before research starts. Another skill is asked nothing, and the missing plan is stated as an assumption. "Best practice" wording still infers `best-practices`, as plan 18 sets.
13. **Failure.** A report fails if it presents one camp as "the standard" when practitioners split, calls a fad or vendor marketing standard, makes a claim with no source, leaves out confidence or agreement, or, in compare mode, leaves out a verdict.

**Non-negotiables (`what`)**
N3, N8, N10 and N14 are not in this list: N3 (the Link Checker), N8 (identical shared rules) and N14 (the Camp Challenger line) are carried by plan 18, and N10 (other types keep 400 / 900) is replaced by plan 18's caps.
- **N1.** Every `standards` report has a `#### Schools of thought` section, even with one camp or none. **Verify by:** the report checker on every sample.
- **N2.** When practitioners split, no camp is presented as "the standard": the TL;DR names more than one camp. **Verify by:** the report checker, plus a text check on `conjure-standards.md`.
- **N4.** Deleting the tables loses nothing: every Finding id, status and verdict in a table also appears in the text after it. **Verify by:** the report checker, plus a Judge reading the samples cell by cell.
- **N7.** The report never judges whether a divergence is acceptable. `diverges` paragraphs contain none of "acceptable", "fine", "should change" or "wrong", and the table has no "What to do" column. **Verify by:** the report checker.
- **N12.** Camp Status follows these rules, and the first that fits wins. **Verify by:** the report checker on the sample sources.
  1. **Dominant:** ≥ 3 independent sources, ≥ 1 of them primary, and more than any other camp. Never when every source is vendor or forum.
  2. **Major school:** ≥ 2 independent sources that are neither vendor nor forum, and a named champion.
  3. **Emerging / hype:** newest source ≤ 24 months old, and either every source is vendor or forum, or no source reports production use.
  4. **Minority:** everything else.
- **N13.** Counts. **Verify by:** the report checker.
  - Camps: 2–5, or exactly 1 with Kind `CONSENSUS`, or none when nothing is established.
  - Typical parts: 3–8.
  - Decision level with a split: ≥ 2 options, each backed by a camp.
  - Compare mode: 1–8 aspect rows.
  - What would change this: ≥ 1 bullet.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
Measured against the code today. Plan 18 changes `SKILL.md` and the scope playbooks first, so re-read both before starting.
- `skills/cross-research/playbooks/conjure-standards.md` (40 lines) finds only formal and de facto standards. It searches standards bodies, then the dominant tools' docs, keeps MUST apart from SHOULD, and ends with "Covered?". It has no common practice, camps, Camp Status, levels, Compare Mode, or handling of consensus, splits and "no established practice".
- Its `## Output Shape` is inline. `skills/cross-research/playbooks/templates/standards.md` does not exist. Plan 18 creates the `templates/` folder and leaves this file to plan 11.
- `skills/cross-research/SKILL.md` step 3.4 infers `standards` only from "not sold on this", "is this how it's done" and "would I need …" (and from "get into the weeds" and "dig into"). It has none of the "standard practice" triggers and no way to mark a part as Compare Mode.
- `test/plan_5/test_task_2_conjure.py` pins the current `conjure-standards` Steps and Output Shape, so it needs updating.
- `test/plan_5/test_task_2_conjure.py` also forbids a conjure playbook from restating a shared rule of the scope playbooks (ADR 0009). The new `conjure-standards.md` must point to them instead.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- **No separate skill.** Every call goes through `/cross-research`. (from initial request; decided in step 1.1)
- **Split with plan 18 (agreed 2026-12-06).** Plan 18 runs first and owns the two scope playbooks and every shared rule. This plan owns everything about `standards`: `conjure-standards.md`, `templates/standards.md` and the layout of the section.
- **Camp-first search.** The one `standards` researcher follows these steps. (from initial request: perspective and adversarial researchers)
  1. List the candidate camps.
  2. Search each one.
  3. Search "A vs B" and "criticism of A".
  4. Search formal standards (standards bodies and official vendor specs first), then the dominant tools' docs for de facto conventions.

  The shared Camp Challenger (plan 18, ADR 0016) then looks for camps it missed.
- **Output template.** The layout goes in `skills/cross-research/playbooks/templates/standards.md`, with one filled-in example: the compare report from demo 02. `conjure-standards.md` → `## Output Shape` becomes a one-line pointer to it (ADR 0020). (from initial request)
- **Level.** `conjure-standards.md` step 1 sets the level from the question's wording: it names options or a choice → decision; it asks how a kind of thing is built or structured → in between; otherwise → field. Research Scope (narrow / broad) is unchanged.
- **Compare Mode.** `SKILL.md` step 3 marks a part `compare` in brief item 3 when the request asks to compare and the plan or idea is in `Request:` or `Context:`. The brief keeps exactly five items. The Research Agent builds the comparison after the Link Checker has run.
- **Verification without a live run.** Checks read the text of the playbook, the template and `SKILL.md`. A report checker runs on the five files in `02-terminal-report.samples/`: they must pass, and copies with one rule broken must fail. A live run is added only once the user says `/cross-research` is ready.
- **Old Checks.** A Verification Handler updates the plan 5 Checks that pin the old `standards` wording, and never deletes or weakens them (ADR 0005).
- **N5 (non-negotiable).** No Check or Evidence run calls `/cross-research` or starts `cross-research-chef` until the user says it is ready. **Verify by:** a Judge confirms that no Check starts either one.
- **N6 (non-negotiable).** Researchers never see the user's plan. The part's question may name the aspects to look into (such as "how many agents"), but never the plan's choices. **Verify by:** a text check on the Compare Mode step in `SKILL.md` and on `conjure-standards.md`.
- **N9 (non-negotiable).** No `conjure-*` playbook other than `conjure-standards.md` is edited. **Verify by:** a diff against the Baseline, taken after plan 18 is done.
- **N11 (non-negotiable).** The rest of `/cross-research` stays as plan 18 leaves it: the clarify gates, the five-item brief, the background run, saving and the Output Types. Only the `standards` triggers and the `compare` mark are added. **Verify by:** a text check, plus a diff against the same Baseline.
- **Glossary.** `GLOSSARY.md` holds Standard Practice, School of Thought, Camp Status, Compare Mode and Camp Challenger (written during planning).

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [scope] Typical trigger: the user is deciding what to build and wants to compare their idea with standard practice ("compare this with standard practice").
- [scope] Also used while brainstorming, to learn the standard practice for different things.
- [scope] Requests come at three levels: field-wide, how a specific kind of thing is generally built, and one specific decision.
- [scope] The user wants most research, not only this playbook, to look for schools of thought. Plan 18 carries that rule.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 11.1 | Route standard-practice requests | `plan/plan-11/task-1.md` | `skills/cross-research/SKILL.md` |  | no |
| 11.2 | Rewrite the standards playbook and add its template | `plan/plan-11/task-2.md` | `skills/cross-research/playbooks/conjure-standards.md`<br>`skills/cross-research/playbooks/templates/standards.md` | 11.1 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
