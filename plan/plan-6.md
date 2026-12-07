
# Plan: Cross-plan v2: delta, research, architecture, plan dependencies

**id:** 6  ·  **Date:** 2026-12-02  ·  **Status:** discarded

**depends-on plans:** 4, 5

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
Improve `/cross-plan`, the grill skills and `/cross-execute` so that:
1. cross-plan calls `/grill-what-with-docs` and `/grill-how-with-docs` instead of `/grill-what` and `/grill-how` (name swap only);
2. the `current delta` guides `/grill-how` without dictating it, and grill-how cannot end until every gap is addressed by at least one decision;
3. `/cross-prototype` is offered at the start of step 3 and inside grill-how;
4. research runs through `/cross-research`, on the user's yes, also whenever a recommendation has nothing behind it;
5. options at 6 moments pass an adversarial best-option filter, so 3–4 options (never more than 5) are shown, with one "also considered" line; 🟡 what makes an option "best" is the agent's call, as long as it considers fit with the user, distinctness, surviving attack, architecture fit and feasibility;
6. the 5 grill skills split too-broad questions, research and re-ask when "not sure" means missing background, and chase the user's own vague terms;
7. a deep-modules principle (Matt Pocock's definitions) shapes every foundation-change decision at 4 named moments;
8. step 1.2's demo menu is proven to run;
9. plans record which unfinished plans they depend on, and `/cross-execute` queues a blocked plan instead of running it.

This plan runs after plans 1–5.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** The delta's differences already show what `how` needs to fill in. There are endless possible options, and only the best and most relevant ones should reach the user. Deep modules with tests at the seams are the architecture to keep the codebase in for good. The user should not have to keep asking for broad questions to be broken down or for vague terms to be chased. A plan must not run before the plans it builds on are done.
- **Why this result:** A refused plan must leave no trace, because a half-started run would leave a mess for the real run later.
- **Why this approach:** The rules for splitting questions and chasing vague terms live in the principles, with a reminder bullet in each grill skill, because the vague-term rule already existed and never fired. Other approach reasons are in ADRs 0011 and 0012.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Changing how step 2 creates the delta (no review step, no per-item table).
- Adapting Matt Pocock's `improve-codebase-architecture` and writing the `codebase-design` vocabulary (later plan).
- A design philosophy section in `/cross-design` (later plan).
- Verification at the seams (later plan).
- Creating and maintaining the verify skill with `/create-verification-skill` and `/maintain-verification-skill`; that belongs to `/cross-verification` (later plan).
- Any wait-time limit on adversarial passes.
- A "you may get stuck on" warning line in grill questions.
- Tags marking options as deepening or shallowing.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Task 6.7: may run `docs/images/build.py`, but only `plan-status.svg`, `principle-deep-modules.svg`, `principle-clarify-first.svg` and `principle-get-specific.svg` may end up changed; any other SVG that changes is put back.
- Task 6.6: stop and ask before editing a plan whose status is `in progress`.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`/cross-plan` calls only the `-with-docs` grill skills; step 3.1 is guided by the delta's gaps and cannot end until each gap has a decision; `/cross-prototype` and `/cross-research` are offered at the right moments and run only on the user's yes; every option set at the 6 named moments is adversarially filtered down to 3–4 options plus one "also considered" line; the 5 grill skills split too-broad questions, re-ask after research when background is missing, and chase vague terms; a deep-modules principle shapes foundation-change decisions at 4 named moments; step 1.2's demo menu is shown before any demo is built; and plans record `depends on plans`, with `/cross-execute` queuing a blocked plan instead of running it.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
**Demos** (all in `plan/plan-6/demos/`, each with a `.spec.md` beside it):
- `01-step3-flow.html`: decision tree of step 3.1: the delta's gaps become a checklist, `/cross-prototype` is offered for a big how choice, and 3.1 cannot end while a gap has no decision. Playbook: `decision-tree`.
- `02-option-building.html`: decision tree of how one question's options are built: a deep option on a foundation change, the adversarial filter, and research offered (or "marked as a guess") when the recommendation has no evidence. Playbook: `decision-tree`.
- `03-answer-handling.html`: decision tree of how the 5 grill skills handle each kind of answer: clear, "not sure" from missing background, too broad, vague term, "ok". Playbook: `decision-tree`.
- `04-blocked-plan.html`: decision tree of `/cross-execute` on a plan whose dependencies are unfinished or whose files a running plan touches: refuse, name the blocker, `queued`, ask later. Playbook: `decision-tree`.
- `05-before-after.slides.html`: 10-slide before/after deck of every change, with what is done in plan 6 vs later. Playbook: `slides`.

**Rules:**
1. **Swap.** `skills/cross-plan/SKILL.md` contains no call to `/grill-what` or `/grill-how` without `-with-docs`. Steps 1.1, 1.2, 1.3, 3.1, 4.4 and 6.1 name `/grill-what-with-docs`, and steps 4.4, 5.2 and 6.1 name `/grill-how-with-docs`. Only the names change on those lines.
2. **Delta guides grill-how.** In a run of step 3.1 on a plan whose delta has N gaps, the opening questions name gaps, and 3.1 does not end until each of the N gaps has at least one recorded decision addressing it. On a plan that starts from scratch, the opening questions are broad shape questions, not one per sub-gap. Example: plan 5's 5-gap delta.
3. **Prototypes.** At the start of step 3, when a big how choice could be settled by running code, the user is asked whether to run `/cross-prototype`. Inside grill-how, a prototype is offered when a question's options are hard to judge on paper. Nothing is built without the user's yes. On a foundation change, one prototype is the deep way.
4. **Research.** The research rule in cross-plan names `/cross-research`, and no text says research is a plain `general-purpose` web agent. When a recommendation has no evidence, the user is asked "want me to research this first?" before seeing it. On no, the recommendation is shown marked as a guess. Research never runs without a yes.
5. **Best-option filter.** At the demo menu (1.2), new demo ideas (1.3), grill-what questions with 3+ options, grill-how options, prototype approaches and the Task breakdown (4.1), the user sees 3–4 options (never more than 5) and exactly one "also considered: X (why dropped)" line. No "you may get stuck on" line appears. 🟡 Which options are "best" is the agent's call, as long as it considers fit with the user, distinctness, surviving attack, deep-modules fit and feasibility.
6. **Grill skills.** In each of `grill-what`, `grill-how`, `grill-what-with-docs`, `grill-how-with-docs` and `grill-non-negotiables`:
   - a too-broad or vague answer makes the next round split the question into 2–4 smaller ones, without the user asking;
   - "not sure" caused by missing background leads to research or an explanation, then the same question again;
   - every vague term the user uses gets a follow-up asking what it means concretely.
7. **Deep modules.**
   - A new principle skill holds Matt Pocock's definitions: deep module, shallow module, the deletion test, seam, testing at the seams.
   - It defines a foundation change as adding a module others call, changing what a module exposes, or moving behavior between modules.
   - It counts skills, playbooks and principles as modules.
   - Cross-plan names it at step 3.1, at the best-option filter, at step 4.1 (Task boundaries follow module seams where possible) and at the prototype offer.
   - It does not apply to step 2.
   - When depth clashes with the user's experience, experience wins and nothing is recorded.
   - Options carry no deepens/shallows tags; a recommendation's reason mentions depth only when depth decided it.
8. **Step 1.2 menu.** In a run, before any demo file is created, the user sees at least 3 demo ideas, each with its playbook, and which one is built first. Every idea the user picks is built. If a run skips the menu, step 1.2's wording is changed so it cannot be skipped.
9. **Plan dependencies.**
   - The plan template has a `depends on plans` field and a `queued` status.
   - In step 4, cross-plan scans every plan not `done` or `discarded` and proposes the list: plans whose output this plan uses, plans changing the same files, or plans the user names. The user confirms it.
   - `/cross-execute` on a plan whose dependencies are not all `done`, or whose files a running (`in progress`) plan also touches, does not start it. It names the blocking plan and sets the status to `queued`.
   - When the blocker's run finishes, it asks whether to start the queued plan, and only a yes starts it.
   - A discarded blocker leaves the plan `queued`, and the user is asked whether to remove the dependency and start, or keep waiting.
   - Every plan not `done` (plans 3, 4 and 5) has `depends on plans` filled in.
10. **Plan View.** The Plan View shows a plan's `depends on plans` and a `queued` status the way it shows the other header fields and statuses.

**Non-negotiables (what):**
- **NN · Only on a yes.** Research, `/cross-prototype` and starting a `queued` plan never happen without the user's explicit yes. **Verify by:** demos 02, 03 and 04, and the wording of each changed skill.
- **NN · At most 5 options.** No filter moment shows more than 5 options. **Verify by:** demo 02 spec, and a `/best-options` run returns 5 or fewer.
- **NN · Every Gap decided.** Step 3.1 cannot end while any Gap has no `(gap N)`-tagged `how` decision. **Verify by:** demo 01, and a 3.1 run on a plan with an untagged Gap goes back to grill-how.
- **NN · Unblocked plans unchanged.** A plan with every dependency `done` and no overlap with an `in progress` plan runs through `/cross-execute` exactly as today. **Verify by:** demo 04 path "runs as today", and the existing cross-execute Checks still pass.
- **NN · Experience over depth.** When depth clashes with the user's experience, experience wins. **Verify by:** `principle-deep-modules` says so.
- **NN · A refusal leaves no trace.** A refused plan's only change is its status becoming `queued`: no branch, no queue file, no other file touched. **Verify by:** after a refusal, `git status` and `git branch` show only the plan file's status line changed.
- **NN · Docs match the skills.** `/best-options` is in `docs/skill-catalogue.md`, `depends-on plans` in `docs/plan-files.md`, `queued` in `docs/images/plan-status.svg` (rebuilt with `build.py`), and `principle-deep-modules` has a row in `docs/principles.md`. **Verify by:** each file contains the named entry, and the rebuilt SVG shows `queued`.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Gap 1 · Swap.** `skills/cross-plan/SKILL.md` calls plain `/grill-what` at lines 86, 87, 101, 122, 189, 276 and 367, and plain `/grill-how` at lines 276 (4.4), 327 (5.2) and 367 (6.1). Line 35 (output tree comment) also names `/grill-what`. Only step 3.1 already uses `/grill-how-with-docs`.
- **Gap 2 · Delta does not guide grill-how.** Step 3.1 (lines 182–189) passes the delta to `/grill-how-with-docs` as input only. Nothing makes the opening questions start from the gaps, and nothing stops 3.1 while a gap has no decision. `grill-how-with-docs/SKILL.md` never mentions the delta.
- **Gap 3 · Prototypes.** Cross-plan never mentions `/cross-prototype`. **Plan 4 (status `approved`, not done) already adds the offer inside `/grill-how`**: one new Non-Negotiable bullet, with `grill-how-with-docs` reaching it through `/grill-how`. So plan 6 only adds the offer at the start of cross-plan's step 3, plus the deep-way rule for foundation changes.
- **Gap 4 · Research.** Cross-plan line 25 says "Until `/cross-research` exists, research is a `general-purpose` sub-agent doing web research." Nothing offers research when a recommendation has no evidence. `/cross-research` depends on plan 5 (status `in progress`) for its playbooks.
- **Gap 5 · Best-option filter.** No skill filters options adversarially. `/arena` ("spawn N candidates, pick a base, graft") and `/interrogate` ("only findings proven by a run survive", built for code changes) exist in `skills/`. `/arena` has `disable-model-invocation: true`, so an agent cannot call it with the Skill tool and must read its file instead, as with principles. Neither is shaped for filtering the options of a question. The 6 moments (1.2 menu, 1.3 new ideas, grill-what, grill-how, prototype approaches, 4.1) have no option count or "also considered" line.
- **Gap 6 · Grill skills.** None of the 5 grill skills says to split a too-broad question into 2–4 smaller ones, to re-ask the same question after research when background is missing, or to chase the user's own vague terms. `grill-what-with-docs` and `grill-how-with-docs` have no unsure/vague handling at all.
- **Gap 7 · Deep modules.** No principle covers deep modules or seams. The closest, `principle-foundational-thinking` (data structures first) and `principle-boundary-discipline` (guards at system boundaries), are different ideas. Matt Pocock's definitions live only in `skills/third-party/matt_pocock/improve-codebase-architecture/`, and his `codebase-design` vocabulary skill is missing. A new principle also needs a row in `docs/principles.md`, the principle index.
- **Gap 8 · Step 1.2.** The menu wording exists (added in commit 16e1f63) and ran correctly in plan 6's own step 1.2. No change is needed unless a later run skips it.
- **Gap 9 · Plan dependencies.** `templates/plan.md` has no `depends on plans` field, and its status list has no `queued`. Cross-plan's step 4 never looks at other plans. `/cross-execute` (steps 1–2) runs any plan it is given, with no check of other plans' statuses or overlapping files, and its wrap-up never offers to start a waiting plan. Current statuses: plans 1–2 `done`, 3–4 `approved`, 5 `in progress`; none has the field.
- **Gap 10 · Plan View.** `plan-view.html` renders the plan's Markdown as is, so a `queued` status and a `depends on plans` entry in the header line show with no code change. This is to be confirmed by driving it.
- **Verification Layer conflicts.** Old guard Checks pin the files plan 6 changes and will fail:
  - `test/plan_1/test_plan_level.py` `test_guard_cross_plan_and_the_grill_skills_unchanged` (cross-plan, grill-what, grill-how, grill-non-negotiables);
  - `test/plan_2/test_plan_level.py`: `test_guard_grill_how_files_gain_only_principles_lines`, `test_research_stand_in_is_a_web_research_sub_agent` (requires the "web-research sub-agent until `/cross-research` exists" text) and `test_guard_no_step_checklist_or_hook_machinery_added` (flags any added line containing "checklist", "to-do" or "hook");
  - `test/plan_2/test_task_4_cross_plan.py`: `test_guard_step_numbering_kept_and_lines_only_added` (the swap changes lines), `test_guard_no_todo_checklist_or_hook_text_added` and `test_guard_section_4_gains_only_principles_lines`.
  
  Plan 4 narrows some of these guards first (its N11). Plan 6 needs them narrowed again by a Verification Handler, never removed.
- **Sequencing.** Plan 6 uses `/cross-prototype` (plan 4) and `/cross-research`'s playbooks (plan 5). Plans 3 and 4 also touch `skills/cross-plan/` (plan 3: playbooks and templates). Plan 4 touches `skills/grill-how/SKILL.md`.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- Swap the 9 `/grill-what` and `/grill-how` call sites in `skills/cross-plan/SKILL.md`, and the line-35 comment, to `/grill-what-with-docs` and `/grill-how-with-docs`. Change the names only. (gap 1)
- Step 3.1 of cross-plan, not grill-how, makes sure every Gap has a decision. Each `how` item ends with `(gap N)` naming the Gaps it addresses. If a Gap has none, grill-how runs again for that Gap. The new wording says "every gap has a decision" and never "checklist", "to-do" or "hook". (gap 2)
- A new step in 3.1, right before grill-how runs and numbered so no existing step number changes, offers `/cross-prototype` for each Gap that meets plan 4's trigger (2 or more real approaches, and no pattern in the codebase). It runs only on the user's yes. On a Foundation Change, one prototype is the deep way. (gap 3, gap 7)
- Research: cross-plan line 25's stand-in sentence becomes "research runs through `/cross-research`". "I'm guessing; want me to research this first?" is one sentence added to `principle-clarify-first`. `grill-how` gains a `**Principles:**` line so the rule applies there too. (gap 4)
- The Best-Option Filter is a new skill, `/best-options` (ADR 0011). (gap 5, gap 7)
  - It follows `/arena` Phases A–B (frame a rubric of the 5 "best" tests, fan out drafters), then an `/interrogate`-style attack in which a finding survives only when evidence backs it (a quote from the plan or the user's answers, a codebase fact, or a probe), then `/arena` Phases D–E (pick, graft).
  - Its models come from the `arena runners` and `interrogate reviewers` lines of the pstack models rule.
  - It runs once per grill round, not once per question, and also when grill skills run outside cross-plan.
  - It is called with one line at each of the 6 moments.
  - `/arena` and `/interrogate` are read, not changed.
- The split, re-ask and vague-term rules live in the principles. Split and re-ask go in `principle-clarify-first`, and `principle-get-specific`'s trigger widens from "a want with a vague word" to any term the user uses, about what or how. `grill-what`, `grill-how` and `grill-non-negotiables` each get one short Non-Negotiable bullet pointing at them, and the `-with-docs` wrappers inherit it. (gap 6)
- New principle `principle-deep-modules`, written from the definitions in Matt Pocock's `improve-codebase-architecture` (deep and shallow module, the deletion test, seam, the interface is the test surface, Foundation Change), with a row in `docs/principles.md`. It is named in cross-plan's Principles list at 3.1 and 4.1, in `/best-options`' rubric, and in the step 3 prototype offer. (gap 7)
- Step 1.2 is not edited. (gap 8)
- Plan dependencies (ADR 0012). (gap 9)
  - `templates/plan.md` gets a `**depends-on plans:** <plan ids or none>` line under the header, and the `queued` status in its status list.
  - Cross-plan step 4 proposes the list and the user confirms it.
  - `/cross-execute` checks in step 1, before confirming the plan id: it refuses if a listed plan is not `done`, or if an `in progress` plan's Road Map file scopes overlap this plan's. It names the blocker and sets the plan to `queued`.
  - At the start and end of every run, `/cross-execute` lists queued plans whose blockers are now `done` or `discarded` and asks about each.
  - A plan 6 Task backfills plans 3, 4 and 5; the agent proposes and the user confirms.
- The Plan View code is not changed; a Check drives it to confirm it shows the `depends-on plans` line and `queued`. (gap 10)
- A Verification Handler narrows the 6 old guard Checks (plan 1 `test_guard_cross_plan_and_the_grill_skills_unchanged`; plan 2 `test_guard_grill_how_files_gain_only_principles_lines`, `test_research_stand_in_is_a_web_research_sub_agent`, `test_guard_no_step_checklist_or_hook_machinery_added`, `test_guard_step_numbering_kept_and_lines_only_added`, `test_guard_no_todo_checklist_or_hook_text_added`, `test_guard_section_4_gains_only_principles_lines`) to allow exactly plan 6's edits. They are never removed. (Verification Layer conflicts)
- Plan 6 depends on plans 4 and 5. (Sequencing)
- Matt Pocock's skill adaptation is a later plan. (from initial request)
- **NN · Guards narrowed, never removed.** The 6 old guard Checks are narrowed to allow exactly plan 6's edits and are never removed. **Verify by:** each is listed as changed in the Coverage Map and still fails on any edit outside plan 6's.
- **NN · Minimal edits.** In every existing skill, only the lines this `how` names change or are added; no other line changes. **Verify by:** `git diff` of each existing skill file against the plan's start shows only those lines.
- **NN · `/arena` and `/interrogate` untouched.** `skills/arena/` and `skills/interrogate/` are byte-for-byte unchanged. **Verify by:** file hashes match before and after.
- **NN · No machinery.** No hook, checklist or to-do enforcement is added. **Verify by:** plan 2's machinery guard Checks still pass.
- **NN · Works without the models rule.** `/best-options` works when the `pstack-models` rule or its lines are missing, by running on the parent model. **Verify by:** a run with the rule absent returns options with no error.
- **NN · No installs.** Plan 6 installs nothing new. **Verify by:** no dependency or lock file changes in the diff.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [sequencing] This plan runs after plans 1–5; it depends on `/cross-research` (plan 1/5) and `/cross-prototype` (plan 4) being built.
- [scope] The user wants to brainstorm first, then split the work into "do now" and "do later".
- [step 1.2] The user has only ever seen step 1.2 build one demo; it never showed a menu of ≥3 demo ideas. (The menu step was added on 2026-12-02 in commit 16e1f63.)
- [grilling] Recurring complaint: grill questions are too broad and the user has to ask for them to be broken down; the user's own vague terms (e.g. "deep, not shallow") never get a follow-up.
- [architecture] The deep-modules ideal does not apply to step 2 (Delta), which only reads the codebase; it applies to `how` decisions, and possibly to Task boundaries.
- [delta] Creating the delta is not the problem; step 2 needs no review step and no per-item table. The only delta change wanted is that it steers grill-how.
- [later] A broader design philosophy built around deep modules may live in a future `/cross-design` skill (`skills/cross-design/` is empty today).
- [later] `/cross-verification` already owns the project's verify skill (its scope includes "the verify skill"), so `/create-verification-skill` probably belongs there, not in cross-plan.
- [later] The user wants the "robot hands" (verify skill) created and maintained, by `/cross-verification` in a later plan, not by cross-plan.
- [plan dependencies] Today only Tasks inside one plan have `depends-on`; no field records that one plan depends on another, and `/cross-execute` runs any plan it is given.
- [later] Deep modules matter most for the Verification Layer (tests go at the seams). That is for a later plan, not this one.
- [reference] Matt Pocock's skill calls a `codebase-design` skill for its vocabulary; that skill is not in `skills/third-party/matt_pocock/`.
- [reference] Plan 4 (`plan/plan-4.md`) describes what `/cross-prototype` will do.
- [reference] Matt Pocock's architecture skill: `skills/third-party/matt_pocock/improve-codebase-architecture/`.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 6.1 | The deep-modules principle | `plan/plan-6/task-1.md` | `skills/principle-deep-modules/SKILL.md` |  | no |
| 6.2 | Grill skills handle answers | `plan/plan-6/task-2.md` | `skills/principle-clarify-first/SKILL.md`<br>`skills/principle-get-specific/SKILL.md`<br>`skills/grill-what/SKILL.md`<br>`skills/grill-how/SKILL.md`<br>`skills/grill-non-negotiables/SKILL.md` | 6.3 | yes |
| 6.3 | Write /best-options | `plan/plan-6/task-3.md` | `skills/best-options/SKILL.md` | 6.1 | no |
| 6.4 | Cross-plan: swap, delta, prototypes, research, filter | `plan/plan-6/task-4.md` | `skills/cross-plan/SKILL.md` | 6.1, 6.3 | yes |
| 6.5 | Plan dependencies | `plan/plan-6/task-5.md` | `skills/cross-plan/templates/plan.md`<br>`skills/cross-plan/SKILL.md`<br>`skills/cross-execute/SKILL.md` | 6.4 | no |
| 6.6 | Backfill plans 3–5 | `plan/plan-6/task-6.md` | `plan/plan-3.md`<br>`plan/plan-4.md`<br>`plan/plan-5.md` | 6.5 | yes |
| 6.7 | Docs match the skills | `plan/plan-6/task-7.md` | `docs/principles.md`<br>`docs/skill-catalogue.md`<br>`docs/plan-files.md`<br>`docs/workflow.md`<br>`docs/images/build.py`<br>`docs/images/plan-status.svg`<br>`docs/images/principle-deep-modules.svg`<br>`docs/images/principle-clarify-first.svg`<br>`docs/images/principle-get-specific.svg` | 6.1, 6.2, 6.3, 6.5 | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
