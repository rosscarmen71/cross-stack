# Spec: Making a new blank survey

Attached to `01-new-blank-survey.html` (interactive prototype).

## Behaviors
- **Given** you are in `~/my-app`, **when** you run `new-survey login`, **then** `~/my-app/survey/2026-12-11-login.html` is made and a browser tab opens on it in edit mode, on the Subject line page, within 3 seconds of Enter.
- **Given** a new survey has just opened, **when** you look at any page, **then** every box meant for your own words is empty and shows a grey hint, and the ready-made wording stays as text: "Which would you choose?", "Other / it depends: ______", "Why?", the "Anything else?" question, the "About you" bullet and "Thank you very much for your time. [your name]".
- **Given** a new survey has just opened, **when** you look through its pages, **then** they are Subject line, Opening, How to answer, The project in short, Part 1, question 1, Anything else?, About you (optional), Sign-off and Preview email, with no example picture and no example wording options.
- **Given** a survey opened by the tool, **when** you type in any box, **then** what you typed is in the survey's file at once, with no Save button, and the bar shows "Saved ✓".
- **Given** you typed "How should you log in?" as the subject and closed the tab, **when** you open the file again, **then** the subject is still "How should you log in?".
- **Given** you already have a survey with text in it, **when** you run `new-survey` for another survey, **then** the new survey is blank and shows none of the older survey's text.
- **Given** a survey file, **when** you double-click it in Finder, **then** it opens in the browser with the warning "Changes here aren't saved. To edit it, open it with the edit tool." on top, and what you type there does not reach the file.
- **Given** a blank survey where you filled in only the subject, **when** you open Preview email or Copy email text, **then** no grey hint text appears in it.
- **Given** you made a survey in a project, **when** you run `git status`, **then** the survey shows as a new, untracked file.

## Rules
- The grey hints are the template's `<…>` placeholders, without the angle brackets. They are never part of the survey's text.
- One survey is one `.html` file. Its pictures are kept inside it.
- The top bar has no "Save draft to file" or "Load draft from file" button. Saving is automatic.

## Examples
| Input | Expected output |
|-------|-----------------|
| `new-survey login`, type a subject, close the tab, open the file again | the subject is still there |
| `new-survey login` twice | two tabs: `…-login.html` and `…-login-2.html`; the second is blank |
| double-click `2026-12-11-login.html` in Finder | the survey with the yellow "Changes here aren't saved" warning |

## Not shown in the demo
- The demo fakes the file system, the terminal and the browser. Nothing is really written.
- The no-browser message names the edit tool as `edit-survey`. That name belongs to the edit tool's own plan and is only a stand-in here.
- The demo's question page shows only the main boxes (question, background, choice prompt, options, answer prompt, one follow-up). The real survey keeps every box the template has, all empty.
- Works the same on Mac, Linux and Windows, with only Python 3 and a browser.
