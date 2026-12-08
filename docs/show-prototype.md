# Look at a saved prototype again: `show-prototype`

`show-prototype` is a terminal command. It lists the prototypes saved in a project and opens one in your browser, with the note that says why it was picked. You do not need Claude Code running to use it.

- [When to use it](#when-to-use-it)
- [Set it up once](#set-it-up-once)
- [Try it](#try-it)
- [What it does and does not touch](#what-it-does-and-does-not-touch)
- [If something goes wrong](#if-something-goes-wrong)

## When to use it

`/cross-prototype` lets you try small running versions of something and saves the one you pick, with a note. The saved prototype is not part of your project. It lives on a side branch of git called `prototype/<name>`, so your project stays clean.

| You want to | Use |
|---|---|
| See the prototypes you saved, and find a name | `show-prototype` |
| Try a saved pick again, with its note | `show-prototype calendar` |
| Read why you picked it, or why you rejected every version | `show-prototype calendar` |
| Open one that was saved on another computer | `show-prototype calendar` |
| Open one while a chat is open | Ask Claude to show it. It runs the same command |

## Set it up once

It needs Python 3 and git, and nothing else. From the root of this repo:

```sh
echo "alias show-prototype='$PWD/tools/show-prototype'" >> ~/.zshrc
```

Then open a new terminal. If you use bash, write to `~/.bashrc` instead.

To skip the setup, give the full path wherever this page says `show-prototype`, such as `/path/to/this/repo/tools/show-prototype`. Run it from a folder inside the project you want to look at.

## Try it

You need a project with a saved prototype. `/cross-prototype` saves one when you pick a version.

**1. List them.** Go to any folder inside the project and run:

```
$ show-prototype
todo-list-dragging  2026-12-05  Drag to reorder
    Can I reorder a to-do list by dragging?
todo-list-look      2026-12-03  List
    How should a to-do list look?
todo-list-saving    2026-12-01  none picked
    Should a to-do list save by itself or with a Save button?

Open one with: show-prototype <name>
```

Each prototype takes two lines. The first has its name, the day it was saved and the version you picked. The second has the question it answered. The newest is first. "none picked" means every version was rejected. "only a note" after a pick means the code was not kept.

**2. Open one.** Give it a name from the list:

```
$ show-prototype todo-list-look
How should a to-do list look?
Opened List and its note in your browser.
file:///var/folders/.../show-prototype-k3j2x/index.html
```

The page opens in your browser. It has two tabs. The first shows the version you picked, and it works as it did when you tried it. The second, "The note", shows the question, your decision, your reason and what else was tried. The last line is the page's address.

When nothing was picked, only the note opens, and the command says so.

To get the address without opening a browser, add `--no-open`.

## What it does and does not touch

- It never changes your project. Your files, your uncommitted work and the branch you are on stay as they are. It only lists and opens. It never edits or deletes a saved prototype.
- It opens a temporary copy of the files, made outside your project. The next time you run `show-prototype`, the old copies are deleted. Only folders it made itself are deleted.
- It asks GitHub (the remote called `origin`) for `prototype/` branches each time it lists, so prototypes saved on another computer show up too. It never asks for a password and gives up after a few seconds. Opening a name that is already on this computer does not wait for GitHub.
- Without git, there is nothing to list. A prototype saved without git is a folder with `note.md` and, next to it, `pick/index.html`. Open the note or the page by hand.

## If something goes wrong

| What you see | What to do |
|---|---|
| `command not found: show-prototype` | [Set it up](#set-it-up-once), then open a new terminal |
| `this folder is not in a git project` | Go to a folder inside the project, or see the last point above if the project has no git |
| `No saved prototypes in this project yet` | Nothing was saved here. You may be in the wrong project. Check with `pwd` |
| `no prototype "calendar" in this project` | Run `show-prototype` to see the names that exist. A name must match exactly |
| `Couldn't check GitHub` | You are offline, or GitHub would not answer. The list shows only what is on this computer. Run it again when you are online |
| The page is gone, or shows nothing | Each run deletes the copies of earlier runs. Run `show-prototype <name>` again |
| The pick opens but part of it does not work | Click "The note" and read "Open it again". Some prototypes need a command to run them, and it is written there |

If a prototype you saved on another computer is missing, it may not have reached GitHub. When it was saved, `/cross-prototype` said whether it did.
