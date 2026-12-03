---
name: cross-prototype
description: Build scrappy prototypes with code that actually runs, showing one or more ways how a result could be built, after asking a person first, then revise them with the person and offer to save the approved one into a plan or the project's prototypes/ folder. Takes a demo as the fixed what, or finds the what with /grill-what. Use when someone says "prototype", "try it", "build a quick version", "how could we build", "show me options in code" or "spike".
disable-model-invocation: false
---

# Cross Prototype

Put this file's absolute path in every prompt to an agent that you want to use this stack. The agent definitions live at `../../agents/<name>/AGENT.md` from this file's real location, and are installed in `~/.claude/agents/`. The playbooks live at `./playbooks/` and the README template at `./templates/prototype-readme.md`, beside this file.

**Principles:** `principle-clarify-first`, `principle-exhaust-the-design-space`, `principle-prefer-visual-explanation`, `principle-demonstrate-understanding`, `principle-laziness-protocol`. Before step 1, read each of these five in full (`../principle-<name>/SKILL.md`) and print one line for each: `📖 Applying principle-clarify-first`, `📖 Applying principle-exhaust-the-design-space`, `📖 Applying principle-prefer-visual-explanation`, `📖 Applying principle-demonstrate-understanding`, `📖 Applying principle-laziness-protocol`. They hold in every step.

## Goal

Show, with code that runs, one or more ways **how** a result could be built. Settle the what first (a given demo fixes it; with no demo, `/grill-what` finds it), have the Prototype Agent (`cross-prototype-chef`) look up the usual approaches and propose options, ask a person before anything is built, build and revise the options with the person until they give a verdict, and after every approval ask whether and where to save. This skill itself only asks the person, runs the loop, saves and edits the plan. The Prototype Agent proposes, builds and revises in the background (ADR 0010).

## Non-Negotiables

* **Every caller gets the same flow.** A person typing `/cross-prototype <anything>`, `/grill-how`, `/grill-how-with-docs` (through `/grill-how`), any skill or agent with a `Caller:` line, and `/cross-execute` all run steps 1–9 as written. The caller changes no path.
* **Ask first.** Nothing is built until a person says yes to the ask-first message of step 4, whoever called it. Before that yes, no file exists in `$TMPDIR/cross-prototype/`: the scratch folder is created only by the build. The first yes (to an offer, or typing `/cross-prototype`) covers only the lookup of usual approaches; the ask-first yes covers the build. When the caller is an agent, the question still goes to a person: `/cross-execute` pauses its run to ask.
* **The ask-first message** names each option, what is REAL and what is DUMMY in it, its size estimate, one line on why that number of options, any new dependency, and offers the answers yes / no / change.
* **A given demo's what is never changed.** The demo file is never edited. A conflict between the demo and an option is raised to the person, never resolved silently.
* **Prototype code never goes into the project's real source.** The Prototype Agent writes only in `$TMPDIR/cross-prototype/<slug>/`, outside the project. Saved copies go only to a `prototypes/` folder (`plan/plan-<id>/prototypes/` or `prototypes/` at the project root). A running option may read real project files but never writes to them.
* **Every option runs, and the decided part is REAL.** An option where nothing runs is never presented. The README marks every part REAL or DUMMY. Each option produces output when possible, and visual output when possible; a comparison of algorithms may be code only. Each option has a one-line run command.
* **Size limit (hard).** Unless the person asked for more in this run, each option is at most 600 non-blank code lines and at most 5 files, counted across its code files, excluding `README.md` and sample data. The size is estimated in the ask-first message and reported after every build and revision.
* **Option folders** are named `option-<letter>-<slug>/`, lettered `a`, `b`, `c`… in ask-first order.
* **The save question follows every approval**, every time, including outside a plan, with exactly four answers in this order: current plan, another plan, project `prototypes/`, don't save. It is not asked when every option is rejected.
* **Only the picked plan is edited**, and only by appending to its `how` list. No other plan, no other field, no demo.
* **Never calls `/cross-research`.** The usual approaches are looked up by the Prototype Agent itself, and pasted context is never sent verbatim in a web query.
* **Only installed tools and CDN scripts.** Any new package, API key or external service is named in the ask-first message and covered by its yes, and is installed only into the scratch folder, never globally.

## Input

A call is a few labelled lines. Only these four labels exist:

* `Caller:` the name of the calling skill or agent, for agents only, and always the first line. No `Caller:` line means a person called it.
* `Request:` the how question to prototype. Required. A person typing `/cross-prototype <anything>` gives `<anything>` as the `Request:`.
* `Demo:` one or more demo paths that fix the what. Optional.
* `Context:` the caller's context, pasted in as text: the plan goal, the question being discussed, decisions so far. Optional.

