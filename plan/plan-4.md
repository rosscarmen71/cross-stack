
# Plan: Write cross-prototype

**id:** 4  ·  **Date:** 2026-12-02  ·  **Status:** paused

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
Write a `/cross-prototype` skill that builds scrappy prototypes with code that actually runs, showing one or more ways **how** a result could be built. It is to the `how` of `/cross-plan` what `/cross-research` is to the plan as a whole. Called with a demo, it takes the demo as the fixed **what** and prototypes only the how. Called with no demo, it may also define the what. With no demo, it first runs `/grill-what` to find the what. It is always asked before it builds, revises until the user approves, and after every approval asks whether and where to save the prototype.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** Research strengthens both the what and the how of a plan. A prototype mainly strengthens the how, by proving with real code how something could be built, usually after finding out how it is typically done. It is expensive, so it always asks first.
- **Why this result:** A prototype is a useful reference once made, so it is saved into the plan folder. What is being compared or decided must be real code because the decision rests on it; already-decided or unrelated parts can be dummy. It is "just a prototype", so smaller is better. It is expensive, so a person always says yes before it builds.
- **Why this approach:** You asked for it to be shaped like `/cross-research` is for the whole plan: a helper skill that triggers call. Research stays read-only because a background agent that never asks the user cannot run the ask-first, revise-with-the-user loop (ADR 0010).

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Filling in or fixing `/cross-research`'s empty playbook files (`skills/cross-research/playbooks/*.md`). Only the `prototypes` Output Type change (C a1) touches `/cross-research`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- The only file any Task may delete is `skills/cross-research/playbooks/conjure-prototypes.md`.
- Task 4.6: never stop, restart or bind to the port of an already-running `serve-plan.py`; its options use their own free ports.
- Task 4.6: change `plan/plan-4.md` only by appending to its `how` list.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`/cross-prototype` exists and can be started by a person, `/grill-how` (and through it `/grill-how-with-docs`), any agent with a `Caller:` line, and `/cross-execute`. It settles the what (from a given demo, or by `/grill-what` when there is none), finds the usual approaches, asks a person before building, builds small options with real running code where it matters, revises until the person gives a verdict, and after every approval asks whether and where to save. A saved prototype is a README plus every option, in the picked plan's `prototypes/` folder or the project's. That plan's `how` either links it or gets specs from it. `/cross-research` no longer has a `prototypes` type and points "try it" requests to `/cross-prototype`. `/cross-execute`'s prototype playbook reuses saved verdicts and shares the same conventions.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
**Demos**
- `plan/plan-4/demos/01-flow-up-to-build.html` (+ `.spec.md`): decision tree of the flow up to the build. Demo given, no demo (`/grill-what` first) or a missing demo, then a person's yes or no to the proposed options. Playbook: `decision-tree`.
- `plan/plan-4/demos/02-flow-after-build.html` (+ `.spec.md`): decision tree of the flow after the build. Reject all, or approve, then save into a plan (link or specs), project `prototypes/`, or don't save. Playbook: `decision-tree`.
- `plan/plan-4/demos/03-full-run-transcript.slides.html` (+ `.spec.md`): one full run as a chat transcript, from the `/grill-how` offer to the saved folder and the plan's new `how` specs. Playbook: `slides`.
- `plan/plan-4/demos/04-before-after-skills.slides.html` (+ `.spec.md`): before and after of every skill touched, plus a sample saved prototype folder and README. Playbook: `slides`.

