# Edit a saved survey: `edit-survey`

`edit-survey` is a terminal command. It opens a survey you already have in your browser, ready to edit. Everything you type is saved into the survey's file at once. There is no Save button. You do not need Claude Code, an account or the internet to use it.

- [When to use it](#when-to-use-it)
- [Set it up once](#set-it-up-once)
- [Try it](#try-it)
- [Which survey it opens](#which-survey-it-opens)
- [While the survey is open](#while-the-survey-is-open)
- [Surveys made with an older editor](#surveys-made-with-an-older-editor)
- [A survey outside a survey/ folder](#a-survey-outside-a-survey-folder)
- [What it does and does not touch](#what-it-does-and-does-not-touch)
- [If something goes wrong](#if-something-goes-wrong)

## When to use it

| You want to | Use |
|---|---|
| Go on with a survey whose name you know | `edit-survey login` |
| Pick from every survey you have | `edit-survey` |
| Open one file by its path | `edit-survey survey/2026-12-11-login.html` |
| Start a new, blank survey | [`new-survey`](new-survey.md) |

## Set it up once

It needs Python 3 and a browser, and nothing else. From the root of this repo, in zsh:

```sh
echo "alias edit-survey='$PWD/tools/edit-survey'" >> ~/.zshrc
```

In bash, write to `~/.bashrc` instead. In Windows PowerShell:

```powershell
Add-Content $PROFILE "function edit-survey { python '$PWD\tools\edit-survey' @args }"
```

Then open a new terminal.

To skip the setup, give the full path wherever this page says `edit-survey`, such as `python3 /path/to/this/repo/tools/edit-survey login`.

## Try it

**1. Open a survey.** In any folder of your project, give a word from the survey's file name:

```
$ edit-survey login
Opened survey/2026-12-11-login.html for editing.
```

A browser tab opens on the survey, ready to type, within a few seconds.

**2. Write in it.** The bar at the top shows "Saved ✓" after each change.

**3. Close the tab.** Your text is in the file. Run `edit-survey login` again later and it is there.

## Which survey it opens

It looks in the same `survey/` folder as `new-survey`: the one in your project's top folder, even when you run it from a subfolder. Outside any project, it looks in `survey/` in the folder you are in.

- **A word** matches a survey when the file name contains it. Capital letters do not matter: `edit-survey LOGIN` is the same as `edit-survey login`.
- **An exact name wins.** `login` is the exact name of `2026-12-11-login.html`, so `edit-survey login` opens it even when `2026-12-14-login-2fa.html` is there too.
- **Several matches:** it lists them and asks which one:

  ```
  $ edit-survey log
  Two surveys match "log":
    1  2026-12-14-login-2fa.html
    2  2026-12-11-login.html
  Which one? (1-2): 2
  Opened survey/2026-12-11-login.html for editing.
  ```

- **No word:** it lists every survey, newest first, by the date in the file name:

  ```
  $ edit-survey
  Surveys in survey/, newest first:
    1  2026-12-14-login-2fa.html
    2  2026-12-11-login.html
    3  2026-12-02-pricing.html
  Which one? (1-3):
  ```

  Press Enter without a number, or type a number that is not on the list, and it opens nothing and says so.

- **No match:** it says so, lists the surveys that are there, and opens nothing:

  ```
  $ edit-survey signup
  No survey matches "signup". Surveys in survey/:
    2026-12-14-login-2fa.html
    2026-12-11-login.html
    2026-12-02-pricing.html
  Nothing was opened.
  ```

- **A path** to a survey in any `survey/` folder opens that file.

## While the survey is open

- **Add a text box or a picture anywhere:** every page has a **+ Text box here** and a **+ Picture here** link between each of its parts. A text box can have an answer box under it. **Move up** and **Move down** move it past the next part. It shows in the same place in **Preview email** and in **Copy email text**.
- **Someone else changes the file**, such as Claude or a second tab: within 2 seconds the tab shows the new content and "Updated: this survey was changed outside this tab." What you typed is kept, and so is their change. Only when you both change the very same box does the later change win.
- **Two tabs on one survey:** run `edit-survey login` twice. Typing in either shows up in the other within 2 seconds.
- **A survey you already sent** shows "Sent on <date>. Changes here change the copy you sent." on top, and edits save as usual. `/cross-survey` marks a survey as sent.
- **The file is deleted or renamed:** the tab shows "This survey's file is gone. Changes here aren't saved." and writes nothing.
- **The survey tool stopped**, for example after a restart: the tab shows "Not saved: the survey tool stopped. Run edit-survey <name> to go on." Run that command to go on in a new tab.

## Surveys made with an older editor

A survey made before the current editor, even one made only a day before, gets the current one the first time you open it. Its questions, pictures, wording options and "Sent" line stay byte for byte the same; only the editor part of the file changes:

```
$ edit-survey login
survey/login.html used the old editor. It now uses the new one: your questions, pictures and wording are unchanged.
Opened survey/login.html for editing.
```

A survey made with the editor just before this one says "used an older editor" instead of "used the old editor".

- **The oldest editor** kept your edits in the browser, and its "Save draft to file" button downloaded them. When there is such a download in your Downloads folder, named from the survey's subject line and newer than the file, it offers it:

  ```
  $ edit-survey login
  survey/login.html used the old editor.
  Found a draft saved from it: ~/Downloads/Survey-how-people-log-in.json
  (2026-12-04 16:20), newer than the file. Use the draft? (y/n): y
  It now uses the new editor, with the draft's words. The draft in Downloads is unchanged.
  Opened survey/login.html for editing.
  ```

  Answer `n` to keep the file's own words. Edits that the old editor kept only in the browser, and never downloaded, cannot be brought back. If you changed the subject line in the old editor before you saved the draft, the draft has a different name and is not found.
- **The first saving editor** (surveys made with `new-survey` before tabs kept in step with their file) is updated the same way, so that changes made outside the tab show up in it.
- The change is written to a temporary file and renamed over the survey, so if it stops partway, for example with Ctrl-C, the old file is left whole. Only git can undo the change itself.

## A survey outside a survey/ folder

Only surveys in a `survey/` folder can be edited. For a file anywhere else, such as one someone emailed you, it offers to copy it in:

```
$ edit-survey ~/Downloads/pricing.html
Only surveys in a survey/ folder can be edited.
Copy it to survey/2026-12-11-pricing.html and open the copy? (y/n): y
Opened survey/2026-12-11-pricing.html for editing.
(~/Downloads/pricing.html is unchanged.)
```

The copy takes today's date and the next free name, as `new-survey` does: `-2`, `-3` and so on when the name is taken. Answer `n` and nothing is copied or opened. The original is never changed.

## What it does and does not touch

- It changes no file but the survey you open: by your typing, by a move to the current editor, or by a copy into `survey/` that you said yes to.
- It never changes a file outside `survey/`, or a draft in Downloads.
- It opens the survey through the survey server (`skills/cross-survey/tools/serve-survey.py`), as `new-survey` does. It starts the server if it is not running, and leaves it running. The server answers only on your own computer (127.0.0.1), refuses any save without the secret in the tab's address, and writes only `.html` files directly inside a `survey/` folder.

## If something goes wrong

| What you see | What to do |
|---|---|
| `command not found: edit-survey` | [Set it up](#set-it-up-once), then open a new terminal |
| `Couldn't open a browser. Open this link to edit ...` | Open the link it prints in any browser on the same computer |
| `Couldn't start the survey server.` and a command | Run the command it prints |
| `There are no surveys in survey/ yet.` | You are in another project or folder, or have no surveys yet. Go to the project's folder, or make one with `new-survey` |
| `... is not a survey` | The file is not a survey made from the survey template |
| `... can't be moved to the new editor` | The file's `SURVEY CONTENT` block is damaged. Nothing was changed. Fix the block, or ask Claude to |
| The survey shows "Changes here aren't saved. To edit it, run edit-survey <name>." | You opened the file straight from disk, such as by double-clicking it. Run the command it names |
