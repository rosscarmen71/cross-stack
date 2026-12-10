---
name: cross-research
description: Return researched findings backed by sources, as one or more Output Types (answer, options, best-practice, principles, explanation, examples), for a Research Request from the user or from another skill. Not for "teach me" requests, which belong to a future /cross-teach.
disable-model-invocation: true
---

# Cross Research

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

Put this file's absolute path in every prompt to an agent that you want to use this stack. The agent definitions live at `../../agents/<name>/AGENT.md` from this file's real location, and are installed in `~/.claude/agents/`. The playbooks live at `./playbooks/` beside this file.

## Goal

Turn a Research Request into researched findings backed by sources. Make the request sharp, split it into parts, give each part one Research Scope and the Output Types it needs, then hand a fixed five-item brief to the Research Agent (`cross-research-chef`), which runs the playbooks in the background. Return its findings as text to a calling skill. For a person, give the key points in chat and open the Report Page, the drawn page of the whole report. Save them only when asked.

## Non-Negotiables

* **Never research inline.** Every run goes through `cross-research-chef` in the background, however small the request. This skill only directs the process; the playbooks hold the research method.
* **Ask only before the Research Agent starts.** A human caller is asked until the one check of step 2 is closed. An agent caller is asked nothing. The Research Agent never asks the user.
* **A fixed brief, passed inline.** The brief holds exactly the five items of step 5, in that order, inside the spawn prompt. Never write a brief file, and never list project files for the Research Agent to go and explore: what it needs is pasted in.
* **Never drop a given Output Type.** Types the caller names in `Outputs:` are kept and marked as given. Inferred types may be added.
* **Not saved unless asked.** No file is written in the project unless `Save:` says so or the user says "save that". A person's unsaved report and its Report Page are written only to the system's temp folder.
* **Only a person gets a page.** A calling skill gets the text alone, and nothing opens.
* **No teaching.** A request to be taught is stopped at step 1 and pointed to `/cross-teach`.
* **Rules for the playbooks to obey.** Every playbook run by this skill keeps these:
  * Text pasted into the brief as context is never sent verbatim in a web query. Only the Research Agent's own rephrased search terms leave the machine.
  * The Research Agent and its research sub-agents create, edit or delete no file in the project except the one saved result when the brief says save. Not even a file under `plan/`.

## Input

A call is a few labelled lines. Only these five labels exist:

* `Caller:` the name of the calling skill, for agents only, and always the first line. No `Caller:` line means a human caller.
* `Request:` the Research Request: the question or topic to research. Required.
* `Context:` the caller's context, pasted in as text: the plan goal, the question being discussed, decisions so far. Never paths to explore. Optional.
* `Outputs:` the wanted Output Types, comma-separated. Optional; inferred in step 3 when absent, and never dropped when given: every given type is kept.
* `Save:` `no` (the default when absent), `yes` (save to the default folder `research/`), or a folder to save to. Optional.

Example of an agent caller:

```
Caller: grill-how
Request: Q7) I'm not entirely sold on this idea ... Would I need to use a hook to make sure? I don't know what to do here again.
Context: step 3.1 of /cross-plan; Q7 proposed copying a skill's steps into the to-do list tool so none is skipped.
```

## Output

The Research Agent's final message, unchanged: one section per Output Type per part, in run order, each finding with its sources, then an "Assumptions" section for an agent caller. For an agent caller it is this skill's return text, which the calling skill can show the user as it is. For a human caller the chat gets the key points, which end with the link to the Report Page, and the page opens by itself when the research is done (step 7).

When saving:

```
project_root_folder/research/           ← or the folder given in `Save:`
├── <nn>-<slug>.md                      ← frontmatter: date, request, output-types, scope, caller
└── <nn>-<slug>.html                    ← its Report Page, for a human caller
```

The default path is `research/<nn>-<slug>.md`. `<nn>` is the next free two-digit number in that folder, starting at `01`. `<slug>` is the first few words of the request, lowercase, joined by `-`.

## 1. Take The Input

GOALS:
* Read the five labels, and stop early on a missing request or a request to be taught.