**Rules**
- Callers: `/cross-prototype <anything>` typed by a person runs the skill, and so do calls from `/grill-how`, `/grill-how-with-docs` (through `/grill-how`), any agent with a `Caller:` line, and `/cross-execute`. Every caller gets the same flow.
- Ask first: nothing is built until a person says yes, whoever called it. The ask-first message names each option, what is real and dummy in it, its size, and one line on why that number of options, and offers yes / no / change.
- What: with a demo, the demo fixes the what and is never changed; a conflict is raised to the person. With no demo, `/grill-what` runs first and its result goes into the README only. With a referenced demo that is missing or unclear, it stops and asks which demo was meant, and builds nothing.
- Approaches: when asked for options, or when the usual way is unknown, it finds how the thing is typically built before proposing. It does not call `/cross-research` while that skill's playbooks are empty.
- Options: the agent decides how many from cost and how many truly different approaches exist. The person can add or drop options before the build.
- Real code: every option contains code that runs. Whatever is being compared or decided is real. Parts already decided or unrelated may be dummy. The README marks every part REAL or DUMMY. A prototype where nothing runs is never presented.
- Output: each option produces output when possible, and visual output when possible. A comparison of algorithms may be code only. Each option has a one-line run command.
- Size: unless the person asked for more, each option is at most 600 non-blank code lines and at most 5 files (hard limit, N7).
- Revise loop: it revises on request, including raising an option's fidelity, until the person approves an option or rejects them all.
- Save question: after every approval, every time, including outside a plan, it asks with exactly four answers: current plan, another plan, project `prototypes/`, don't save. It is not asked when every option is rejected, and then nothing is kept and it says so.
- Saved folder: `plan/plan-<id>/prototypes/<nn>-<slug>/` (or `prototypes/<nn>-<slug>/` at the project root) holds `README.md` and one folder per option, the unpicked ones too. The README has the question, the demo link (if any), the caller, an options table (approach, run command, real parts, dummy parts) and a verdict (pick, why, link or specs).
- Plan link: once saved into a plan, it asks "link or specs?". Link adds one `how` line pointing to the folder. Specs adds `how` lines drawn from it, each naming the folder and option.
- Never: prototype code in the project's real source (only in a `prototypes/` folder or scratch); an edit to any plan except the picked one, and to nothing but its `how` field.
- `/grill-how` offers `/cross-prototype` with a yes/no when a how question has 2 or more real approaches and the codebase sets no pattern for it, or when the user says "not sure", "options" or "try it". It never runs it without a yes. `grill-how-with-docs/SKILL.md` is unchanged.
- `/cross-research` lists 7 Output Types: `prototypes` is gone from its description, type list, inference rules and run order, and `playbooks/conjure-prototypes.md` is deleted. A "try it" or "build a quick version" request ends the report with "This needs /cross-prototype: <the question>", and the main agent asks the user yes/no.
- `/cross-execute` `playbooks/prototype.md`: before building, if a saved prototype README answers the open decision, it reuses that verdict and builds nothing. Its throwaway builds use the same REAL/DUMMY marking and verdict format. It may call `/cross-prototype` instead, which pauses the run to ask the user.
- Docs: `README.md` (skill table and file tree), `docs/skill-catalogue.md`, `docs/picking-a-skill.md` and the `pick-a-skill.svg` diagram (rebuilt from `docs/images/build.py`) list `/cross-prototype`. `GLOSSARY.md` says research has 7 Output Types with no `prototypes`, and has a "Prototype" term: working code that shows how something could be built, unlike a demo, which shows only what.

