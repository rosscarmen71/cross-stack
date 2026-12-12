---
name: cross-prototype
description: Show how something could look or work in small, rough versions that really run, so the user can try them and decide. Proposes first and builds only after the user says go, then keeps only the pick, packed, and a short note in the project's `prototype/` folder, on this computer only. Not for building the real thing.
disable-model-invocation: true
---

# Cross Prototype

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

## Goal

The user has a question that is easier to try than to describe. Build the smallest versions that answer it, let the user try them, and keep only what they decide to keep.

Paths below are relative to this file's real location (resolve the symlink first). `prototype.py` means `python3 <that folder>/tools/prototype.py`.

## Non-Negotiables

* **Nothing before go.** Build, install, sign up for and pay for nothing until the user says go to your proposal. This holds when they typed the command, named the way to do it, or said yes to another skill's offer.
* **The user decides.** Say which version you would choose and why, but never pick. Silence is not a verdict. "I like B" is not a pick until they confirm it.
* **Never touch the project or real data.** Read any project file you need. Write only in the folder that `prototype.py start` prints, your own test scripts and test copies too (in `<folder>/scratch/`), so that they are deleted with the rest. The exceptions are what `prototype.py save` writes (`prototype/<name>/` and one `/prototype/` line in git's `info/exclude`), and the lines the user says yes to adding to their plan (step 6).
* **Save and delete only with `prototype.py`.** Never commit, push, copy out or remove a session's folder by hand, and never commit or push a saved prototype. If it fails, pass on its reason and fix the cause. Never work around it.
* **Build it yourself, in this chat.** Start no agent to build a version. If you are a background agent, build nothing: hand the question back to the main agent.
* **Never show a broken version as if it worked.** Open and try every version yourself first. Fix what fails, or say plainly that it does not work.
* **Plain words.** The user may not read code. They judge by clicking and watching, or from a small results table when there is nothing to click.
* **Never run or offer `/cross-research`.**

## Input

From the user: a question, in any form. From another skill:

```
Caller: <skill>
Request: <the question>
Context: <what is already decided>
```

Ask the user, not the caller. If the user wants to see a saved prototype, go to [Show A Saved Prototype](#show-a-saved-prototype).

A new session starts fresh. Read an old prototype's note only when the user mentions it.

## 1. Propose

GOALS:
* The user knows exactly what would be built, and has said go, change or stop.

STEPS:
1. **Work out the goal** from the request, or from a demo if there is one. Ask only when you cannot make a fair guess. If the user points to a demo that does not exist, say that you can't find it and wait. Never guess what was in it, and never change a demo without the user.
2. **Choose the kind of question** and read only its playbook. If a request holds more than one, propose the one the others depend on first.

   | Question | Such as | Playbook |
   |---|---|---|
   | How should it look? | "How should a to-do list look?" | `playbooks/look.md` |
   | Which way should it work? | "Should it save by itself or with a Save button?" | `playbooks/way.md` |
   | Does this one idea work? | "Can I reorder a list by dragging?" | `playbooks/idea.md` |

   When the user names one idea, they ask about that idea only. Never add other ways to compare it with.

3. **Find ways to do it**, unless the user named the way. Do both, every time: look at the project, and do a quick web search, even when you already know some ways.
4. **Choose the versions.** They must be really different: switching later would mean rewriting code, not changing a setting. If there is only one sensible way, say so and propose one. Never add filler.
5. **Show the proposal** and wait. Keep it to these parts, short enough to read in half a minute. Leave out sources, how it would be coded, and which version you expect to win:

   > **Here is what I'd build. Nothing is built yet.**
   >
   > **Goal:** <what this decides>
   >
   > | Version | What you'd see (or: How it works) |
   > |---|---|
   > | **A** <name> | <one line> |
   >
   > **Real in each:** <the thing being decided>
   > **Fake in each:** <everything else>
   > **Needs:** <what must be installed, any account, any money, or "nothing to install, no account, no money">
   >
   > Go, change or stop?

   * **Change:** show the changed proposal, and still build nothing.
   * **Stop:** say that nothing was built and nothing was saved. Return to the caller, if there is one.

**Data.** Use made-up data. Use a copy of real data only when the answer depends on it, and say so in the proposal, including that the copy is saved with the version they pick. Never work on the real data itself.

## 2. Build

GOALS:
* Small versions that really run, outside the project.

STEPS:
1. **Start the session.** It prints the session's folder, and deletes what chats that have ended left behind. From here, the versions are deleted when this chat ends without a verdict.

   ```sh
   prototype.py start --name <short-name> --question "<the question>" --project <project folder>
   ```

   The name uses lowercase letters, digits and hyphens, such as `todo-list-look`.
2. **Build in `<folder>/versions/`**, as the playbook says. The thing being decided really runs. Everything else may be fake.
   * Use plain web pages that need nothing installed and no internet. The exceptions are something that belongs on an existing page, which goes on a **copy** of that page, and an answer that depends on the project's code, which uses a copy of that code.
   * Each version's folder is complete on its own, with no links or paths to files outside it. Its first page is `index.html`.
   * Every page says what is fake.
3. **Keep it small.** About 200 lines or fewer per version at first, and as small as still clearly answers the question. It grows only when the user asks for changes. See [Too Big](#too-big).
4. **Try every version yourself** in a browser, with every situation you will ask the user to try. With no browser to drive, say what you could not check.

There is no time limit.

## 3. Let Them Try

Open the versions in the user's browser (`python3 -m webbrowser "file://<page>"`). Say that they are open, list 2 to 4 things to try, and say in a sentence which you would choose and why. End by leaving the choice to them. Keep it that short: leave out file paths and how you tested, and mention only what does not work or what you could not check.

Then follow what they say, for as long as they like:

| They | You |
|---|---|
| Ask for a change | Change only that version |
| Mix versions | Build the mix as a new version with the next letter. The originals stay until they pick |
| Change the goal | Say that the goal has changed, and carry on with the new one. Propose again before you build new versions for it |
| Seem to like one ("I like B") | Ask: "Is B (Board) your pick? I'll delete A and C." On "not yet", delete nothing and go on |
| Clearly pick one ("B is my pick, delete the rest") | Step 4, without asking again |
| Reject them all | Step 5 |
| Move on without deciding | Pick nothing and save nothing. Say that the versions stay until this chat ends and are then deleted |

**Check that the folder is still there before every change.** If it is gone, the chat ended and was reopened. Never make the folder again by hand. Say: "The versions were deleted when the chat ended. Do you want me to make them again? They may not come out exactly the same." On yes, build the same versions again from step 2. On no, nothing is kept.

### Too Big

Before a version goes over 600 lines or 5 files, build nothing more and ask, every time. This comes first, also when the change alters the goal. Say how big it would get and which choice you would make, and always offer all three:

* **Cut it down**, and what is lost.
* **Let it grow** to a size you name. A yes covers only that size: ask again before going over it.
* **Drop it.** If a change they asked for makes it too big, drop only that change. If it is too big from the start, drop that version.

For a version inside the switcher page, count the lines in its block.

## 4. After A Pick

1. **Ask once why it won:** "What made you choose B over A and C? One line is enough. It goes in the note." They can skip it. If they already said why, use that and don't ask. With one version, ask what made it work for them.
2. **Write `<folder>/decision.json`:**

   ```json
   {"question": "How should a to-do list look?",
    "versions": [{"letter": "A", "name": "List", "outcome": ""},
                 {"letter": "B", "name": "Board", "outcome": ""}],
    "why": "I can see what I have started",
    "real": "The layout, and adding and finishing to-dos.",
    "fake": "The to-dos, and remembering them after the page closes.",
    "run": ""}
   ```

   * List every version that was tried, mixes too.
   * `why` and each `outcome` (why that version lost) hold only reasons the user gave, in their words. Leave them empty otherwise, and the note says "No reason given". Never fill in a reason yourself.
   * `run` is only for a pick that needs a command to run, other than opening `index.html`.
3. **Save.** The code is kept unless the user said not to. Don't ask.

   ```sh
   prototype.py save <folder> --pick B             # the pick and the note
   prototype.py save <folder> --pick B --no-code   # only the note
   ```

   It saves in `prototype/<name>/` at the git top folder, or in the project's folder without git, with no question: `note.md`, and with the code `pick.zip`, the pick packed so that the project's tests, lint and build never read it. A name that is taken gets `-2`, `-3`, and a folder that is there is never changed. Git skips `prototype/` on this computer only, nothing is committed or pushed, and no other file of the project changes.
   * **It could not save:** every version is still there. Tell the user why.
4. **Say what happened:** what was saved, the folder it is in, that it is on this computer only, and what was deleted. Go to step 6.

## 5. After A Rejection

1. Ask what was wrong, unless they already said. "It goes in the note, so the same thing isn't tried again." If they won't say, leave `why` empty.
2. Write `decision.json` as in step 4.2, with what was wrong as `why`, and save only the note:

   ```sh
   prototype.py save <folder> --rejected
   ```

3. Say that the note is saved and the versions are deleted. Ask whether to try again with new versions or stop.
   * **Try again:** go back to step 1 with what was wrong in mind. Nothing is built until they say go. The first note stays, whatever happens next.
   * **Stop:** only the note is kept. Go to step 6.

## 6. Hand Back

* **A plan is being written, and there is a pick:** show the exact lines you would add to it, and ask. Add exactly the lines they agree to, or none. Never put the prototype itself in the plan.
  * the decision, and why if they gave a reason
  * which real code to reuse, and that the fake parts are not reused
  * `Prototype: prototype/<name>/ (this computer only)`
* **Another skill called you:** return this, and carry on with that skill. A map ticket's answer is written by `/cross-map`.

  ```
  Decision: <the pick and the changes they asked for, or "none of them", or "no verdict">
  Why: <their reason, what was wrong, or "No reason given">
  Prototype: <the folder, prototype/<name>/ on this computer only, and whether it holds the pick or only the note; or "nothing saved">
  ```
* **Neither:** say where the pick and the note are, and stop. Offer nothing more.

The prototype folder is never committed. The real build may reuse the real parts of the pick, which go through the same tests and review as any other code. It never reuses the fake parts.

## Show A Saved Prototype

Run `<this file's real folder>/../../tools/show-prototype` in the project. With no name it lists the saved prototypes, and with a name it opens that pick and its note. If the request fits more than one, ask which. Do not start a session.
