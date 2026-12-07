
# Plan: Deep modules everywhere: the design philosophy and `/cross-design`

**id:** 8  ·  **Date:** 2026-12-02  ·  **Status:** discarded

**depends-on plans:** 4, 6, 7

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
Make "deep modules, tested at their seams" (Matt Pocock's `improve-codebase-architecture` philosophy) the root design philosophy of the cross skills, at every scale from one change to a whole codebase:
1. **One principle.** Plan 6's `principle-deep-modules` is reused, not duplicated, and carries Pocock's full vocabulary (module, interface, depth, seam, adapter, leverage, locality, the deletion test, "one adapter = hypothetical seam, two = real"). Any skill or agent can read it, on any project; in a skill repo, skills count as modules.
2. **Push strength.** In `/cross-design` the push is **very strong**: deep is the default, and going shallow needs the user's "no" plus a one-line reason. In every other cross skill it is **strong**: a deep option is always offered and recommended first. In both, the user's experience beats depth.
3. **Ingrained.** In every existing cross skill and grill skill, each step that decides a design, structure, Task boundary or test has the push written into what the step does, and each skill opens with a one-line philosophy header. Other steps are untouched. A written rule makes every future cross skill carry the philosophy.
4. **`/cross-design`** exists with two modes at any size: **audit** (reads existing code, reports shallow spots with before/after pictures, grills the one the user picks) and **design-first** (proposes a module map with each module's interface, what it hides, and which tests sit at which seam; on an empty project, the whole map). It never changes code and ends at an approved design; run on its own, it offers `/cross-plan`.
5. **Offered from `/cross-plan`** on every Foundation Change, run only on the user's yes; when it ran, the plan's Tasks follow the design's seams.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** Deep modules with tests at the seams are the architecture to keep a codebase in for good (from plan 6). Plan 6 adds the principle at only 4 moments and gently; the user wants it at the root of every cross skill, pushing hard, not as a bolt-on.
- **Why this result:** No reason given beyond the `why the user wants this`; demos 01–04 were approved as shown.
- **Why this approach:** No reason given beyond ADR 0013 (smallest change inside a module, deep at the seams).

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Changing `cross-verification`'s steps or where Checks go (tests at the seams): deferred until the other plans being written are further along (see `context`).
- Editing plans 1–7.
- A separate `codebase-design` vocabulary skill.
- Any change to `skills/third-party/matt_pocock/`.
- Building `cross-mode`, `cross-eval`, `cross-map` or `cross-prototype`; this plan only writes the rule they must follow.
- Fixing the shallow spots `/cross-design` finds in this repo (for example the `-with-docs` skills); that is for a later plan.
- `cross-research`'s steps, beyond its header line.
- `README.md`'s stale "six decision records" count.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Task 8.6: may run `docs/images/build.py`, but only `pick-a-skill.svg`, `calls.svg` and `principle-deep-modules.svg` may end up changed; any other SVG that changes is put back.
- When `/cross-design` is run on this repo to prove it works, nothing it writes (a Design, a `GLOSSARY.md` term, an ADR) may stay in the repo; every such file is removed once the proof has been captured.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`principle-deep-modules` (from plan 6) holds Pocock's full vocabulary and two push strengths: strong in every cross skill, very strong in `/cross-design`, with the user's experience always winning. The push is written into the 12 decision steps of `cross-plan`, `cross-execute` and the grill skills, and each of those skills opens with a one-line philosophy header. A rule makes every future cross skill carry it. `/cross-design` exists, with an audit mode and a design-first mode at any size. It never changes code and ends at an approved design. `/cross-plan` offers it on every Foundation Change, and the plan's Tasks then follow the design's seams. `cross-verification`'s 4 steps wait on the deferred tests-at-the-seams decision.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
**Demos** (all in `plan/plan-8/demos/`, each with a `.spec.md` beside it):
- `01-cross-design-session.html`: clickable mock of a `/cross-design` run. Audit mode on this repo (report with three real shallow spots, badges, before/after, an ADR-conflict callout, grilling, the "no + reason" path), and design-first mode for "add payments" and for an empty project. Playbook: `interactive-prototype`.
- `02-when-the-push-happens.html`: decision tree of `/cross-plan`. No Foundation Change → no depth talk; Foundation Change → `/cross-design` offered; no → strong push; yes → very strong push, reasons and ADRs, an approved design, Tasks along its seams; experience exits on both sides. Playbook: `decision-tree`.
- `03-ingrained-steps.slides.html`: before/after of the real text of every rewritten step, the header line, plan 6 vs plan 8, and the deletion test on the principle. The approved ● list is in its spec. Playbook: `slides`.
- `04-plan-cut-along-seams.slides.html`: the "add login" plan cut by layer today vs along the `auth` module's seams after `/cross-design`, the deletion test, and the "no, throwaway prototype" path. Playbook: `slides`.

**Rules:**
1. **One principle.** `skills/principle-deep-modules/SKILL.md` is the only principle that defines a deep module. It uses these terms exactly: module, interface, depth, seam, adapter, leverage, locality, the deletion test, "the interface is the test surface", "one adapter = hypothetical seam, two = real", and Foundation Change. It names no path or file of this repo, so it reads the same on any project, and it says that in a skill repo, skills, playbooks and principles count as modules.
2. **Push strength.**
   - **Strong (every cross skill except `/cross-design`):** on a Foundation Change, the options shown always include a deep option, listed first and recommended.
   - **Very strong (`/cross-design`):** the deep design is stated as the default ("Going with …"), and going shallow happens only after the user says "no" and gives a one-line reason.
   - **Experience wins:** when a deep option makes the user's experience worse, the better experience is recommended, and nothing is recorded about the clash.
3. **Ingrained.** In these 12 steps, the step's own text (not only its `Principles:` line) names a concrete deep-module action: offer the deep option first, name an interface, cut along a seam, or flag a module with one caller.
   - `cross-plan`: 1.2, 1.4, 3.1, 3.2, 4.1, 4.2, 4.4
   - `cross-execute`: 3.1, 3.2, 4
   - `grill-how`: option building
   - `grill-non-negotiables`: its category list gains "interfaces that must not change"
   **Deletion test:** with `principle-deep-modules` removed, a run of `cross-plan` 4.1 on demo 04's "add login" request still proposes Tasks cut along the `auth` seam.
4. **Header.** `cross-plan`, `cross-execute`, `cross-verification`, `cross-research`, `grill-what`, `grill-how`, `grill-what-with-docs`, `grill-how-with-docs` and `grill-non-negotiables` each open with the same one-line philosophy header.
5. **Untouched steps.** Every step not in rule 3 is unchanged apart from the header, including `cross-plan` step 2 (the delta), `cross-execute` step 2 and `cross-research` step 5.
6. **Future skills.** A written rule says every new cross skill must carry the philosophy (a header line, plus the push in its decision steps). It sits where the author of a new cross skill reads it. `cross-mode` (empty today) is covered by this rule.
7. **`/cross-design` exists** at `skills/cross-design/SKILL.md` and behaves as demo 01 and its spec show: audit mode and design-first mode, at any size (one change, an area of the code, a whole codebase), with a whole-app map on an empty project.
8. **Never changes code.** After any `/cross-design` run, `git status` shows no change to product code. The only files allowed to change are a saved design, `GLOSSARY.md`, and an ADR the user said yes to. Run on its own, it ends by asking "Turn this into a plan with `/cross-plan`? (yes/no)".
9. **Offered from cross-plan.** A `/cross-plan` run asks "run `/cross-design` first? (yes/no)" on every Foundation Change, however small. It runs only on yes, and never asks on a change that is not a Foundation Change. When it ran, the plan's Tasks are cut along the approved design's seams.
10. **Saying no.** A "no" with no reason is answered with a request for a one-line reason. An ADR is offered only for a lasting reason ("throwaway prototype, deleted next month") and written only on yes. A temporary reason ("not today") records nothing. The same applies when the user overrules the deletion test.
11. **ADR conflicts.** An audit candidate that contradicts an ADR is shown only with the callout "contradicts ADR-00xx, but worth reopening because…".
12. **Failures that must never happen:** a non-Foundation change (typo fix, rewording a step) gets a `/cross-design` offer or any depth talk; a module with one caller is proposed just to look deep; depth beats the user's experience; a recommendation spends more than one line on why deep.
13. **Proof cases.**
    - (a) `/cross-design` on this repo, with no direction, reports at least one real shallow spot (for example the one-line `-with-docs` skills) with a before/after.
    - (b) A `/cross-plan` run on an "add login" request that ran `/cross-design` produces Tasks cut along the `auth` seam, as in demo 04.
    - (c) A `/cross-plan` run on "fix a typo in `grill-what`" shows zero depth talk and no `/cross-design` offer.
14. **Seams pending.** `cross-verification` steps 3–6 are left unchanged until the deferred tests-at-the-seams decision (see `context`) is made.

**Non-negotiables (what):**
- **NN · Experience over depth.** When depth makes the user's experience worse, experience wins, in every skill. **Verify by:** `principle-deep-modules` says so; demo 02's two experience exits.
- **NN · `/cross-design` never changes product code.** After any run, the only files changed are a saved Design, `GLOSSARY.md` and an ADR the user said yes to. **Verify by:** `git status` after a run on this repo.
- **NN · Only on a yes.** `/cross-plan` never runs `/cross-design` without the user's explicit yes. **Verify by:** a cross-plan run answered "no" starts no `/cross-design`.
- **NN · No depth talk on small changes.** A change that is not a Foundation Change gets no `/cross-design` offer and no mention of depth. **Verify by:** proof case 13c.
- **NN · No speeches.** At most one line of "why deep" per recommendation. **Verify by:** line count in the transcripts of proof cases 13b and 13c.
- **NN · No fake depth.** No module with a single caller is proposed just to look deep. **Verify by:** the audit and design-first runs propose no single-caller module without a stated reason.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Gap 1 · Principle.** `skills/principle-deep-modules/` does not exist yet. Plan 6 Task 6.1 (status `approved`, not run) creates it, gentle by design: it recommends depth only when depth decides, and adds no tags. It lacks adapter, leverage, locality, "one adapter = hypothetical seam, two = real", the two push strengths and the failure list. `GLOSSARY.md` (lines 192–206) already defines Deep Module, Shallow Module, Seam and Foundation Change, but not interface, adapter, leverage or locality.
- **Gap 2 · Decision steps carry no push.** None of the 12 ● steps mentions modules, interfaces or seams:
  - `skills/cross-plan/SKILL.md`: 1.2 (l.91), 1.4 (l.130), 3.1 (l.179), 3.2 (l.191), 4.1 (l.220), 4.2 (l.236), 4.4 (l.259)
  - `skills/cross-execute/SKILL.md`: 3.1 (l.80), 3.2 (l.132), 4 (l.183)
  - `skills/grill-how/SKILL.md`: option building (Non-Negotiables, l.32)
  - `skills/grill-non-negotiables/SKILL.md`: category list (Definition/Process, l.32–62)
  Plan 6 only adds the principle's name to cross-plan 3.1 and 4.1's `Principles:` lines, the best-option filter and the prototype offer.
- **Gap 3 · No header.** None of the 9 skills (`cross-plan`, `cross-execute`, `cross-verification`, `cross-research`, `grill-what`, `grill-how`, `grill-what-with-docs`, `grill-how-with-docs`, `grill-non-negotiables`) states a design philosophy. The `-with-docs` skills are each a single line.
- **Gap 4 · No future-skills rule.** No file tells the author of a new cross skill what every cross skill must carry. `skills/cross-mode/SKILL.md` is 0 bytes, and `cross-design`, `cross-eval`, `cross-map` and `cross-prototype` are empty folders (plan 4 builds `cross-prototype`).
- **Gap 5 · `/cross-design` missing.** `skills/cross-design/` is empty. The source is `skills/third-party/matt_pocock/improve-codebase-architecture/` (`SKILL.md` + `HTML-REPORT.md`): audit mode only, `disable-model-invocation: true`, calling a `codebase-design` vocabulary skill that is not in the repo, plus `grilling` and `domain-modeling` (both present in `skills/`). There is no design-first mode, no "no + reason" rule and no ending that offers `/cross-plan`.
- **Gap 6 · Cross-plan never offers `/cross-design`.** Nothing in `/cross-plan` detects a Foundation Change or asks about `/cross-design`, and nothing makes Tasks follow an approved design's seams. Plan 6 adds a `/cross-prototype` offer at the start of step 3, the same moment this offer would use.
- **Gap 7 · Docs.** `docs/skill-catalogue.md`, `docs/picking-a-skill.md`, `docs/architecture.md`, `docs/workflow.md` and `README.md` never mention `/cross-design`. Plan 6 adds `principle-deep-modules`' row to `docs/principles.md`.
- **Verification Layer conflicts.** Old guard Checks pin files this plan changes and will fail:
  - plan 1: `test/plan_1/test_plan_level.py::test_guard_cross_plan_and_the_grill_skills_unchanged`
  - plan 2: `test_plan_level.py::test_guard_grill_how_files_gain_only_principles_lines`, `::test_guard_no_step_checklist_or_hook_machinery_added`; `test_task_4_cross_plan.py::test_guard_step_numbering_kept_and_lines_only_added`, `::test_guard_no_todo_checklist_or_hook_text_added`, `::test_guard_section_4_gains_only_principles_lines`; `test_task_3_grill_what.py::test_guard_round_format_frontier_and_return_unchanged`
  - plan 3: `test/plan_3/test_task_2_playbook.py::test_guard_video_md_and_cross_plan_skill_unchanged`, `::test_guard_nothing_else_in_skills_cross_plan_changes`
  Plan 6 narrows some of them. Plan 8 needs them narrowed again by a Verification Handler.
- **Sequencing.** Plan 6 creates the principle and edits `cross-plan` and the grill skills. Plan 4 (`approved`) edits `grill-how` and adds `cross-execute/playbooks/prototype.md`. Plan 7 (`writing in progress`) edits `cross-execute`.
- **Possible clash.** Plan 7 goal item 9 says decisions that change structure "pick the smallest change that works". The existing `principle-subtract-before-you-add` and `principle-laziness-protocol` also pull toward the smallest change. This can collide with "deep option first and recommended" in `cross-execute` 3.2.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- Reuse plan 6's `principle-deep-modules` rather than create a second principle. (from initial request)
- Plan 8 depends on plans 4, 6 and 7 and runs only once all three are `done`. (sequencing)
- Extend plan 6's `skills/principle-deep-modules/SKILL.md`; never create a second principle. Add Pocock's full vocabulary (module, interface, depth, seam, adapter, leverage, locality, deletion test, "the interface is the test surface", "one adapter = hypothetical seam, two = real"), the two push strengths (strong everywhere, very strong in `/cross-design`), experience over depth, the failure list (Final Verification rule 12), the ADR 0013 rule, and one line pointing to the future-skills rule. No separate `codebase-design` skill. (gap 1)
- `GLOSSARY.md` already defines Module, Interface, Adapter, Leverage, Locality and Design (added during this plan's grilling); the principle uses these terms exactly. (gap 1)
- Rewrite only the 12 ● steps listed in Final Verification rule 3, so each step's own text names its deep-module action. Change only the lines that carry the push; reword nothing else. (gap 2)
- Add the same one-line header to the 9 skills in Final Verification rule 4, as the first line after each file's frontmatter (above any title), exactly: `> Designs for deep modules: small interfaces hiding a lot, tested at their seams (principle-deep-modules).` (gap 3)
- Put the future-skills rule in a new section, "What every cross skill carries", in `docs/architecture.md`: a header line, plus the push written into each decision step. (gap 4)
- Build `/cross-design` in the cross-skill shape, with Pocock's skill as the source: `skills/cross-design/SKILL.md` (Goal, Non-Negotiables, numbered steps, Principles) and `skills/cross-design/playbooks/audit.md`, `design-first.md` and `report.md` (the last adapted from `HTML-REPORT.md`). Credit Pocock under his MIT licence. `skills/third-party/matt_pocock/` stays byte-for-byte unchanged. (gap 5)
- The `/cross-design` report is a single self-contained HTML file in the system temp folder: inline CSS and SVG, no CDN or other external request. (gap 5)
- `/cross-design`'s code-reading sub-agent uses the `how explorer` line of the pstack models rule, and the parent model when that line is missing. (gap 5)
- Save an approved Design to `plan/plan-<id>/design.md` (linked from the plan's `how`) when `/cross-plan` called `/cross-design`, and to `docs/design/<name>.md` when it ran on its own. (gap 5)
- At the start of cross-plan step 3, before plan 6's prototype offer, ask once per Foundation Change gap: "Gap N <what it adds/changes>. Run /cross-design on it first? (yes/no)". Run it only on yes; make the prototype offer afterwards only if a choice is still open. Number the new step so that no existing step number changes. (gap 6)
- Add `/cross-design` to `docs/skill-catalogue.md`, `docs/picking-a-skill.md` (and rebuild its diagram with `docs/images/build.py`), `docs/workflow.md` (where step 3 is described), the skill list in `README.md`, and `docs/architecture.md`. Update the one-line summary in `principle-deep-modules`' row in `docs/principles.md` to the stronger push. (gap 7)
- Smallest change inside a module, deep at the seams (ADR 0013). In `cross-execute` 3.2, an Execution Sub-agent that meets a Foundation Change its plan did not decide stops and asks the user. (clash)
- A Verification Handler narrows the 9 guard Checks listed in the delta to allow exactly plan 8's edits; none is removed. (Verification Layer conflicts)
- `skills/cross-design/SKILL.md` has `disable-model-invocation: false`, so `/cross-plan` can call it with the Skill tool; it still runs only on the user's yes. (gap 5, gap 6)
- Defaults: report badges `Strong` / `Worth exploring` / `Speculative`; a saved Design has the sections module map, each module's interface, what it hides, tests at each seam, and options the user turned down with their reasons. (gap 5)
- **NN · Minimal edits.** In existing skills, only the 12 ● steps, the header line, the step-3 offer, the deep-modules `Principles:` lines and `## Principles` entry, plan 6's one 4.1 sentence (replaced by the Own seam rule), and one line of `cross-execute/playbooks/handle-task.md` change; no other line is reworded. **Verify by:** `git diff` of each skill against the plan's start.
- **NN · Step numbers kept.** No existing step in `cross-plan` or `cross-execute` is renumbered. **Verify by:** diff of the step headings.
- **NN · Step 2 untouched.** `cross-plan` step 2 (Identify The Delta) is byte-identical. **Verify by:** diff of that section.
- **NN · One principle.** Exactly one principle defines Deep Module, and no `codebase-design` skill exists. **Verify by:** `ls skills/` and a grep of the principles.
- **NN · Pocock's copy untouched.** `skills/third-party/matt_pocock/` is byte-for-byte unchanged. **Verify by:** file hashes before and after.
- **NN · Guards narrowed, never removed.** The 9 old guard Checks still exist and still fail on any edit outside plan 8's. **Verify by:** each is listed as changed in the Coverage Map.
- **NN · Nothing installed, no internet.** No new package or lock file, and the `/cross-design` report makes no external request. **Verify by:** the diff has no dependency files; the report template has no `http` reference.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [reference] Source of the philosophy: Matt Pocock's `skills/third-party/matt_pocock/improve-codebase-architecture/SKILL.md` (deep vs shallow modules, deletion test, seams, "the interface is the test surface").
- [reference] Plan 6 (status `approved`, not yet run) Task 6.1 already creates `principle-deep-modules` from Pocock's definitions, and names it at 4 moments in `/cross-plan` (3.1, best-option filter, 4.1, prototype offer).
- [reference] Plan 6 lists as "later plans": adapting `improve-codebase-architecture` plus a `codebase-design` vocabulary, a design philosophy in `/cross-design`, and verification at the seams. `skills/cross-design/` is empty today.
- [scope] Plan 6 is read for background only; this conversation does not edit plan 6 or any other plan.
- [process] The user expects the `what` to need a lot of fleshing out before anything is fixed.
- [failure] Counts as failing: a typo fix gets a design session; a module only one place uses is invented to look deep; depth beats the user's experience; a question comes with a speech about depth.
- [examples] Proof cases: `/cross-design` on this repo finds a real shallow spot and proposes a deepening with a before/after; a feature plan's Tasks are split along seams; a typo fix goes through `/cross-plan` with zero depth talk.
- [cross-design] Saying no to the deep option: every "no" needs a one-line reason; only lasting reasons (ones a future agent would need) become ADRs. The same holds when the user overrules the deletion test.
- [cross-design] An ADR that chose the shallow way is raised again only when the pain is real, marked "contradicts ADR-00xx, but worth reopening because…".
- [users] The user alone runs these skills for now; agents affected are `/cross-plan` (calls `/cross-design`), Execution Sub-agents (build to the seams) and Verification Handlers (test at them).
- [scope] Tests at the seams (Checks at module interfaces): ask again once the other plans being written are further along. If they don't cover it, this plan does.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 8.1 | Strengthen the principle | `plan/plan-8/task-1.md` | `skills/principle-deep-modules/SKILL.md` |  | no |
| 8.2 | Write /cross-design | `plan/plan-8/task-2.md` | `skills/cross-design/SKILL.md`<br>`skills/cross-design/playbooks/audit.md`<br>`skills/cross-design/playbooks/design-first.md`<br>`skills/cross-design/playbooks/report.md` | 8.1 | yes |
| 8.3 | Ingrain cross-plan | `plan/plan-8/task-3.md` | `skills/cross-plan/SKILL.md` | 8.2 | yes |
| 8.4 | Ingrain cross-execute | `plan/plan-8/task-4.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-task.md` | 8.1 | yes |
| 8.5 | Ingrain the grill skills, plus headers | `plan/plan-8/task-5.md` | `skills/grill-how/SKILL.md`<br>`skills/grill-non-negotiables/SKILL.md`<br>`skills/grill-what/SKILL.md`<br>`skills/grill-what-with-docs/SKILL.md`<br>`skills/grill-how-with-docs/SKILL.md`<br>`skills/cross-verification/SKILL.md`<br>`skills/cross-research/SKILL.md` | 8.1 | yes |
| 8.6 | Docs match the skills | `plan/plan-8/task-6.md` | `docs/architecture.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`docs/images/build.py`<br>`docs/images/pick-a-skill.svg`<br>`docs/images/calls.svg`<br>`docs/images/principle-deep-modules.svg`<br>`docs/workflow.md`<br>`README.md`<br>`docs/principles.md` | 8.2, 8.3, 8.4, 8.5 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