There is no `Save:` or `Outputs:` label: saving is always asked in step 7.

Example of an agent caller:

```
Caller: grill-how
Request: How does the Plan View learn that the plan file changed?
Demo: plan/plan-5/demos/01-live-refresh.html
Context: step 3 of /cross-plan for plan 5; the page must refresh within about 1 s of the file changing.
```

## Output

The options, shown to the person in step 6, and the person's verdict. When the person approves and saves:

```
plan/plan-<id>/prototypes/          ← or prototypes/ at the project root
└── <nn>-<slug>/
    ├── README.md                   ← from templates/prototype-readme.md, Verdict filled in
    ├── option-a-<slug>/
    └── option-b-<slug>/            ← every option, the unpicked ones too
```

`<nn>` is the next free two-digit number in that `prototypes/` folder, starting at `01`. `<slug>` is the first few words of the question, lowercase, joined by `-`. For an agent caller, this skill's return text is the verdict (the picked option and why, or "all rejected"), the saved folder or "not saved", and any `how` lines added.

## 1. Take The Input

GOALS:
* Read the four labels, and stop early on a missing request.

STEPS:
1. **Copy steps 1–9 of this skill into the to-do list tool** before doing anything else, and keep it updated as you go.
2. **Read the labels.** Note the caller (`Caller:` first line, or a person), the `Request:`, any `Demo:` paths and the `Context:`.
3. **No request, stop.** If there is no `Request:` line, or it is empty, say "`Request:` is required" and run no later step.

## 2. Settle The What

GOALS:
* Know exactly what the prototype must do before any approach is looked at, so only the how is prototyped.

STEPS:
1. **A demo is given.** Open every `Demo:` path and its `.spec.md` when there is one. The demo fixes the what. Skip `/grill-what`. Never edit the demo, and never change the what it shows.
2. **A demo is missing or unclear.** If a referenced demo does not exist, or it is unclear which demo or which part of it is meant, stop and ask the person which demo was meant: "I can't find that demo; which did you mean?" Build nothing, and start no Prototype Agent, until the person answers.
3. **No demo.** Run `/grill-what` on the request with the person. Its result is the what. It is written into the prototype's README (`## What`) only, never into a plan or a demo.
4. **Pick the slug and the scratch folder:** `$TMPDIR/cross-prototype/<slug>/`, with `<slug>` from the question. If that folder already exists, add `-2`, `-3`…

## 3. Propose

GOALS:
* Have the Prototype Agent propose options, without building anything. When the person asks for options, or when the usual way is unknown, it first looks up how this is typically built, so the options are good recommendations.

STEPS:
1. **Build the brief**, inline, with exactly five items in this order:
   1. **The Request**, as the caller wrote it.
   2. **The what:** the absolute demo paths, or the `/grill-what` result pasted in.
   3. **The Context**, pasted in as text, or "none". Never paths to explore.
   4. **The scratch folder**, as an absolute path.
   5. **The absolute paths** to this file, `playbooks/shape-logic.md`, `playbooks/shape-visual.md` and `templates/prototype-readme.md`, resolved from this file's folder.
2. **Start `cross-prototype-chef` once, as a background agent**, with the brief as its whole prompt and the phase PROPOSE. Keep its id: every later phase resumes the same agent with SendMessage. Never call `/cross-research`, and do not look anything up on its behalf.
3. **When it reports an incomplete brief**, fix the missing item and start a fresh `cross-prototype-chef` with the full brief.
4. **When it reports a question or a conflict with the demo**, ask the person, then resume it with the answer.

## 4. Ask First

GOALS:
* Get a person's yes to a concrete list of options before anything is built.

STEPS:
1. **Show the approaches considered**: every usual approach found, with its rough size (S/M/L) and any drawback, and which ones are proposed.
2. **Ask first, in one message**, that holds:
   * each option to build, by letter and name;
   * what is REAL and what is DUMMY in each;
   * its size estimate in non-blank code lines and files (at most 600 lines and 5 files unless the person asks for more);
   * one line on why that number of options;
   * every new package, API key or external service it needs, or "no new dependencies";
   * the answers: **yes / no / change**.

   For example: "2 options: A polling (~60 lines, 2 files) and B server-sent events (~90 lines, 2 files). REAL: how the page learns of a change. DUMMY: the plan content. Why 2: they are the only two that fit `serve-plan.py` without a new dependency. Build them? (yes / no / change)"
