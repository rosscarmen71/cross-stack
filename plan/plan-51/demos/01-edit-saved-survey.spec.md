# Spec: Open a saved survey to edit it

Attached to `01-edit-saved-survey.html` (interactive prototype).

## Behaviors
- **Given** `survey/2026-12-11-login.html` exists and no tab has it open, **when** you run `edit-survey login`, **then** it prints "Opened survey/2026-12-11-login.html for editing." and a browser tab opens on that survey in edit mode, ready to type, within 3 seconds of Enter.
- **Given** the tab `edit-survey` opened, **when** you type in any box, **then** the text is in the survey's file at once and the bar shows "Saved ✓"; closing the tab and running `edit-survey login` again shows the text.
- **Given** two surveys whose names contain "log", **when** you run `edit-survey log`, **then** it lists them numbered and asks "Which one? (1-2):", and opens the one whose number you type.
- **Given** surveys in `survey/`, **when** you run `edit-survey` with no word, **then** it lists every survey newest first, numbered, and opens the one you pick.
- **Given** no survey's name contains the word, **when** you run `edit-survey signup`, **then** it prints "No survey matches "signup"." and the surveys that are there, and opens nothing.
- **Given** a full path to a survey inside a `survey/` folder, **when** you run `edit-survey survey/2026-12-11-login.html`, **then** it opens that survey.
- **Given** the survey is open in a tab, **when** its file is changed from outside the tab (Claude, another tab, a text editor), **then** within 2 seconds the tab shows the file's new content and "Updated: this survey was changed outside this tab."; what you type afterwards saves on top of the new content, and no change from either side is lost.
- **Given** the survey is open in a tab, **when** you run `edit-survey login` again, **then** a second tab opens; typing in either shows up in the other within 2 seconds.
- **Given** a survey made with the old editor (it has `STORE_KEY`), **when** you run `edit-survey` on it, **then** it is moved to the new editor with its questions, pictures, wording options and `Sent:` line unchanged, the tool says "<file> used the old editor. It now uses the new one: your questions, pictures and wording are unchanged.", and it opens.
- **Given** an old-editor survey and a draft downloaded from it with "Save draft to file" in the Downloads folder, newer than the file, **when** you run `edit-survey` on it, **then** it names the draft and its time and asks "Use the draft? (y/n)"; `y` moves it to the new editor with the draft's content, `n` with the file's; the draft is left in Downloads either way.
- **Given** a survey marked sent by /cross-survey's save, **when** you open it, **then** the tab shows "Sent on <date>. Changes here change the copy you sent." on top, and editing works as usual.
- **Given** a survey file outside any `survey/` folder, **when** you run `edit-survey ~/Downloads/pricing.html`, **then** it says "Only surveys in a survey/ folder can be edited." and asks to copy it to `survey/<today>-pricing.html`; `y` copies and opens the copy, `n` does nothing; the original is never changed.
- **Given** the survey is open, **when** its file is deleted or renamed, **then** the tab shows "This survey's file is gone. Changes here aren't saved." and writes nothing.
- **Given** the tab is open, **when** the survey tool is no longer running (such as after a restart), **then** the tab shows "Not saved: the survey tool stopped. Run edit-survey <name> to go on." and the bar shows "Not saved".
- **Given** no browser can be opened, **when** you run `edit-survey login`, **then** it prints the link to open and which survey it edits.

## Rules
- It changes no file but the survey you named, and only by your typing, a move to the new editor, or a copy into `survey/` you said yes to.
- It never loses words you typed.
- It needs no internet, account or Claude: Python 3's standard library and a browser, on macOS, Linux and Windows.
- It looks in the project's top `survey/` folder, also from a subfolder; outside any project, in `survey/` in the current folder.
- A word matches a survey when the file name contains it, ignoring case.

## Examples
| Input | Expected output |
|-------|-----------------|
| `edit-survey login` (one match) | Opens `survey/2026-12-11-login.html` |
| `edit-survey log` (two matches) | Numbered list, then opens the one picked |
| `edit-survey` | Every survey, newest first, then opens the one picked |
| `edit-survey signup` (no match) | "No survey matches…", the list, nothing opened |
| `edit-survey ~/Downloads/pricing.html`, then `y` | `survey/2026-12-11-pricing.html` made and opened; Downloads file unchanged |
| Claude adds Q4 while the tab is open | Tab shows Q4 and "Updated: …" within 2 s |

## Not shown in the demo
- The real 3-second timing, the real browser, and the real file on disk: the "On disk" line is faked.
- How the tab notices a change (it is drawn as instant in the demo; the rule is within 2 seconds).
- Windows and Linux.
- The link's port and token are made up.
