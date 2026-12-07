---
name: cross-map
description: Chart an effort with too much undecided for one chat as a map of decision tickets on the project's issue tracker, then work through them one ticket per chat until the way to the destination is clear, usually ending in approved /cross-plan plans. Planning only.
disable-model-invocation: true
hooks:
  PreToolUse:
    - matcher: "Edit|Write|MultiEdit|NotebookEdit|Bash"
      hooks:
        - type: command
          command: python3 "$HOME/.claude/hooks/cross-guard-map.py"
---

# Cross Map

## Goal

An idea has arrived with too much undecided for one chat. Find the way to its **destination** by charting a **map**: one ticket for every open question. Then settle the tickets with the user, one per chat, until nothing is left to decide. The map makes decisions. It never builds the thing.

## Non-Negotiables

* **Never write product code.** No ticket does, and a map's Notes cannot allow it. The pull to just build it means it is time to finish the map. A hook refuses such edits for the rest of this chat. When it refuses, do not look for another way in: tell the user to open a new chat to build.
* **Pass that rule on.** The hook does not reach agents you start. Use a read-only agent (`Explore`) to look things up, and tell any other agent: "Change no file in the project, and commit and push nothing." The agents that `/cross-research` and `/cross-prototype` start follow their own rules.
* **The user decides.** Never answer your own question, pick a prototype, or close a ticket that needs the user without their answer. Only research, and an errand you can do yourself, close without them. This covers closing a ticket as past the destination or no longer needed too: say why, and close it on their yes. Silence is not an answer.
* **One ticket per chat.** Research is the exception: it runs in the background beside the ticket.
* **Nothing is deleted.** Closed tickets, old answers and struck-through lines stay.
* **Commit only research and prototype files**, each on a branch of its own that is never merged ([Files on their own branch](#files-on-their-own-branch)). Never commit anything else, and never open a PR. Plans, ADRs and glossary entries stay uncommitted for the user.
* **Show names, never bare numbers.** Write every map and ticket as its name with the link inside it, in tables and "waits for" lists too. When you tell the user to type `/cross-map <map>`, write the map's full link or path, never its number. Before you send any message or write on the tracker, replace every `#<number>` in it with the ticket's name: "waits for #13" becomes "waits for [How do people log in?](<link>)". A ticket's name is its question or errand in a few plain words, such as "How do people log in?". A map's name is a short title, such as "Verification layer redesign".

## The Map

The map is an index. It has five sections, in this order: Destination, Notes, Decisions so far, Not yet specified, Out of scope. A full answer lives only in its ticket, and the map holds one line and a link. Open tickets are not listed in its text.

* **Where it lives.** If the project's remote is on GitHub with issues turned on (`gh repo view --json hasIssuesEnabled`), follow `trackers/github.md`. If `gh` is missing or not logged in there, ask the user to fix that and stop. With no GitHub Issues, follow `trackers/local.md`. A map given as a file path is always local.
* **How it is written.** Follow `templates/map.md` and `templates/ticket.md`.
* **Ready, waiting, taken, closed.** A ticket is ready when it is open, everything it waits for is closed, and no chat has taken it. A prototype ticket is not ready while the `cross-prototype` skill is not installed, and a research ticket is not ready while `playbooks/research.md` says research is switched off. Tell the user what those wait for.
* **Five kinds of ticket,** each with its own playbook. Read only the one you need:

| Kind | Use it when | Playbook |
|---|---|---|
| grill | The user can decide by talking it through. The default | `playbooks/grill.md` |
| prototype | It is easier to react to than to describe | `playbooks/prototype.md` |
| research | A decision waits for a fact from outside the project | `playbooks/research.md` |
| plan | A part of the map is ready to plan | `playbooks/plan.md` |
| errand | Real-world work must happen before a decision can be made | `playbooks/errand.md` |

### Where a question goes

Use this whenever a question comes up, while charting or later. Do not ask the user first.

1. Past the destination: one line under **Out of scope**, with the reason.
2. Cannot be stated exactly yet: one line under **Not yet specified**, the fog. Do not cut fog into ticket-sized pieces.
3. Otherwise: a ticket, even if it has to wait for others and nobody can answer it now. There is no limit on tickets.

When an answer makes fog exact, turn it into tickets the same way and remove its line from the fog.

A question should fit one chat of about 100K tokens. Split it when it looks bigger. This is a guideline: never cut a chat off for running over, and plan tickets are exempt.

## 1. Read The Input

| Input | Go to |
|---|---|
| A rough idea | Step 2 |
| One existing plan from `plan/` | Step 2 |
| A map, with or without one of its tickets | Step 3 |
| A map, and the user says a decision on it was wrong | Steps 3.1 and 3.2, then [When a decision was wrong](#when-a-decision-was-wrong), then stop |
| Nothing | Ask for an idea or a map, and do nothing else |

## 2. Chart A Map

GOALS:
* Know the destination and what is undecided, and make a map only if one is needed.

STEPS:
1. **Settle the destination.** Call the Skill tool for `grilling` and `domain-modeling`, and ask what the user wants to have at the end: plans, a decision, an ADR or a change. Keep it short, but always ask and wait for the answer, even when it looks obvious. For an existing plan, start from its goal.
2. **Find what is undecided.** Grill again, this time across the whole effort and deep on nothing. Look for the open questions and what each has to wait for. Do not settle them here.
3. **Decide whether a map is needed.** You decide this, only now, and the same way for an idea and for a plan. Until then, do not say that a map is or is not needed. Never take the user's word, or the fact that a plan exists, as proof of size. A map is needed when too much is undecided for one chat. A lot of work with nothing left to decide needs no map.
   * **Not needed:** say so and why, and ask how the user wants to proceed. Make nothing, leave an existing plan unchanged, and stop.
4. **Make the map** with its destination, notes, fog and out of scope. Decisions so far is empty.
5. **Make the tickets:** one for every question you can state exactly. Then add what each waits for. A decision that needs an outside fact is two tickets: the research, and the decision that waits for it.
6. **An existing plan** is replaced by the map: set its status to `discarded`, only now that the map and its tickets exist. Change nothing else in it.
7. **Start the research** that waits for nothing, following `playbooks/research.md`.
8. **Stop.** Work no other ticket. Give the map's link, name the tickets that are ready, and say to open a new chat with `/cross-map <map>` for each. If research is running, ask the user to keep this chat open until it is done.

## 3. Work One Ticket

GOALS:
* Settle one ticket with the user, record how it ended, and stop.

STEPS:
1. **Read the map** and the list of its tickets. Read a ticket in full only when you need it. Follow the map's Notes, including the skills they name.
2. **Taken tickets.** If any open tickets are taken, list them by name and ask which to free up. Wait for the answer. Never free one without it: another chat may be working on it.
3. **Start research** that is ready, following `playbooks/research.md`.
4. **Choose the ticket:** the one the user named, or the first ready one in map order that is not research. If none is ready, or the named one is not, say what it is waiting for and stop. If no open ticket is left, go to step 4.
5. **Take it** before any other work on it.
6. **Work on it** with the user, following the playbook for its kind. Read its earlier notes first.
7. **Record how it ended:**

   | How it ended | What to do |
   |---|---|
   | Settled | Add the answer to the ticket, close it, and add one line to Decisions so far |
   | The user stops or does not decide | Add notes to the ticket and free it |
   | It cannot be decided until a new question is answered | Make that question a ticket, make this one wait for it, add notes and free it |
   | It is past the destination | Close it with the reason, and list it under Out of scope, not under Decisions so far |
   | It no longer matters | Close it with the reason |

8. **Re-check, if this ticket was a reopened decision.** Once it is decided again, ask about each closed decision that relied on it, directly or through another one, whether it still holds. On yes, add the re-check to that ticket. On no, reopen it.
9. **Update the rest of the map.** Place every new question and any fog that is now exact. Name any ticket that the answer made pointless, and close it with the reason if the user agrees. Start research that is now ready.
10. **If no open ticket is left, go to step 4. Otherwise stop.** Say what was recorded, name the tickets that are ready, and say to open a new chat with `/cross-map <map>` for the next one. If research is running, ask the user to keep this chat open until it is done.

## 4. Finish The Map

GOALS:
* End with what the destination asked for, and nothing undecided.

STEPS:
1. **Check that everything is decided.** Fog that is left becomes tickets, or goes to Out of scope if it is past the destination. A closed decision still needs a re-check when one it relied on, directly or through another one, has a newer answer, and neither an answer nor a re-check was added to it since. Ask about each of these now. If anything is open after this, stop as in step 3.10.
2. **Plans still to write.** If the destination is one or more plans, or a change, add one plan ticket for each plan the map still needs, named after what it plans, and stop. Each is written in a new chat.
3. **Otherwise the map is done.** Sum it up with links: the plans, or the decision or ADR it was for. If the map is an issue, close it with the summary as a comment.
4. **If the map made plans,** remind the user to open a new chat for `/cross-execute`. It cannot build from this one, and you never start it.

## When A Decision Was Wrong

The user can say this in any cross-map chat.

1. **Find the decision.** If it is unclear which one they mean, ask.
2. **Reopen it.** Keep its old answer. On the map, strike its line through and mark it `(reopened)`. If the map was closed, reopen it too.
3. **Show what relied on it:** every decision that did, directly or through another one. Leave those closed. They are asked about once this one is decided again.
4. **Do not decide it again here.** It gets its own chat.
5. **If you are working on another ticket,** carry on, unless it relied on the reopened decision. Then make it wait for that decision, add notes, free it and stop.

## Files On Their Own Branch

Research and prototype files go on a branch that holds nothing else. The user's branch and folder are not touched.

1. From the project folder, with `<branch>` as `research/<map-name>-<ticket-name>` or `prototype/<map-name>-<ticket-name>`, in lowercase letters, digits and `-` only, make a temporary folder with `mktemp -d` and use its printed path, written out, as `<temp>`. Run each command below on its own, because the hook checks the folder before a command runs:

   ```sh
   git worktree add --orphan -b <branch> <temp>/files
   ```

2. Put the files in `<temp>/files/research/` or `<temp>/files/prototypes/`.
3. Commit, push and remove the temporary folder. Skip the push if the project has no remote. If the project's own commit checks refuse the commit, tell the user. Never skip those checks.

   ```sh
   git -C <temp>/files add .
   git -C <temp>/files commit -m 'Add files for <branch>'
   git push origin <branch>
   git worktree remove <temp>/files
   ```

4. Link to the file from the ticket. Never merge the branch, delete it or open a PR for it. If the branch already exists from an earlier try, add to it with `git worktree add <temp>/files <branch>`.
