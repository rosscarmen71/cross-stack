# Plan: Replay past decisions: test the design philosophy against the calls already made

**id:** 10  ·  **Date:** 2026-12-03  ·  **Status:** writing in progress

**depends-on plans:** 6, 7, 8, 9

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
Give `/cross-design` a third mode, **replay**, that tests the design philosophy from plan 8 against decisions this project already made:
1. **Blind Cases.** For each ADR the user picks, replay restates each question the ADR settled as a Blind Case: a neutral problem and every option for that question, the chosen one included, under letters and in the same shape, with nothing that shows which was chosen. The user approves each Blind Case once; after that it is reused.
2. **A fresh agent decides.** A sub-agent that can read only one Blind Case, `principle-deep-modules`, `docs/adr/0013-smallest-change-inside-a-module-deep-at-the-seams.md` and the glossary entries that principle uses picks one option, or "none of these", and names the rule that decided it. Each case is replayed 3 times and the majority pick counts.
3. **Compare and decide.** Each case comes out Agree, Disagree or Unclear against the ADR's real decision. On a Disagree the user chooses: the rule needs work, the old call is worth reopening, or neither. Replay records the choice in its report and changes nothing else.
4. **First run on this repo:** ADRs 0009, 0010 and 0011.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** Not given yet; to be filled in when `/cross-plan` picks this plan up (step 1.1).
- **Why this result:** Not given yet.
- **Why this approach:** Not given yet.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Changing `principle-deep-modules`, `docs/adr/0013-smallest-change-inside-a-module-deep-at-the-seams.md` or any other ADR because of a replay result; replay only reports.
- Editing plans 1–9.
- Renumbering the two ADRs that share the number 0013; replay names ADRs by file name.
- Replaying ADRs that have no `## Considered Options` section (today `docs/adr/0012-plan-dependencies-are-enforced-when-cross-execute-runs.md` and `docs/adr/0013-smallest-change-inside-a-module-deep-at-the-seams.md`).
- Building `cross-eval`, `cross-map` or `cross-mode`.
- Any change to `skills/third-party/matt_pocock/`.
- Checks that run replay on every commit; replay runs only when the user asks for it.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- None given yet.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.





## Final State
`/cross-design` has three modes: audit, design-first and replay. Replay lists the ADRs that have a `## Considered Options` section, asks which to replay, and builds or reuses a user-approved Blind Case for each question those ADRs settled, saved in `docs/design/replay/`. Fresh sub-agents, each able to read only its case, `principle-deep-modules`, `docs/adr/0013-smallest-change-inside-a-module-deep-at-the-seams.md` and the glossary entries that principle uses, replay each case 3 times. A report shows each case as Agree, Disagree or Unclear, with the rule the agent named and the user's choice on every Disagree. `GLOSSARY.md` defines Replay and Blind Case, and `docs/skill-catalogue.md` names the new mode. Approved Blind Cases exist for ADRs 0009, 0010 and 0011.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
**Demos:** none yet. They are to be built with the user when `/cross-plan` picks this plan up, before the status moves to `draft`. Until they are approved, `how`, the Road Map and the Sub-plans below are proposals.

