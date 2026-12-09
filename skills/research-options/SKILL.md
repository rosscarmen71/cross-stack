---
name: research-options
description: Find the 2 to 4 strongest, really different ways to do one thing, with sources. Gives how each way works, who uses it, when it is good, what it costs and the best thing to read on it, then the ways left out and why, then one pick for the user's case. Checks best practice first when what others do could change the pick.
disable-model-invocation: true
---

# Research Options

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

## Goal

Turn the user's choice into one options report backed by sources. Check the request, then hand a fixed five-item brief to the Research Agent (`cross-research-chef`), which runs `method.md` in the background and lays out the report with `template.md`. Give the key points in chat and open the report as a Report Page, as `/cross-research` step 7 does, and save it only when asked.

Paths below are relative to this file's real location (resolve the symlink first).

## Non-Negotiables

* **Never research inline.** Every run goes through `cross-research-chef` in the background.
* **At most one question before starting.** Ask only when it is unclear what the research is for, or when there is nothing to look up. The Research Agent never asks the user.
* **At most one offer of another skill**, before the research starts. A no runs what was typed, with no second offer in this chat. Never open the other skill without a yes.
* **A fixed brief, passed inline.** Exactly the five items of step 3, in that order, inside the spawn prompt. Never write a brief file, and never list project files for the Research Agent to explore: what it needs is pasted in.
* **Not saved unless asked.** No file is written in the project unless the user said to save it, when asking or later with "save that". Until then the report and its page are only in the system's temp folder. Saved research stays on this computer: `research/` is in `.git/info/exclude`, and no tracked file such as `.gitignore` changes.

## 1. Read The Request

STEPS:
1. **Find the choice to look up.** Take the choice the user typed with the skill's name. With only the name typed, use what the chat is about. When the chat is new, or several things were being discussed, there is nothing to look up yet: ask what to look up, as the one question.
2. **Check what the research is for.** When it is unclear what the findings are for, ask one question with 2 to 4 answers to pick from, and start once answered. Otherwise ask nothing.
3. **Note the request's shape**, for the brief:
   * **What the user needs from the choice**, such as cost, effort or growth, when the request or the chat says.
   * **The Research Scope.** `narrow` when the choice serves one specific task, plan or problem. `broad` when the user wants to know the ways a field does it, with no case yet.
4. **Offer a better-fitting skill once.** When the request is not one choice between ways to do a thing, offer another skill. When it asks how a thing is usually done, or the user is brainstorming, offer `find-best-practice`: it finds the camps people fall into and which one to follow. When it needs several kinds of research, offer `/cross-research`: it does them all in one report. Make the offer in one message, say what the user gets, and end it with "(yes/no)". On a yes, switch to that skill. On a no, run what was typed and offer nothing again in this chat. When the user typed the right skill, offer nothing.
5. **Say in one line what it is looking up**, such as "Looking up the strongest ways to save photos for your recipe app. I'll tell you when it's ready."
6. **Check earlier results**, so the Research Agent builds on them instead of starting over. List `research/` in the project. If it does not exist, there is no earlier result. Read only each file's frontmatter (`date`, `request`, `output-types`, `scope`, `caller`), never a body, to decide. Say which file, if any, is on the same topic, and why in one line. Only that file is read in full, and it goes into the brief (item 2). A best-practice report on the same topic earlier in this chat goes into the brief too.

## 2. Prepare The Save

Skip this step unless the user said to save the report.

STEPS:
1. **Make git skip `research/` on this computer.** In a git project only, from the project root, add the line `research/` to `.git/info/exclude` if it is not there yet. This also works in a worktree:

   ```sh
   if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
     f=$(git rev-parse --git-path info/exclude); mkdir -p "$(dirname "$f")"; touch "$f"
     grep -qxF 'research/' "$f" || { [ -z "$(tail -c1 "$f")" ] || echo >> "$f"; echo 'research/' >> "$f"; }
   fi
   ```

   Change no tracked file.
2. **Pick the save path**: `research/<nn>-<slug>.md` in the project. `<nn>` is the next free two-digit number in `research/`, starting at `01`. `<slug>` is the first few words of the request, lowercase, joined by `-`.

## 3. Start The Research Agent

STEPS:
1. **Write the brief's five items:**
   1. **The Research Request**, as the user typed it, or the chat's topic when only the name was typed.
   2. **The context**, pasted in as text: what the chat is about, the answer to the question of step 1, what the user needs from the choice, the earlier saved result from step 1, and any best-practice report on the same topic from this chat.
   3. **One part**, of kind `options`, with its Research Scope from step 1.
   4. **The save decision**: `no`, or `yes` with the save path from step 2 and the frontmatter to write (`date`, `request`, `output-types: options`, `scope`, `caller`). When the Research Agent also runs a `best-practice` part, `output-types` lists it first.
   5. **The absolute paths** of exactly these four files, and say what each is for:
      * `method.md` in this folder: the part's method, in place of a `conjure-<type>.md` playbook.
      * `template.md` in this folder: the part's Output Shape, in place of a `templates/<type>.md` layout.
      * `../cross-research/source-rules.md`: the rules for trusting sources.
      * `../cross-research/playbooks/scope-<scope>.md`: the scope file for the part's Research Scope.
2. **Spawn `cross-research-chef` once, in the background**, with the brief as its whole prompt. Do not research or read on its behalf while it runs. The user can keep chatting.
3. **When it reports it is stuck**, relay its question to the user, then resume the same Research Agent with the answer.
4. **When it reports an incomplete brief**, fix the missing item and spawn a fresh `cross-research-chef` with the full brief.

## 4. Pass On The Report

STEPS:
1. **Paste its final message unchanged** into the text file of `/cross-research` step 7 (`../cross-research/SKILL.md`), and follow that step as for a person: the Report Page opens by itself, and the chat gets the key points, ending with the page's link. "save that" later in the chat saves the text and the page as that step says.
2. **When the report was saved**, check the file and its page exist at the save path. Then say in one line where they are, and that git skips `research/` on this computer only, so it never reaches GitHub.
3. **When the report shows the request was not one choice, or needed several kinds of research**, and nothing was offered in step 1, end with the offer of step 1, once.
