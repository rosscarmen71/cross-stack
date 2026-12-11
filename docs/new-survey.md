# Start a new survey: `new-survey`

`new-survey` is a terminal command. It makes a new blank survey and opens it in your browser, ready to edit. Everything you type is saved into the survey's file at once. There is no Save button. You do not need Claude Code, an account or the internet to use it.

- [When to use it](#when-to-use-it)
- [Set it up once](#set-it-up-once)
- [Try it](#try-it)
- [Where the survey goes, and its name](#where-the-survey-goes-and-its-name)
- [What it does and does not touch](#what-it-does-and-does-not-touch)
- [If something goes wrong](#if-something-goes-wrong)

## When to use it

A survey is the questions you send to people for their answers: an opening, numbered questions with background and options, and a sign-off, kept as one file.

| You want to | Use |
|---|---|
| Write a new survey yourself | `new-survey login` |
| Start one, and pick the name when it asks | `new-survey` |

## Set it up once

It needs Python 3 and a browser, and nothing else. From the root of this repo, in zsh:

```sh
echo "alias new-survey='$PWD/tools/new-survey'" >> ~/.zshrc
```

In bash, write to `~/.bashrc` instead. In Windows PowerShell:

```powershell
Add-Content $PROFILE "function new-survey { python '$PWD\tools\new-survey' @args }"
```

Then open a new terminal.

To skip the setup, give the full path wherever this page says `new-survey`, such as `python3 /path/to/this/repo/tools/new-survey login`.

## Try it

**1. Make a survey.** Go to any folder inside your project, such as `~/my-app`, and run:

```
$ new-survey login
Made survey/2026-12-11-login.html
Opened it in your browser. What you type there is saved into the file.
```

A browser tab opens on the survey's first page, the subject line. Every box for your own words is empty, with a grey hint that disappears when you type. The ready-made wording, such as "Which would you choose?" and "Thank you very much for your time.", is already there as text.

**2. Write in it.** Type the subject, such as "How should you log in?", and go through the pages. The bar at the top shows "Saved ✓" after each change.

**3. Close the tab.** Your text is in `survey/2026-12-11-login.html`. Nothing else needs saving.

**4. Make another one.** Run `new-survey login` again the same day:

```
$ new-survey login
Made survey/2026-12-11-login-2.html
Opened it in your browser. What you type there is saved into the file.
```

The first survey is not changed. The new one is blank and shows none of the first one's text.

**With no name.** Run `new-survey` alone and it asks:

```
$ new-survey
Name for the survey: login
Made survey/2026-12-11-login.html
Opened it in your browser. What you type there is saved into the file.
```

Press Enter without typing a name, and it makes nothing:

```
$ new-survey
Name for the survey:
No name given. Nothing was made.
```

## Where the survey goes, and its name

- **In a project** (inside a git repository), the survey goes in `survey/` in the project's top folder, even when you run it from a subfolder. It makes `survey/` if it is missing.
- **Outside any project,** it goes in `survey/` in the folder you are in, and says so:

  ```
  $ cd ~
  $ new-survey gym
  Made survey/2026-12-11-gym.html
  You are not in a project, so it went in survey/ in this folder.
  Opened it in your browser. What you type there is saved into the file.
  ```

- **The file name** is `<yyyy-mm-dd>-<name>.html`, with your computer's date. The name keeps only lowercase letters, digits and dashes:

  | You type | The file |
  |---|---|
  | `new-survey login` | `2026-12-11-login.html` |
  | `new-survey "Login & 2FA?"` | `2026-12-11-login-2fa.html` |
  | `new-survey login` again the same day | `2026-12-11-login-2.html`, then `-3` |
  | `new-survey "???"` | nothing: the name needs letters or digits |

  The name only names the file. It fills in nothing inside the survey: the subject line starts empty.

## What it does and does not touch

- It never writes over a file that already exists. When the name is taken, it adds `-2`, `-3` and so on.
- If it stops partway, from an error or Ctrl-C, it removes the half-made file.
- One survey is one `.html` file, with its pictures inside it. In a project, `git status` lists it as a new file. Nothing adds `survey/` to an ignore list: you choose whether to commit it, as with `plan/`.
- It opens the survey through the survey server (`skills/cross-survey/tools/serve-survey.py`), which writes what you type into the file. It starts the server if it is not running, and leaves it running for the next survey. The server answers only on your own computer (127.0.0.1), refuses any save without the secret in the tab's address, and writes only `.html` files directly inside a `survey/` folder.

## If something goes wrong

| What you see | What to do |
|---|---|
| `command not found: new-survey` | [Set it up](#set-it-up-once), then open a new terminal |
| `Couldn't open a browser. Open it with:` and a command | The survey was made. Run the command it prints, or open the address it prints in any browser |
| `That name has no letters or digits` | Give a name with at least one letter or digit, such as `new-survey login` |
| `You are not in a project` and you expected one | You ran it outside your project's folder. Go to a folder inside the project and run it again. The survey it made stays in `survey/` in the folder you were in |
| The survey shows "Changes here aren't saved. To edit it, open it with the edit tool." | You opened the file straight from disk, such as by double-clicking it. What you type there is not saved. To edit it, run `python3 /path/to/this/repo/skills/cross-survey/tools/serve-survey.py /path/to/survey/2026-12-11-login.html` |
| A tab says it is from an older survey server | The server was stopped, for example by a restart. Open the survey again with the command above |
