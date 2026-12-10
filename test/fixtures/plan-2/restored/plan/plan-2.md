# Plan: Improve cross-plan's what

**id:** 2  ·  **Date:** 2026-12-01  ·  **Status:** done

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
Make the `what` phase of `/cross-plan` (and `/grill-what`, which it calls) actually push for clarity and actually put visuals and demos first. Concretely: every cross-plan step names and reads the principles it applies; six missing principles are written (`get-specific`, `get-sharp`, `get-measurable`, `clarify-first`, `prefer-visual-explanation`, `demonstrate-understanding`); the demo loop keeps offering demos until the user says "enough"; explanations come with visuals and an offer of research; long user messages are mined into the plan with a visible extraction table and a new `context` section; the plan can be seen rendered (GitHub style) from step 0; and every principle cross-plan uses gets a docs entry.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** Plan mode keeps failing the user: they have to elaborate constantly and "rant" to be understood. cross-plan claims to apply principles (visuals in particular) but does not act like it; it makes one demo and asks "good enough?"; grill-what gives up before anything is crystal clear. The user's preferred way to understand anything is a visual with an example or demo.
- **Why this result:** Step 1.1 points at `principle-get-specific`, whose folder is empty, so the agent guesses what "specific" means. Research (plan-2 explainer, Q9) showed every comparable tool stops on a question cap or on the user saying "ok", and none tests whether answers are sharp; so the stopping rule must depend on the state of the answers. Research should be offered before recommending, because unresearched options are "wobbling in the air". No step-checklist or to-do machinery: the user can already tell when steps are skipped.
- **Why this approach:** A per-step `Principles:` line plus an end list, because cross-execute's end-only list is the pattern that was never followed. Rules live in principles with one pointer line in cross-plan so grill-what and later skills reuse them without drifting copies. One shared renderer so fixes reach every plan; a small custom server because `http.server` cannot serve a file outside the project. Docs diagrams via `build.py` to keep the convention in `docs/README.md`.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Improving `/grill-how` or `/grill-how-with-docs` (waits for cross-research, plan-1).
- Task decomposition in cross-plan section 4 (a later plan).
- Writing `/cross-research` itself (plan-1). Until it exists, web-research sub-agents stand in.
- Principles cross-plan does not apply (`delta-based`, `prefer-standard`, and the rest of the catalogue).
- Any step checklist, to-do list requirement or hook that proves steps ran (dropped by the user).
- Applying the new principles to cross-execute, cross-verification or other cross skills.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Running `docs/images/build.py` must leave every existing SVG in `docs/images/` byte-identical; if any differs, stop and ask.
- In `README.md`, `GLOSSARY.md` and `skills/cross-plan/SKILL.md`, add lines only; never delete or reword an existing line without asking.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`/cross-plan` and `/grill-what` behave as shown in the three demos. Every cross-plan step names the principles it applies and the agent reads and announces each one. Six new principle skills exist and are approved. The demo loop offers a menu, keeps offering, and ends only on an explicit "enough". Explanations come with a visual where one can be made and an offer of research. Long messages are mined into the plan via a visible extraction table and a new `context` section. The plan is visible rendered GitHub-style from step 0, refreshing as it fills in. A docs principles page covers every principle cross-plan applies.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
**Demos**
- [Mock run of the improved cross-plan](plan/plan-2/demos/01-mock-cross-plan-run.html) · spec: `plan/plan-2/demos/01-mock-cross-plan-run.spec.md` · playbook: interactive-prototype. An 8-step mock transcript of section 1 on a sample request: principle tags, extraction table, sketches beside options, "ok" ending one question only, the research offer, the 🟡 read-back, the demo menu and "another, or enough?".
- [Rendered plan view](plan/plan-2/demos/02-rendered-plan.html) · spec: `plan/plan-2/demos/02-rendered-plan.spec.md` · playbook: interactive-prototype. The plan file rendered GitHub-style, refreshing within 2 s of a change, demos embedded inline, placeholders greyed.
- [Docs principles page](plan/plan-2/demos/03-docs-principles-page.html) · spec: `plan/plan-2/demos/03-docs-principles-page.spec.md` · playbook: interactive-prototype. Index table plus one complete six-part entry (`get-specific`) and stubs for the other ten.

