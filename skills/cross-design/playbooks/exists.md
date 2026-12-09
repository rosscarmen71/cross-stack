# What Exists

The user asks about what they already have: "is this repo a mess?", "is `src/cart` well organized?". They get one temporary page with at most 5 improvements, most important first, or "Nothing is wrong". Adapted from Matt Pocock's `improve-codebase-architecture`, without its glossary words and decision records.

## 1. Where To Look

* **A part is named:** look only at that part, and say so on the page.
* **No part is named:** look at the whole project, with most weight on what changes most. Count changes per folder from git history, read-only, for example `git log --since="30 days ago" --name-only --format= | cut -d/ -f1-2 | sort | uniq -c | sort -rn`. Widen the window when it is too quiet to tell. With no git history, weigh every part the same and say so.
* Read `GLOSSARY.md` and the decision records about the parts you will look at. Never suggest undoing a decision record unless its reason is gone, and then say what changed [principle-shaping-or-settled-work].

## 2. Walk The Code

Start a fresh agent with its own context to walk the code, most-changed parts first [principle-use-helpers-on-purpose]. Its brief: read only and write nothing; walk freely rather than by checklist; return each friction it finds with the real files. It looks for:

* one change that has to be made in many places;
* understanding one thing means jumping between many small files;
* a piece that is as hard to use as it is to build, so it hides nothing;
* things that change together but live apart;
* a piece nobody needs. Ask: if it were deleted, would the work it does land in one place, or just move?

If you cannot start an agent, walk the code yourself the same way.

## 3. Choose

Keep a friction only if it names real files, causes trouble in changes this project really makes, and fixing it would not make anything harder to use. Most important first: the most trouble, in the parts that change most. Keep at most 5. When none is worth it, the answer is "Nothing is wrong". Never pad the list, and never go looking for something to say.

## 4. The Page

Write the page (see `SKILL.md`, "The Page") and open it. Use these sections and delete the others:

* **Where I looked:** the part named, or the folders with their change counts, most weight first.
* **The big picture:** one drawing of the main parts and what uses what, with the parts that have an improvement marked.
* **The improvements**, numbered, most important first. Each has a one-line title, the trouble it causes today, a now and an after picture, a story of one concrete change and what it would touch, and the real files.
* Or, with none, **What I found:** "Nothing is wrong", and why in one or two lines.

In the chat, say the page is temporary and nothing changed. With improvements, ask which one to talk through.

## 5. Talk One Through

When the user picks one, go on as `playbooks/new.md` does from its step 3, with the improvement as the thing to design, and end as `SKILL.md` says. Never offer to write glossary words or a decision record, whatever the user turns down.