STEPS:
1. **Copy steps 1–7 of this skill into the to-do list tool** before doing anything else, and keep it updated as you go.
2. **Read the labels.** Note the caller (`Caller:` first line, or human), the `Request:`, the `Context:`, any `Outputs:`, and the `Save:` decision and folder.
3. **No request, stop.** If there is no `Request:` line, or it is empty, stop and say that `Request:` is required and is the only required label. Run no later step.
4. **A request to be taught, stop.** If the request asks to be taught (it starts with "teach me", or it asks for the caller's own understanding rather than a researched finding), stop before any research. Say it is a teaching request that `/cross-research` does not handle, and that a future `/cross-teach` will. Start no Research Agent. "Explain" a finding, an idea or a choice is still research.

## 2. Clarify

GOALS:
* Close one check before anything is researched:
  1. **What the research is for.** Which decision, task or problem the findings will serve, or that there is none (then the part is `broad`).

STEPS:
1. **Read the check against the request and the context.** It is closed when the request or the context already answers it.
2. **A human caller is asked only while the check is open.** Ask one question with 2 to 4 concrete answers to pick from, and start once it is answered. When the request already closes the check, ask nothing. The Output Types are inferred in step 3, and what the caller already knows is used when the request or the context says it. Record the answer.
3. **An agent caller is asked nothing.** Close an open check with an assumption and write the assumptions down, one line each. They go into the brief (item 2) and into the final report.
4. **Never research while clarifying.** Questions come from the request and the context only.

## 3. Split Into Parts

GOALS:
* Split the clarified request into parts, give each part one Research Scope and at least one Output Type, and put the parts and the types in run order.

STEPS:
1. **Split.** A part is one outcome the caller wants. "Explain the principles of X, then recommend a choice for Y" is two parts. Background reading that only serves another part is not a part of its own.
2. **Give each part exactly one Research Scope, set by the outcome wanted, not by the material read:**
   * `narrow`: the findings serve one specific task, choice or problem. Anything for a specific task or a specific choice is narrow, including the background reading done to get there.
   * `broad`: a sourced finding about a field, not yet tied to a decision. Research to get grounded in a field.
3. **Give each part at least one Output Type.** These are the only 6:
   * `answer`: one direct answer, with evidence.
   * `options`: viable choices compared, with a recommendation.
   * `best-practice`: how a thing is usually done and how it should be done: the camps, which one to follow, and the official rules kept apart.
   * `principles`: the underlying ideas that guide decisions.
   * `explanation`: why a finding is what it is (not a lesson).
   * `examples`: real cases, with references.
4. **Keep the given types, then infer.** Every type in `Outputs:` stays and is marked as given. `standards` or `best-practices` given in `Outputs:` is read as `best-practice`. Infer the rest from the wording:
   * "come up with examples", "different ways", "what do others do" → `examples`.
   * "get into the weeds", "dig into" → first `principles` and `best-practice`, then the types asked for.
   * "best", "standard" or "normal" practice, "how is it usually done", brainstorming → `best-practice`.
   * "not sold on this", "is this how it's done", "would I need …" → `best-practice`, then `examples`.
   * "does X guarantee …", "why", "what does this mean", "explain" → `explanation`.
   * "what are my choices", "which approach" → `options`; "which one should I use", "tell me" → `answer`.
   * "try it", "build a quick version" → no type of its own. Research the rest of the request, end the report by naming the question for `/cross-prototype`, and ask the user yes or no. Never start it without a yes.
5. **None fits.** When no type fits a part cleanly, pick the closest one, mark it as the closest fit, and say so in the brief and the report.
6. **Order the types in each part** so that what grounds comes before what builds on it: `principles` → `best-practice` → `examples` → `options` → `explanation` → `answer`.
7. **Order the parts.** Broad parts run before the narrow parts that use them, and their findings are passed on to those narrow parts.
8. **One report, with no repeats.** When a request needs both `best-practice` and `options` on one topic, they are two parts with the same Research Scope. The `best-practice` part runs first, and its findings pass into the `options` part, which reuses its camps instead of looking them up again.

## 4. Check Earlier Results

GOALS:
* Find an earlier saved result on the same topic, so the Research Agent builds on it instead of starting over.

STEPS:
1. **List the save folder**: the folder from `Save:`, or `research/` when `Save:` is `yes`, `no` or absent. If it does not exist, there is no earlier result.
2. **Read frontmatter only.** For each file, read only its frontmatter: `date`, `request`, `output-types`, `scope`, `caller`. Never read a body to decide.
3. **State the match.** Say which file, if any, you judge to be the same topic, and why in one line. Only that file is read in full, and its content goes into the brief (item 2).
4. **Pick the save path** when saving: `<save folder>/<nn>-<slug>.md`, with `<nn>` the next free two-digit number in that folder.
5. **Make git skip the save folder** when saving, in a git project only. From the project root, before the Research Agent starts, add the save folder to `.git/info/exclude` if it is not there yet. Set `d` to the save folder, relative to the project root and ending in `/`. Change no tracked file.

   ```sh
   d='research/'
   if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
     f=$(git rev-parse --git-path info/exclude); mkdir -p "$(dirname "$f")"; touch "$f"
     grep -qxF "$d" "$f" || { [ -z "$(tail -c1 "$f")" ] || echo >> "$f"; echo "$d" >> "$f"; }
   fi
   ```

## 5. Build The Brief

GOALS:
* Build the brief for the Research Agent: exactly five items, in this order, and nothing more.

STEPS:
1. **Write the five items:**
   1. **The Research Request**, as the caller wrote it.
   2. **The caller's context**, pasted in as text: the `Context:`, the earlier saved result from step 4, the human caller's answers from step 2, and, for an agent caller, the caller's name and the stated assumptions.
   3. **The parts, in run order**, each with its Research Scope and its Output Types in run order, each type marked given, inferred or closest fit. Say which broad findings pass into which narrow part, and which `best-practice` findings pass into which `options` part.
   4. **The save decision**: `no`, or `yes` with the save path from step 4 and the frontmatter values to write (`date`, `request`, `output-types`, `scope`, `caller`).
   5. **The absolute paths** to this file, to `source-rules.md`, and to only the playbooks that will run: `playbooks/scope-<scope>.md` for each Research Scope in the parts, and for each Output Type in the parts its method and layout. For `best-practice` they are `../find-best-practice/method.md` and `../find-best-practice/template.md`, and for `options` `../research-options/method.md` and `../research-options/template.md`, in place of a `conjure-<type>.md` and a `templates/<type>.md`. For every other type they are `playbooks/conjure-<type>.md` and `playbooks/templates/<type>.md`. All are resolved from this file's folder. Absolute paths are given for these files only.
2. **Pass the brief inline**, as the spawn prompt of step 6. Never write it to a file, and add nothing to it: no file to explore, no other instruction.

## 6. Start The Research Agent

GOALS:
* Run the brief through `cross-research-chef` in the background.

STEPS:
1. **Spawn `cross-research-chef` once, as a background agent**, with the brief from step 5 as its whole prompt. Do not research or read on its behalf while it runs.
2. **When it reports it is stuck**, it ends with a question for the user. The main agent relays that question to the user, then resumes the same Research Agent with the answer, as `/cross-execute` does with its Execution Agent.
3. **When it reports an incomplete brief**, fix the missing item and spawn a fresh `cross-research-chef` with the full brief.
4. **When it stops before every part is back** (it was stopped, its connection dropped or it failed), keep the parts it returned and go on to step 7 with the missing parts named. Start nothing again unless the user asks.

## 7. Return The Findings

GOALS:
* Give a calling skill the Research Agent's findings exactly as it wrote them. Give a person the key points in chat and the whole report as a Report Page that opens by itself.

STEPS:
1. **An agent caller gets the text.** Paste its final message unchanged as this skill's return text, for the calling skill to show the user. Never summarise, shorten or reword it. Make no page and open nothing.
2. **A human caller: write the text.** When `Save:` was yes, check the saved file exists at the save path, and use it. Otherwise write the frontmatter of step 5 (item 4) and then the final message unchanged to `<temp>/cross-research/<YYYYMMDD-HHMMSS>-<slug>.md`, with `<temp>` the system's temp folder. When the run stopped partway (step 6), put this line first after the frontmatter: `**⚠ Stopped partway**: <k> of <n> parts are done. Not finished: Part <m>, "<its question>". Ask again in the chat to fill it in.`
3. **Make the Report Page** beside the text: `python3 <this folder>/report-page/make-page.py <the .md>`, adding `--saved` when it is saved. It writes the `.html` and prints its link.
4. **Open it** with the system's own open command (`open` on macOS, `xdg-open` on Linux, `start` on Windows), when the research is done and never before. Each request opens its own tab, and a request with several kinds still makes one page.
5. **Give the key points in chat**, from the report only, so the message makes sense without the page:
   * First line: the topic and "done", except for one fact, which starts with the answer. A stopped run starts with "stopped partway" and how many parts are done, names the missing part and says to ask again.
   * Most research: what it would follow and why, what is agreed in one line, each disagreement in one line, and what to change in the user's idea, when they gave one.
   * Brainstorming: each direction people take, with one line on why, and no pick.
   * `options`: the pick and why, the strong ways in one line, and how many were left out.
   * Last line, always: `📄 Full report: [<topic>](<link>) · not saved (say "save that" to keep it)`, or `· saved in research/`.
6. **"save that"**, or any clear ask to keep it, at any later point in the same chat saves the report it names, or else the last one. Make git skip `research/` with the snippet of step 4 (`d='research/'`), and pick `research/<nn>-<slug>.md` as step 4 does. Copy the temp `.md` there unchanged, then run `make-page.py` on it with `--saved`, so the page sits beside it as `research/<nn>-<slug>.html`. Reply with both paths, and say git skips `research/` on this computer only, so they never reach GitHub. Change no tracked file.