**Rules:**
1. **Third mode.** `skills/cross-design/SKILL.md` offers replay beside audit and design-first and runs `skills/cross-design/playbooks/replay.md` for it. `SKILL.md` names the playbook and does not repeat its steps.
2. **Which ADRs.** Replay lists every file in `docs/adr/` that has a `## Considered Options` section, named by file name, and asks which to replay; it builds nothing until the user picks. An ADR without that section is listed as "not replayable: no Considered Options".
3. **Blind Case shape.** One question per case. An ADR whose decision settles several questions gives one case per question, and each Considered Option goes into the case for the question it answers. A case has `**Problem:**` (two to four neutral sentences) and `**Options:**` (A, B, C…, the ADR's answer to that question and each Considered Option for it). Every option is written in the same shape and length, with no reasons for or against. The case never uses the ADR's title or a decision marker such as "we chose", "because" or "instead". The order of the options is shuffled once and recorded in `key.md`.
4. **Neutral names.** Blind Cases are saved as `docs/design/replay/case-<nn>.md`. Only `docs/design/replay/key.md` maps a case to its ADR file name and its question.
5. **Approved once.** Before first use, each Blind Case is shown to the user with "Approve this Blind Case? It must not hint at which option the ADR chose. (yes/no)". It is used only after yes. A "no" is answered with a request for what gives it away, then the case is rewritten and asked again. An approved case is reused on later runs without asking. The approval is a step of the replay mode itself, not a Run Setting.
6. **Answer key apart.** Which letter each case's ADR chose is kept only in `key.md`, which no replay sub-agent can read.
7. **Fresh agent, sealed inputs.** Each replay sub-agent works in a new temp folder holding only: the case text, `skills/principle-deep-modules/SKILL.md`, `docs/adr/0013-smallest-change-inside-a-module-deep-at-the-seams.md`, and the `GLOSSARY.md` entries for Module, Interface, Deep Module, Shallow Module, Seam, Adapter, Leverage, Locality and Foundation Change. It starts with no user-level or project skills and no memory loaded, and its only tool reads files in that folder, because the repo's skills are linked into `~/.claude/skills` and their descriptions would show the answers. It answers with one letter, or "none of these" plus one line saying what it would do instead, and one line naming the rule that decided it. It uses the parent model.
8. **Three runs, majority.** Each case is replayed by 3 fresh sub-agents. The majority answer is the pick. With no majority the result is Unclear.
9. **Results.** Agree when the pick matches the key. Disagree when it is another letter or "none of these". Unclear as in rule 8. The report shows, per case: case name, ADR file name, the ADR's letter, the 3 picks, the result and the rule named.
10. **On a Disagree.** The user is asked once per Disagree: "The rule needs work, the old call is worth reopening, or neither? (rule/reopen/neither)", with a one-line reason. "reopen" is written with plan 8's callout, "contradicts ADR-00xx, but worth reopening because…", where ADR-00xx is the ADR's file name. The choice and reason go into the report only. "rule" ends with an offer of `/cross-plan` for a change to the principle; "reopen" ends with an offer of an audit on that area. Both are offers only.
11. **Report.** A replay run writes a self-contained HTML report in the system temp folder, using the page layout `skills/cross-design/playbooks/report.md` describes, with a "Replay" section only.
12. **Glossary and docs.** `GLOSSARY.md` defines **Replay** and **Blind Case** in its own format (term, definition, `_Avoid_:` line). The `/cross-design` row of `docs/skill-catalogue.md` names the replay mode.
13. **Proof cases.**
    - (a) Replay on ADRs 0009, 0010 and 0011, each case approved, gives a result for every case and a report.
    - (b) Replay on a project whose `docs/adr/` has no `## Considered Options` section says "nothing to replay" and writes nothing.
    - (c) A Blind Case with the chosen option's reasons or a decision marker left in ("we chose…") is caught by the rule 3 check before it is shown to the user.
    - (d) A replay sub-agent that tries to read a file outside its temp folder, or that has any skill or memory loaded, fails the run, as its transcript shows.

**Non-negotiables (what):**
- **NN · Blind means blind.** No replay sub-agent reads any file outside its temp folder (no other ADR, no `key.md`, no plan, skill or doc file) or starts with any skill or memory loaded. **Verify by:** the tool calls and loaded context in the transcripts of proof case 13a.
- **NN · Replay only reports.** A replay run changes no ADR, principle, plan, skill or product code. The only files it may add or change are in `docs/design/replay/`. **Verify by:** `git status` after proof case 13a.
- **NN · Nothing used before approval.** No Blind Case is replayed before the user's yes on it. **Verify by:** in the proof case 13a transcript, every case's approval comes before its first replay.
- **NN · No speeches.** Each pick comes with one line, not an essay. **Verify by:** line count of each answer in the proof case 13a transcripts.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.





## Current Delta
- **Gap 1 · Nothing tests the philosophy against past calls.** Plan 8's proof cases (rule 13) test `/cross-design` and `/cross-plan` on new requests and on an audit of this repo. None checks whether `principle-deep-modules` and `docs/adr/0013-smallest-change-inside-a-module-deep-at-the-seams.md` would have made the decisions already recorded in `docs/adr/`. Plan 8's audit demo (`plan/plan-8/demos/01-cross-design-session.html`) already marks ADR 0011 as worth reopening, so a disagreement can point at the old call as well as at the rule. This is not an out-of-sample test: ADR 0011 came out of plan 6, which also writes `principle-deep-modules`, and `docs/adr/0013-smallest-change-inside-a-module-deep-at-the-seams.md` was written knowing these ADRs. Plan 7 (Task 7.1) also recopies `arena` and `interrogate` and removes their `disable-model-invocation: true`, so by the time replay runs, ADR 0011's premise that an agent cannot call `/arena` no longer holds; a Disagree on a case from that ADR may reflect that change rather than the principle, and the report says so.
- **Gap 2 · `/cross-design` has two modes.** After plan 8 (Task 8.2), `skills/cross-design/` holds `SKILL.md` and the playbooks `audit.md`, `design-first.md` and `report.md`. There is no replay mode. Plan 8's `SKILL.md` says a run ends at an approved Design, may change only a saved Design, `GLOSSARY.md` and an ADR, and ends by offering `/cross-plan`; replay does none of these. Today git tracks no file in `skills/cross-design/`.
- **Gap 3 · The ADRs.** `docs/adr/` has 16 files. 14 have a `## Considered Options` section; `0012-plan-dependencies-are-enforced-when-cross-execute-runs.md` and `0013-smallest-change-inside-a-module-deep-at-the-seams.md` do not. Two files share the number 0013 (`0013-smallest-change-inside-a-module-deep-at-the-seams.md` and `0013-the-run-record-is-the-seam-between-a-layer-and-its-view.md`), so a number alone does not name one ADR.
- **Gap 4 · ADRs give the answer away.** Each ADR's file name and title state its decision (for example `0010-building-to-learn-lives-in-cross-prototype-not-research.md`). Its one opening paragraph states the decision with its reasons, and each Considered Option carries its downside. Many decisions settle several questions at once, and each Considered Option answers only one of them, so the decision is the only option that answers all. An ADR cannot be shown to the replay agent as it is.
- **Gap 5 · The glossary and the repo give the answer away.** `GLOSSARY.md` defines Link Checker, Prototype and Best-Option Filter in terms of the choices ADRs 0009, 0010 and 0011 made (its Output Type entry still lists `prototypes`, the option ADR 0010 dropped), and the skills and docs in this repo show those choices in use. The replay agent can be given neither the whole glossary nor the repo.
- **Gap 6 · No home for Blind Cases.** `docs/design/` does not exist yet. Plan 8 saves a Design made on its own to `docs/design/<name>.md`.
- **Gap 7 · Docs.** `GLOSSARY.md` defines Design but not Replay or Blind Case. `docs/skill-catalogue.md` gets a `/cross-design` row from plan 8 (Task 8.6) that names audit and design-first only.
- **Proof runs.** Plan 8's `permissions` say that nothing a `/cross-design` proof run writes on this repo may stay. Task 10.3 keeps its approved Blind Cases and `key.md`, so it needs the user's word on whether they stay.
- **Verification Layer conflicts.** Plan 8's rule 8 and its "`/cross-design` never changes product code" non-negotiable allow only a saved Design, `GLOSSARY.md` and an ADR to change after a run; a replay run writes in `docs/design/replay/`. Checks from plans 6, 7, 8 and 9 that pin `skills/cross-design/`, `GLOSSARY.md` or `docs/skill-catalogue.md` may also fail on this plan's edits. Which Checks these are is filled in once plans 8 and 9 have run.
- **Sequencing.** Plan 6 (Task 6.1) creates `principle-deep-modules`; plan 8 (Tasks 8.1, 8.2, 8.6) strengthens it, writes `/cross-design` and adds its docs row. Plans 6, 7, 8 and 9 all change `docs/skill-catalogue.md`.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.





## How 
- Plan 10 depends on plans 6, 7, 8 and 9 and runs only once all four are `done`. (sequencing)
- Replay is a third mode of `/cross-design`, not a new skill: one deeper module rather than another shallow one. (gap 2)
- Write the replay steps in a new playbook, `skills/cross-design/playbooks/replay.md`. In `skills/cross-design/SKILL.md`, change only the lines that list the modes, pick a playbook, and state what a run may change and how it ends, so that they also cover replay. (gap 2)
- Name every ADR by its file name, never by number alone. (gap 3)
- Build each Blind Case by splitting the ADR's decision into the questions it settles and rewriting each in neutral words; check it against rule 3 before showing it to the user. (gap 4)
- Seal each replay sub-agent in a temp folder that holds only its inputs, with only the glossary entries `principle-deep-modules` uses. (gap 5)
- Save Blind Cases and `key.md` under `docs/design/replay/`, beside plan 8's saved Designs. (gap 6)
- Reuse the page layout of `skills/cross-design/playbooks/report.md` for the replay report; no second layout. (gap 2)
- Add Replay and Blind Case to `GLOSSARY.md`, and name the replay mode in the `/cross-design` row of `docs/skill-catalogue.md`. (gap 7)
- A Verification Handler narrows any Check that the delta's conflicts name to allow exactly plan 10's edits; none is removed. (Verification Layer conflicts)
- **NN · Minimal edits.** In `skills/cross-design/SKILL.md` and `report.md`, only the lines named above and the new Replay section change. **Verify by:** `git diff` of each file against the plan's start.
- **NN · Guards narrowed, never removed.** Every Check that pins these files still exists and still fails on any edit outside plan 10's. **Verify by:** each is listed as changed in the Coverage Map.
- **NN · Nothing installed, no internet.** No new package or lock file, and the report makes no external request. **Verify by:** the diff has no dependency files; `report.md` has no `http` reference.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.





## Context
- None given yet.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.





## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 10.1 | Write the replay mode | `plan/plan-10/task-1.md` | `skills/cross-design/SKILL.md`<br>`skills/cross-design/playbooks/replay.md`<br>`skills/cross-design/playbooks/report.md` |  | no |
| 10.2 | Glossary and docs name replay | `plan/plan-10/task-2.md` | `GLOSSARY.md`<br>`docs/skill-catalogue.md` | 10.1 | yes |
| 10.3 | First Blind Cases | `plan/plan-10/task-3.md` | `docs/design/replay/case-<nn>.md`, one file per approved case (seven proposed: `case-01.md` to `case-07.md`)<br>`docs/design/replay/key.md` | 10.1 | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
