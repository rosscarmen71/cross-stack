# Read a saved survey: `read-survey`

`read-survey` is a terminal command. It opens a survey you already have in your browser in read mode: no editing controls, just the email as the people it goes to will read it. "Copy email text" and "Download all pictures" are there, so you can send it. It never changes a file. You do not need Claude Code, an account or the internet to use it.

- [When to use it](#when-to-use-it)
- [Set it up once](#set-it-up-once)
- [Try it](#try-it)
- [Which survey it opens](#which-survey-it-opens)
- [What the read view shows](#what-the-read-view-shows)
- [What it does and does not touch](#what-it-does-and-does-not-touch)
- [If something goes wrong](#if-something-goes-wrong)

## When to use it

| You want to | Use |
|---|---|
| See a survey as the email it sends | `read-survey login` |
| Pick from every survey you have | `read-survey` |
| Read a survey file from anywhere, such as one someone emailed you | `read-survey ~/Downloads/pricing.html` |
| Change a survey | [`edit-survey`](edit-survey.md) |
| Start a new, blank survey | [`new-survey`](new-survey.md) |

## Set it up once

It needs Python 3 and a browser, and nothing else. From the root of this repo, in zsh:

```sh
echo "alias read-survey='$PWD/tools/read-survey'" >> ~/.zshrc
```

In bash, write to `~/.bashrc` instead. In Windows PowerShell:

```powershell
Add-Content $PROFILE "function read-survey { python '$PWD\tools\read-survey' @args }"
```

Then open a new terminal.

To skip the setup, give the full path wherever this page says `read-survey`, such as `python3 /path/to/this/repo/tools/read-survey login`.

## Try it

**1. Open a survey to read.** In any folder of your project, give a word from the survey's file name:

```
$ read-survey login
Opened survey/2026-12-11-login.html to read.
```

A browser tab opens on the email within a few seconds: the subject line, then every page and question, with its pictures, tick boxes and answer boxes.

**2. Send it.** Press "Copy email text" and paste it into your mail app. Press "Download all pictures" to get the pictures to attach.

**3. Keep it open while you edit.** Run `edit-survey login` in another tab. Each change you make there shows in the read view within 2 seconds.

## Which survey it opens

It finds surveys exactly as [`edit-survey`](edit-survey.md#which-survey-it-opens) does: in the `survey/` folder in your project's top folder, even when you run it from a subfolder, or, outside any project, in `survey/` in the folder you are in.

- **A word** matches a survey when the file name contains it, ignoring capital letters. An exact name wins: `read-survey login` opens `2026-12-11-login.html` even when `2026-12-14-login-2fa.html` is there too.
- **Several matches:** it lists them and asks which one:

  ```
  $ read-survey log
  Two surveys match "log":
    1  2026-12-14-login-2fa.html
    2  2026-12-11-login.html
  Which one? (1-2): 2
  Opened survey/2026-12-11-login.html to read.
  ```

- **No word:** it lists every survey, newest first, and asks which one. Press Enter without a number, or type a number that is not on the list, and it opens nothing and says so.
- **No match:** it says so, lists the surveys that are there, and opens nothing:

  ```
  $ read-survey signup
  No survey matches "signup". Surveys in survey/:
    2026-12-14-login-2fa.html
    2026-12-11-login.html
    2026-12-02-pricing.html
  Nothing was opened.
  ```

- **A path** to a survey opens that file as it is, wherever it is. Unlike `edit-survey`, it does not offer to copy a file into `survey/`, since reading changes nothing:

  ```
  $ read-survey ~/Downloads/pricing.html
  Opened ~/Downloads/pricing.html to read.
  ```

- **A file that is not a survey** (not an `.html` file with a `SURVEY CONTENT` block) opens nothing:

  ```
  $ read-survey ~/Downloads/notes.html
  ~/Downloads/notes.html isn't a survey. Nothing was opened.
  ```

## What the read view shows

It shows what "Preview email" shows in edit mode, from the same content, and "Copy email text" gives the same text, byte for byte. There is nothing to type in and no button but "Copy email text" and "Download all pictures". A line on top reads "Read only. To change it, run edit-survey <name>."

Other lines on top tell you about the survey:

- **"Updated: this survey was changed."** for a few seconds, when its file changes, such as from an `edit-survey` tab, Claude or a text editor.
- **"Sent on <date>."** for a survey that `/cross-survey` marked as sent.
- **"This survey uses the old editor. edit-survey <name> moves it to the new one."** for a survey made with an older editor. It is shown from the file as it is; `read-survey` does not move it.
- **"This survey's file is gone."** when the file is deleted or renamed. The view keeps what it last showed.
- **"The survey tool stopped. Run read-survey <name> to see changes."** when the survey server is no longer running, for example after a restart.

## What it does and does not touch

- It changes no file at all: not the survey, not a file outside `survey/`, not an old-editor survey. The survey server keeps its own small state file, as it does for `new-survey` and `edit-survey`.
- It opens the survey through the survey server (`skills/cross-survey/tools/serve-survey.py`), as `edit-survey` does. It starts the server if it is not running, and leaves it running. The server answers only on your own computer (127.0.0.1). The read link's key opens that one survey only, and the server refuses every save sent with it.

## If something goes wrong

| What you see | What to do |
|---|---|
| `command not found: read-survey` | [Set it up](#set-it-up-once), then open a new terminal |
| `Couldn't open a browser. Open this link to read ...` | Open the link it prints in any browser on the same computer |
| `Couldn't start the survey server.` and a command | Run the command it prints |
| `There are no surveys in survey/ yet.` | You are in another project or folder, or have no surveys yet. Go to the project's folder, or give the survey's path |
| `... isn't a survey.` | The file is not a survey made from the survey template |
| `No such file: ...` | Check the path you typed |