**Rules**
- Every step in `skills/cross-plan/SKILL.md` (sections 0–6) names the principles it applies, and the skill ends with a principle-to-step list in the style of `skills/cross-execute/SKILL.md`.
- When a step names a principle, the agent reads `skills/principle-<name>/SKILL.md` and prints `📖 Applying principle-<name>` before the step's work.
- `skills/principle-get-specific`, `-get-sharp`, `-get-measurable`, `-clarify-first`, `-prefer-visual-explanation` and `-demonstrate-understanding` each have a non-empty `SKILL.md` whose text the user approved. Their meanings follow the `context` entry `[principles]`.
- Step 1.2 shows a menu of ≥3 demo ideas (each with its playbook) before building; after each approved demo, step 1.3 offers ≥2 new ideas and asks "another, or enough?"; only an explicit "enough" ends the loop.
- In cross-plan and grill-what, a reply to "explain", "elaborate", "options", "get in the weeds", a direct question or "I don't understand" includes a visual whenever one can be made, plus text, and offers research in the same reply. Research never runs without the user's yes.
- grill-what shows a sketch of each option whenever the options can be drawn.
- grill-what: "ok" / "fine" / "good enough" ends follow-ups on that question only; the answer is kept and marked 🟡 in the read-back and the plan.
- grill-what ends only when every coverage area (users, success, failure, edge cases, examples) has been asked about and the user confirms the read-back, or the user explicitly says stop.
- After any user message with more than one point, cross-plan shows a table (point → plan field) and asks about every point that fits no field.
- `skills/cross-plan/templates/plan.md` and `sub-plan.md` have a `context` section: one tagged line per entry, with a note explaining the format.
- From step 0, the plan file is visible rendered GitHub-style and refreshes within 2 s of a change (per demo 02's spec). No template beside it.
- `docs/` has a principles page (or section) linked from `skill-catalogue.md`, with one six-part entry per principle cross-plan applies, each with a visual in `docs/images/`, each approved by the user.
- No step checklist, to-do list requirement or hook that proves steps ran is added.
- **Non-negotiable:** grill-how, grill-how-with-docs and cross-plan's section 4 breakdown logic are unchanged. **Verify by:** `git diff` on those files/sections shows only added `Principles:` lines.
- **Non-negotiable:** every rule above marked as a demo-01 behavior, the six principle files, the demo-menu loop, the 🟡 rule, research-needs-a-yes, no step-checklist machinery, Plan View with demos inline and nothing beside it, and docs entries for every applied principle are all non-negotiable. **Verify by:** the demo or rule named in each item.
- 🟡 Waived by user: no explicit failure definition beyond the above; the real test is a dry run of `/cross-plan` on a real request.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
**Behavior now vs. the demos**
- cross-plan today applies no principle anywhere: `skills/cross-plan/SKILL.md` names zero `principle-*` skills, has no Principles list, and its step titles ("1.1 Get Specific", "Demonstrate understanding" in 1.2) point at principles whose folders are empty. Demo 01 shows `📖 Applying principle-…` at every step.
- Six principle folders have no `SKILL.md`: `skills/principle-get-specific/`, `-get-sharp/`, `-get-measurable/`, `-demonstrate-understanding/` (empty today), and `-clarify-first/`, `-prefer-visual-explanation/` (do not exist). The 28 written principles all carry `disable-model-invocation: true`, so a principle is applied by **reading** its file, as cross-execute's Principles section says ("Read the leaf skill in full whenever you apply one").
- Step 1.2 today picks a playbook and builds one demo; step 1.3 asks "are you satisfied?" and moves on. Demo 01 steps 6–7 show the menu of ≥3, the ≥2 new ideas after each approval, and "another, or enough?".
- No step in cross-plan or grill-what tells the agent to answer "explain / elaborate / options / weeds / I don't understand" with a visual or to offer research. `principle-prefer-visual-verification` covers only how Checks prove things.
- grill-what (`skills/grill-what/SKILL.md`): options are text only; "Push for specific and comparable" stops on "the user explicitly says it is good enough" with no 🟡 marking and no per-question scoping; the session ends "when the frontier is empty", with no coverage areas and no explicit-stop rule. Demo 01 steps 2, 3 and 5 show the target.
- cross-plan has no extraction step for long messages and the templates (`templates/plan.md`, `templates/sub-plan.md`) have no `context` section. plan-2.md itself carries a hand-added `## Context` as the first example.
- Nothing renders the plan. The user sees raw Markdown. Demo 02 is the target; `plan/plan-2/demos/02-rendered-plan.html` already contains a working renderer that can seed the real one.
- `docs/skill-catalogue.md` lists principles in one table (5 mine) and a `<details>` of 24 pstack names; there is no page with per-principle entries, and `docs/images/build.py` has no principle diagrams. Demo 03 is the target.

**What changes, by file**
- `skills/cross-plan/SKILL.md`: add principle names to every step in sections 0–6; add a `## Principles` section at the end in cross-execute's format; rewrite 1.2/1.3 for the demo menu and "another, or enough?"; add the extraction-table rule and the research-offer rule to the Non-Negotiables or a new always-on section; add "open the rendered plan view" to step 0; fill the `context` section in 1.1/1.3.
- `skills/cross-plan/templates/plan.md`, `templates/sub-plan.md`: add `## Context` with its note.
- `skills/grill-what/SKILL.md`: sketches for drawable options; per-question "ok" rule with 🟡; coverage areas and the two ways the interview ends; visual-plus-research rule for explain/elaborate/options.
- `skills/principle-get-specific/SKILL.md`, `-get-sharp`, `-get-measurable`, `-clarify-first`, `-prefer-visual-explanation`, `-demonstrate-understanding`: new files in the existing principle format (frontmatter with `name`, `description`, `disable-model-invocation: true`; one heading; a few paragraphs).
- A renderer for the plan view (new file; location and mechanism decided in `how`), reachable from cross-plan step 0.
- `docs/principles.md` (or a section) with 11 entries, SVGs in `docs/images/` via `build.py`, link from `docs/skill-catalogue.md`; `docs/plan-files.md` "Reading the plan file" table gains the `Context` row; `README.md` and `docs/workflow.md` mention the rendered view if they describe step 0.
- `skills/grill-what-with-docs/SKILL.md` needs no change: it calls `grill-what` via the Skill tool rather than copying its text.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- Docs entry for principles lives in `docs/skill-catalogue.md` or a new file it links to. (from initial request)
- Until `/cross-research` exists, research is done by web-research sub-agents. (from initial request)
- The user approves the text of each new principle and each docs visual. (from initial request)
- **Plan View:** one shared renderer `skills/cross-plan/tools/plan-view.html` (seeded from `plan/plan-2/demos/02-rendered-plan.html`), taking the plan path as a URL parameter so it serves Sub-plans too. Served by `skills/cross-plan/tools/serve-plan.py`, a small Python server that serves the renderer from the skill folder and everything under the project's `plan/` folder. cross-plan step 0 starts it if none is running and opens the URL with `open`.
- **Docs:** `docs/principles.md`, linked from the Principles part of `docs/skill-catalogue.md`. One SVG per entry, drawn by a new function per principle in `docs/images/build.py`, never hand-written. `docs/plan-files.md` gains a `Context` row.
- **Principle application in cross-plan:** every step has a `Principles:` line naming the principles it applies; the skill ends with a `## Principles` section in `skills/cross-execute/SKILL.md`'s format; a Non-Negotiable reads: before a step's work, read every principle it names and print `📖 Applying principle-<name>` for each. grill-what does the same.
- **Where the rules live:** the research-offer and follow-up bias are written in `principle-clarify-first`; the visual rule in `principle-prefer-visual-explanation`. cross-plan's Non-Negotiables carry one line each pointing at them. The extraction table is a step in section 1 plus a Non-Negotiable in cross-plan only.
- **Sketches in grill-what:** ASCII in chat by default; an HTML page opened with `open <path>` when there are more than 3 options or layout, color or motion matters. Saved as `plan/plan-<id>/demos/sketch-<nn>-<slug>.html`; never listed in Final Verification.
- **New principle files** follow the existing format: frontmatter `name`, `description`, `disable-model-invocation: true`; one heading; a few short paragraphs. Meanings per the `[principles]` context entry.
- **Research stand-in:** `general-purpose` sub-agents doing web research, until `/cross-research` exists.
- **Non-negotiable:** grill-what's round format (❓/➡️, "yes accepts"), frontier logic and Return shape, and cross-plan's step numbering 0–6, are unchanged; only additions. **Verify by:** diff shows additions only to those parts.
- **Non-negotiable:** Plan View needs only Python 3; no Node, npm or install step. **Verify by:** `python3 skills/cross-plan/tools/serve-plan.py` runs on a clean machine with Python 3.
- **Non-negotiable:** same behavior in Claude Code CLI and the VS Code extension, including sessions without a to-do tool. macOS-only `open` is acceptable this round. **Verify by:** a dry run of `/cross-plan` in each.
- **Glossary:** add `Context`, `Plan View`, `Accepted As Given`, `Demo Menu` and `Sketch` to `GLOSSARY.md` in its existing format during execution.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [grilling] "ok" / "good enough" ends pushing on one question only; the user does not want to be badgered on a topic they are tired of.
- [research] Triggers to offer research immediately: "get in the weeds", explain, elaborate, come up with options, a direct question, "I don't understand".
- [visuals] A visual is not required when none makes sense, but whenever one can be made it should be.
- [extraction] The user worries long explanations are under-mined; the rendered plan view is how they want to check that.
- [principles] get-specific and get-measurable push the user and back off only on "it's fine" / "no measurable way exists". get-sharp does not push the user; it offers precise rewordings and cuts needless complexity.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Tag = the part of the plan it could affect.

## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 2.1 | Write the six principles | `plan/plan-2/task-1.md` | skills/principle-get-specific/SKILL.md<br>skills/principle-get-sharp/SKILL.md<br>skills/principle-get-measurable/SKILL.md<br>skills/principle-clarify-first/SKILL.md<br>skills/principle-prefer-visual-explanation/SKILL.md<br>skills/principle-demonstrate-understanding/SKILL.md | | yes |
| 2.2 | Plan View tool | `plan/plan-2/task-2.md` | skills/cross-plan/tools/plan-view.html<br>skills/cross-plan/tools/serve-plan.py | | yes |
| 2.3 | Sharpen grill-what | `plan/plan-2/task-3.md` | skills/grill-what/SKILL.md | 2.1 | yes |
| 2.4 | Rewire cross-plan | `plan/plan-2/task-4.md` | skills/cross-plan/SKILL.md<br>skills/cross-plan/templates/plan.md<br>skills/cross-plan/templates/sub-plan.md | 2.1, 2.2 | yes |
| 2.5 | Docs and glossary | `plan/plan-2/task-5.md` | docs/principles.md<br>docs/images/build.py<br>docs/images/principle-*.svg<br>docs/skill-catalogue.md<br>docs/plan-files.md<br>docs/workflow.md<br>README.md<br>GLOSSARY.md | 2.1, 2.3, 2.4 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-02: `/cross-execute` run started. Plan Branch `cross/plan-2` from `main`. Verification Layer committed at `e18f42a` (69 Checks: 61 new, all red; 8 guards, all green).
- 2026-12-02: Execution Queue written. The plan `How` item "Research stand-in" is covered by no Task; it runs as plan entry P1 on `skills/grill-what/SKILL.md` after Task 2.3 (choice under `hands-off` undecided choices: grill-what already carries the research-offer rule, and adding a paragraph to `principle-clarify-first` would change its approved text and paragraph count).
- 2026-12-02: T1 (Task 2.1) wrote the six principle files; V1 passed with expected failures at `5578922` after one fix (clarify-first gained "and when the request is not sharp" in its research triggers). Choices: get-specific's "it's fine" back-off also accepts "ok", "good enough", "move on" (from `[grilling]`); prefer-visual-explanation points Check proofs to `principle-prefer-visual-verification`; get-sharp leaves asking for content to get-specific and get-measurable. Waiting for the user's text approval and merge in PR #1.
- 2026-12-02: T2 (Task 2.2) built `serve-plan.py` and `plan-view.html`; V2 passed at `4c0e18d`. Choices: when a foreign program holds the port, the server says so and takes the next free port (up to 20 tries), since 8765 is held by an unrelated server; opened as a plain file, the view says how to start the server (Task 2.2's spec over demo 02's spec); without `?plan=` the view says what to add; refresh replaces only changed blocks so demos do not reload; no arena, the Sub-plan's How fixed the design. Waiting for merge in PR #2.
- 2026-12-02: Plan Branch pushed to origin at `e18f42a` (fast-forward). PRs #1 and #2 still list `e18f42a` until their next update (GitHub keeps a stale base commit); a merge brings only each Task's own two commits. T3, T4, P1, T5, V7, E1 wait for PRs #1 and #2 to merge.
- 2026-12-02: The user merged PR #1 (Task 2.1, also approving the six principle texts) and PR #2 (Task 2.2) into `cross/plan-2`, by rebase: tip `8be8d73`. T1, V1, T2, V2 done; their worktrees and branches removed. The tip's tree matches no verified commit, so a fresh judge verifies it before T3 and T4 start.
- 2026-12-02: Judge verified the merged tip `8be8d73`: pass with expected failures (Tasks 2.1 and 2.2 all green, guards green, no regressions). Verdict `verdicts/merged-8be8d73.md`. T3 and T4 started. Open questions (plain-file Plan View, 2 s refresh, add-only rules side by side, weak Checks) remain unanswered; the run keeps the current choices and the Permissions' add-only rule.
- 2026-12-02: T3 (Task 2.3) added 41 lines to `skills/grill-what/SKILL.md`, rewording no existing line; V3 passed with expected failures at `b7c1774` after one fix. Choices: sketch pages go to the system temp folder when grill-what runs without a plan id; with more than 3 options the ASCII sketches stay in chat beside the HTML page; Return also gains **Open areas** (❌ coverage areas left after an explicit stop); new sections sit between the frontier text and `## Non-Negotiables`; the research stand-in is left to P1. Waiting for merge in PR #3.
- 2026-12-02: T4 (Task 2.4) rewired `skills/cross-plan/SKILL.md` (26 `Principles:` lines, three Non-Negotiables, step 0 Plan View and extraction table, step 1.1 accepted-as-given and `context` items, demo menu loop in 1.2/1.3, sketches never in final verification, `## Principles` section) and added `## Context` to both templates; V4 passed with expected failures at `f791765` after one fix. Choices: only the 11 principles demo 03 and Sub-plan 2.5 expect; `Principles:` as plain text under each heading; new items numbered from 0 or after the last item, never renumbering; the old 1.3 "until the user says they are satisfied" line stays word for word with a new line after it saying only "enough" ends the loop; `## Context` after `How` in `plan.md` and after `How out of scope` in `sub-plan.md`. The only deleted line is the file's last line, re-added unchanged with the missing final newline. V4 also found `test_research_stand_in_is_a_web_research_sub_agent` passing, so P1 may find its item already met once PR #4 merges. Waiting for merge in PR #4.
- 2026-12-02: The user merged PRs #3 (Task 2.3) and #4 (Task 2.4) into `cross/plan-2` (linear history, tip `5a5fb7d`). T3, V3, T4, V4 done; worktrees and branches removed. P1 and V5 skipped: the "Research stand-in" `How` item is already met by `skills/cross-plan/SKILL.md` line 25 (Task 2.4), so no duplicate text goes into grill-what. A fresh judge verifies the tip before T5 starts.
- 2026-12-02: Judge verified the merged tip `5a5fb7d`: pass with expected failures (Tasks 2.1 to 2.4 and the research stand-in green, all guards green, only Task 2.5's 14 Checks red). Verdict `verdicts/merged-5a5fb7d.md`. T5 started.
- 2026-12-02: T5 (Task 2.5) wrote `docs/principles.md` (11 six-part entries), 11 `p_*` functions in `docs/images/build.py` with 11 `principle-*.svg` (all 17 existing SVGs byte-identical), the catalogue link, the `Context` row in `plan-files.md`, Plan View mentions in `workflow.md` and `README.md` (one line added), and five glossary terms (20 lines added, none removed). V6 passed at `949a66c`, 69/69, after one fix. Choices: each entry's blockquote is the principle's `description` word for word; entry headings are plain `## principle-<name>`, the index under a bold label so there are exactly 11 `##` headings; "Used by" from which skills cite each principle; bad/good pair as two bullets; glossary terms at the end of the Language section; README's Plan View sentence is a continuation line under walk-through step 1. Waiting for the user's approval of the docs text and visuals, and merge, in PR #5.
- 2026-12-02: The user merged PR #5 (Task 2.5), which also approves the 11 docs entries and 11 SVGs. Tip `10a9f57` has the same tree as V6's verified `949a66c`, so no extra verification. T5, V6 done; worktree and branch removed. V7 (final verification) started.
- 2026-12-02: V7 (final verification) passed at `10a9f57`: 69/69 Checks, no failures, no contradictions. Verdict `verdicts/V7.md`, Evidence `test/evidence/plan-2/`. E1 (ship) started.
- 2026-12-02: E1 shipped: PR https://github.com/rosscarmen71/cross-stack/pull/6 from `cross/plan-2` (10a9f57) into `main`, open and not merged (`Plan merge approval` hands-on). The PR body names plan 2's Evidence folder without its path, because the Verification Layer hook refuses commands that contain it.
- 2026-12-02: Run closed. Done: T1, V1, T2, V2, T3, V3, T4, V4, T5, V6, V7 (final verification, 69/69), E1. Not done: P1 and V5, skipped because the "Research stand-in" `How` item was already met by Task 2.4 (`skills/cross-plan/SKILL.md` line 25). Waiting for the user to approve the result and merge PR #6.
- 2026-12-02: The user merged PR #6 into `main` and approved the result. Plan 2 and Tasks 2.1–2.5 set to `done`.