3. **Wait for a person's answer.** Whoever the caller is, a person answers this message. Build nothing before a yes.
   * **yes:** go to step 5 with the approved list.
   * **change:** the person can add or drop options before the build, change them, or ask for a larger size. Resume the Prototype Agent (PROPOSE) with the change when the estimates must be redone, then ask first again.
   * **no** (or "not now"): nothing is built and nothing is saved. Say so, and go to step 9.

## 5. Build

GOALS:
* Build every approved option, small and running, in the scratch folder only.

STEPS:
1. **Resume the Prototype Agent (BUILD)** with SendMessage and the approved option list: each option's letter, name, REAL and DUMMY parts, and any size the person allowed above the limit.
2. **Check its report** before showing it: every option has a one-line run command, output, its REAL and DUMMY parts, and a size within the limit. An option where nothing runs, or one over the limit the person did not allow, goes back to the Prototype Agent; it is never presented.
3. **Check the project is untouched.** `git status` shows no change made by the build or by running an option.

## 6. Show And Revise

GOALS:
* Let the person see every option working, and revise until they give a verdict.

STEPS:
1. **Show every option.** Open every option that has a page. For each option, paste its run command, a short excerpt of its output, its REAL and DUMMY parts and its size.
2. **Ask for a verdict or a change**: approve one option, reject them all, or ask for a revision.
3. **A revision** (including more real code, a higher fidelity, in one option): resume the Prototype Agent (REVISE) with the request. Only the options named change. Check and show them again as in steps 5.2, 5.3 and 6.1, with each changed option's new size, and ask again.
4. **The loop ends only on the person's explicit verdict:**
   * **Approve an option:** go to step 7.
   * **Reject every option:** say "Nothing kept." Do not ask the save question. Go to step 9.

## 7. Save Question

GOALS:
* After every approval, ask whether and where to save, and save the README and every option there.

STEPS:
1. **Ask the save question** after every approval, every time, including outside a plan, with exactly these four answers in this order:
   1. current plan
   2. another plan
   3. project `prototypes/`
   4. don't save
   
   With no current plan (the run was started outside a plan), still offer all four; on "current plan", say there is none and ask which plan.
2. **don't save:** nothing is saved and no plan file is touched. Go to step 9.
3. **Pick the target.** Current plan or another plan: `plan/plan-<id>/prototypes/` of that plan (ask which plan for "another plan"). Project `prototypes/`: `prototypes/` at the project root, so the prototype is saved to `prototypes/<nn>-<slug>/` at the project root.
4. **Copy** the scratch README and every option folder, the unpicked ones too, to `<target>/<nn>-<slug>/` (that is `plan/plan-<id>/prototypes/<nn>-<slug>/` or `prototypes/<nn>-<slug>/` at the project root), with `<nn>` the next free two-digit number in the target folder, from `01`. Copy no build output or installed dependencies (such as a virtual environment or `node_modules`).
5. **Fill in the README** from `templates/prototype-readme.md`: the question, the demo link (or the `/grill-what` result), the caller, Approaches considered, the Options table, and the Verdict (the pick and the person's reason). The Plan link line is filled in step 8, or `none`.
6. **Project `prototypes/`:** no plan file is touched. Skip step 8.

## 8. Link Or Specs

GOALS:
* Connect the picked plan's `how` to the saved prototype, editing nothing else.

STEPS:
1. **Ask "link or specs?"** and show a draft of both `how` texts.
   * **Link:** one `how` line that points to the saved folder.
   * **Specs:** `how` lines drawn from the picked option, each one a requirement for the real build, and each naming the saved `prototypes/<nn>-<slug>` folder and the option it comes from.
2. **Append** the chosen lines to the end of the picked plan's `how` list, each ending `(from prototype plan/plan-<id>/prototypes/<nn>-<slug>, option <X>)`. Never edit another line, another field, another plan or a demo.
3. **Set the README's** `Plan link:` to `link` or `specs`.

## 9. Clean Up And Return

GOALS:
* Leave nothing behind when nothing is kept, and tell the caller the verdict.

STEPS:
1. **When nothing is kept** (the ask-first answer was no, every option was rejected, or the answer was "don't save"), delete the scratch folder `$TMPDIR/cross-prototype/<slug>/`, and say that nothing was kept.
2. **Return.** To a person, in one line: the verdict and the saved folder, or that nothing was kept. To an agent caller, as this skill's return text: the verdict, the saved folder or "not saved", and any `how` lines added.