**Non-negotiables (what)**
- N1: Nothing is built before a person says yes to the ask-first message. **Verify by:** run transcript; no file exists in `$TMPDIR/cross-prototype/` before the yes.
- N2: The save question is asked after every approval, with exactly 4 answers in this order: current plan, another plan, project `prototypes/`, don't save. **Verify by:** transcript of the approve path.
- N3: Prototype code never goes into the project's real source. The builder writes only in `$TMPDIR/cross-prototype/<slug>/`, and saved copies go only to a `prototypes/` folder. **Verify by:** `git status` after a run.
- N4: Only the picked plan is edited, and only by appending to its `how` list. **Verify by:** diff of `plan/` after a run.
- N5: Every option has code that runs, and the part being decided is REAL. **Verify by:** the README's REAL/DUMMY table, and each run command executes.
- N6: A given demo's what is never changed. **Verify by:** `git diff` on the demo file is empty.
- N7: Each option is at most 600 non-blank code lines and at most 5 files (a hard limit), unless the person asked for more in that run. **Verify by:** the size report.
- N14: The ask-first message contains each option, REAL/DUMMY per option, a size estimate, a one-line "why N", and the answers yes / no / change. **Verify by:** transcript.
- N15: A running option may read real project files but never writes to them. **Verify by:** `git status` after trying every option.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- `skills/cross-prototype/` exists but is empty: there is no `SKILL.md`, so `/cross-prototype` does not run. Nothing in the repo yet defines the flow in demos 01–03, the ask-first message, the save question, the README format or the `prototypes/<nn>-<slug>/` folders.
- `skills/grill-how/SKILL.md` never mentions prototypes. Its Non-Negotiables (lines 32–39) have no offer rule. `skills/grill-how-with-docs/SKILL.md` only calls `/grill-how` and `/domain-modeling`, so it needs no edit.
- `skills/cross-research/SKILL.md` still lists `prototypes`: in the description (line 3), the type list (line 101), the inference rule "try it" → `prototypes` (line 108) and the run order (line 110). `skills/cross-research/playbooks/conjure-prototypes.md` exists as an empty file.
- `skills/cross-execute/playbooks/prototype.md` builds throwaway variants with no check for a saved prototype, no REAL/DUMMY marking, no shared verdict format, and no option to call `/cross-prototype`.
- Docs that list skills or Output Types do not know about `/cross-prototype`, and still count 8 Output Types: `README.md` (skill table, line 28; file tree, line 103), `docs/skill-catalogue.md` (line 11), `docs/picking-a-skill.md` (lines 20–23), `docs/images/build.py` and its `pick-a-skill.svg` (line 415), and `GLOSSARY.md` (line 137: "One of the eight forms … or `prototypes`"; there is no "Prototype" term yet). All are in scope (doc question a).

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- Shaped like `/cross-research` is for the whole plan: a helper skill that certain triggers call. (from initial request)
- Always ask the user before it runs, because it is expensive. (from initial request)
- When asked to "generate a few options", or when how it is usually done is unknown, find out how this is typically built first, so the prototypes are good recommendations. (from initial request)
- `/cross-research`'s `prototypes` Output Type is removed. A "try it / build a quick version" request ends the research report with an explicit pointer to `/cross-prototype`, and the main agent asks the user whether to run it. (decision C a1)
- `/cross-execute`'s `playbooks/prototype.md` stays a separate playbook. It uses the same throwaway and verdict conventions as `/cross-prototype`, and before building it checks for a saved `/cross-prototype` result that answers the same open decision and reuses that verdict. (decision C b1)
- Builder: a new background agent `agents/cross-prototype-chef/AGENT.md` (frontmatter like `cross-research-chef`: `background: true`), one per run, resumed with SendMessage for each phase: PROPOSE (look up approaches, return the ask-first proposal), BUILD, REVISE. The `/cross-prototype` skill itself only asks the user, runs the loop, saves and edits the plan. (Q1, Q13; ADR 0010)
- Input labels: exactly `Caller:` (agents only, first line), `Request:` (required), `Demo:` (optional, one or more paths), `Context:` (optional, pasted in). No `Save:` or `Outputs:`. (Q2)
- Files: `skills/cross-prototype/SKILL.md`, `templates/prototype-readme.md` (the README format, shared with `/cross-execute`), `playbooks/shape-logic.md` (code or algorithm options, terminal output) and `playbooks/shape-visual.md` (options with a page, switchable variants). (Q3)
- Usual approaches: the builder web-searches with its own rephrased terms, never pasted context, and lists sources under "Approaches considered" in the README. The first yes (to the offer, or typing `/cross-prototype`) covers this lookup; the ask-first yes covers the build. (Q4)
- Options are built outside the project in `$TMPDIR/cross-prototype/<slug>/`, and copied into `prototypes/<nn>-<slug>/` only on save. `<nn>` is the next free two-digit number in that folder, from `01`. (Q5, Q6)
- `/grill-how` gets exactly one new Non-Negotiable bullet, "Offer a prototype", with the trigger, the yes/no, and the call labels (`Caller: grill-how`, `Request:`, `Demo:`, `Context:`). No other line changes. (Q7)
- `/cross-research` edits, conflicting lines only: drop `prototypes` from the description (line 3), the type list (line 101) and the run order (line 110); "the only 8" becomes "the only 7"; the "try it" rule (line 108) becomes the pointer to `/cross-prototype`; delete `playbooks/conjure-prototypes.md`. (Q8)
- `/cross-execute` `playbooks/prototype.md` edits: new step 1b (reuse a saved README's verdict), one sentence in step 3 (REAL/DUMMY marking and the README template's verdict format), one sentence in step 6 (or call `/cross-prototype`, which pauses the run). (Q9)
- Brief (inline, fixed): Request; the what (demo paths, or the `/grill-what` result pasted in); Context; the scratch folder path; absolute paths to `SKILL.md`, both shape playbooks and the README template. The approved option list comes in the BUILD resume message. (Q14)
- Builder rules: may read any project file; writes only in its scratch folder; never asks the user (it ends with a question the main agent relays); never edits the project. (Q15)
- Size: non-blank lines across the option's code files, excluding `README.md` and sample data, plus a file count with the same exclusions. Reported after every build and revision, and estimated in the ask-first message. (Q16)
- Showing: the main agent opens every option that has a page, pastes each run command and a short output excerpt, and lists the REAL and DUMMY parts. (Q17)
- Plan edit: appended to the picked plan's `how` list, each line ending `(from prototype plan/plan-<id>/prototypes/<nn>-<slug>, option <X>)`. (Q18)
- Docs: `README.md` (skill table row, file tree line, `cross-prototype-chef` in the agents install loop and the agents tree), `docs/skill-catalogue.md` row, `docs/picking-a-skill.md` row plus "can also be started by another skill", `docs/images/build.py` node "Need to see how it could be built?" → `/cross-prototype` with `pick-a-skill.svg` rebuilt, the `GLOSSARY.md` `Output Type` entry changed to seven without `prototypes`, and a "Prototype Agent" row in `docs/architecture.md`. (Q19)
- `SKILL.md` names and announces (📖) `principle-clarify-first`, `principle-exhaust-the-design-space`, `principle-prefer-visual-explanation`, `principle-demonstrate-understanding` and `principle-laziness-protocol`. (Q20)
- Description triggers: "prototype", "try it", "build a quick version", "how could we build", "show me options in code", "spike". Not "demo" or "mockup". (Q21)
- Already done in step 3.1 (`/domain-modeling`): `GLOSSARY.md` has the "Prototype" term, and `docs/adr/0010-building-to-learn-lives-in-cross-prototype-not-research.md` is written.
- N8 (non-negotiable): `/cross-prototype` never calls `/cross-research`. **Verify by:** grep of `skills/cross-prototype/SKILL.md` and `agents/cross-prototype-chef/AGENT.md`.
- N9 (non-negotiable): pasted context is never sent as-is in a web query. **Verify by:** the rule is stated in `AGENT.md`.
- N10 (non-negotiable): existing skills change only on the lines listed in this `how` (Q7–Q9); everything else stays byte-for-byte. **Verify by:** the diff of each existing skill file is limited to those lines.
- N11 (non-negotiable): the three old guard Checks (`test/plan_1/test_plan_level.py` `test_guard_the_ten_playbooks_stay_byte_for_byte_unchanged` and `test_guard_cross_plan_and_the_grill_skills_unchanged`, and `test/plan_2/test_plan_level.py` `test_guard_grill_how_files_gain_only_principles_lines`) are narrowed by a Verification Handler to allow exactly the `conjure-prototypes.md` deletion and the one `grill-how` bullet. They are never removed. **Verify by:** the coverage map lists them as changed Checks, and they still fail on any other edit.
- N12 (non-negotiable): only already-installed tools and CDN scripts may be used. Any new package, API key or external service is named in the ask-first message and covered by its yes, and is installed only into the scratch folder, never globally. **Verify by:** the ask-first transcript; no global install.
- N13 (non-negotiable): option folders are named `option-<letter>-<slug>/`, lettered in ask-first order. **Verify by:** listing of a saved folder.
- N16 (non-negotiable): visual options open as local files or through a standard-library `python3` server, in current Chrome and current Safari on macOS. **Verify by:** open each option in both browsers.
- When nothing is kept (every option rejected, or "don't save"), the scratch folder is deleted at the end of the run. (Q5, preference)
- `cross-prototype-chef` uses `model: opus`, `effort: medium`. (Q11, preference)

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [future] Later, the user wants agents to be able to run prototypes and judge them on their own, without asking first. The "always ask a person first" rule holds for now only.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 4.1 | Write /cross-prototype and its builder | `plan/plan-4/task-1.md` | `skills/cross-prototype/SKILL.md`<br>`skills/cross-prototype/templates/prototype-readme.md`<br>`skills/cross-prototype/playbooks/shape-logic.md`<br>`skills/cross-prototype/playbooks/shape-visual.md`<br>`agents/cross-prototype-chef/AGENT.md` | | no |
| 4.2 | /grill-how offers /cross-prototype | `plan/plan-4/task-2.md` | `skills/grill-how/SKILL.md` | 4.1 | yes |
| 4.3 | /cross-research hands off to /cross-prototype | `plan/plan-4/task-3.md` | `skills/cross-research/SKILL.md`<br>`skills/cross-research/playbooks/conjure-prototypes.md` (delete) | 4.1 | yes |
| 4.4 | /cross-execute reuses saved prototypes | `plan/plan-4/task-4.md` | `skills/cross-execute/playbooks/prototype.md` | 4.1 | yes |
| 4.5 | The docs know /cross-prototype | `plan/plan-4/task-5.md` | `README.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`docs/images/build.py`<br>`docs/images/pick-a-skill.svg`<br>`docs/architecture.md`<br>`GLOSSARY.md` | 4.1, 4.3 | yes |
| 4.6 | A worked sample run | `plan/plan-4/task-6.md` | `plan/plan-4/prototypes/01-plan-view-refresh/**`<br>`plan/plan-4.md` (`how` append only) | 4.1, 4.2, 4.3, 4.4, 4.5 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-03: `/cross-execute` run started. Plan Branch `cross/plan-4` from `main` at bfce77c. The Verification Layer is committed at 92cf812 (`test/plan_4/`, `test/plan-4-coverage.md`); the three N11 guards were narrowed, not removed.
- 2026-12-03: hands-off choice: the size limit is stated two ways. Plan N7 and the Rules say 600 non-blank code lines and 5 files; `demos/02-flow-after-build.spec.md` and `task-6-demos/01-sample-run.spec.md` say 300. The skill keeps the plan's 600 as its limit, and the Task 4.6 sample is held to at most 300, which meets both.
- 2026-12-03: drift check: no major drift. Plan 5 filled the other `/cross-research` playbooks on 2026-12-02, but the four `skills/cross-research/SKILL.md` lines Task 4.3 edits (3, 101, 108, 110) and `conjure-prototypes.md` are unchanged.
- 2026-12-03: the size-limit choice above (600 non-blank code lines and 5 files per option as the skill's limit) was confirmed by the user.
- 2026-12-03: the Verification Layer was finished at 7f55a29 after three judge rounds (92cf812, 802d21e, 218367e, 7f55a29); the fixes of the third round are not judge-confirmed (fix attempts used up). Baseline: 370 Checks, 71 fail (69 new plan-4 Checks, 2 altered plan-1 Checks), 25 skipped. The Handler flagged: Task 4.3 spec example 2 (`Outputs: prototypes`) has no line in the fixed five-line edit; demo 03 behavior 1 ("costs more than a normal question") is not in the fixed `/grill-how` bullet; the N12 guard fails on any `package.json` or lock file in a saved option, even an approved one.
- 2026-12-03: T1 (Task 4.1): all five files written on `cross/plan-4-task-1` (efeaed4); 38 of 40 Task 4.1 Checks pass. Two failures added by the layer's third round remain (approach lookup condition; principles named with the 📖 announcement), both wording-only in `skills/cross-prototype/SKILL.md`. The 3 fix attempts are spent because the layer changed under the Task; T1 is `needs-human`. Choices made (hands-off): "demo"/"mockup" left out of the description; the Prototype Agent writes no file before the ask-first yes; with no current plan the save question still offers four answers and asks which plan on "current plan"; saving copies no build output or installed dependencies; the scratch folder is deleted only when nothing is kept.
- 2026-12-03: T1 (Task 4.1) resumed with a new set of fix attempts (user's answer). One rewording fix in `skills/cross-prototype/SKILL.md` (when the approach lookup runs; the five principles named in the 📖 paragraph). V1 passed with expected failures at 84ffab3: all 40 Task 4.1 Checks pass. PR https://github.com/rosscarmen71/cross-stack/pull/30 into `cross/plan-4` waits for the user's review (hands-on).
- 2026-12-03: T1 (Task 4.1) done. On the user's answer ("remove the cache files, then merge it") a Verification Handler restored the 29 tracked `test/**/__pycache__/*.pyc` to the Plan Branch's version (b695a2e), and a fresh judge passed b695a2e with expected failures (all 40 Task 4.1 Checks pass). The user merged PR #30 on GitHub with "rebase and merge": `cross/plan-4` is at b323d58, the same tree as the verified b695a2e, but the verified hashes are not on the branch. The Task worktree `.cross-worktrees/cross-plan-4-task-1` and branch `cross/plan-4-task-1` are left in place: removing them needs `--force` / `-D`, which the run does not use.
- 2026-12-03: paused by the user to investigate hanging whole-layer runs.
