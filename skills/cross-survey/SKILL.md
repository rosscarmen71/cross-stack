---
name: cross-survey
description: Write a survey the user sends to people for their views, from a topic they name or a stuck decision in a map or plan, and open it in the survey editor. Also changes a survey, adds one question to it, combines parts of several surveys into one, and saves the survey that was sent. It never sends the email.
disable-model-invocation: true
---

# Cross Survey

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

The playbooks live at `./playbooks/` beside this file, and the editor at `./templates/survey.html`. Open each playbook only when step 2 picks it.

## Goal

Give the user a survey they can send to people for their views: experts, or people who use their work. Claude writes it with checked facts and fair questions, in words that fit the people answering, and opens it in the survey editor. The user edits it there, copies the email text and sends it themselves.

A **survey** is the thing sent out, never the replies. This skill stops once the survey is ready. It does nothing with replies: the user reads those themselves.

## Non-Negotiables

* **Opened only on purpose.** Only the user, or a `Survey:` ticket the user put on a map, opens this skill. Nothing offers it, and no other skill makes a survey.
* **Never a made-up fact or source.** Every source in a survey was opened, and anything unchecked is `[needs a source]` (Rule 1).
* **No private detail without a yes** for that detail (Rule 5).
* **A saved survey is never overwritten** without the user's yes to "Overwrite it, or save the change as a new copy?" (Rule 6).
* **Claude never sends the email.** It never asks who the survey goes to, and never keeps it.
* **The editor stays as it is.** `./templates/survey.html` is never changed. Each survey is a copy of it, and only the copy's `SURVEY CONTENT` block is filled in.

## The Rules Every Job Follows

Every playbook follows these rules. They are written here once, and the playbooks point to them by number.

1. **Only checked facts.** A fact in a survey comes from the user, from the map or plan the survey came from, or from a page Claude or `/cross-research` opened in this chat. A source goes in "What I've read" only when it was opened and says what the survey says it says, written as author, title and link, with `(opened)`. When a fact is needed and not checked:
   * write `[needs a source]` in its place;
   * once the survey is open, offer `/cross-research` as `rules/cross-doors.md` "Offers" says: one message naming the door, the fact it would look up, what the user gets (the fact with the pages it opened as sources) and that it runs in the background for a while, ending with "(yes/no)". Start nothing until the user answers. One offer covers every unchecked fact of the survey;
   * on a yes, open `/cross-research` (`../cross-research/SKILL.md`) with `Caller: cross-survey`, a `Request:` naming each fact and a `Context:` saying what the survey asks and who answers it. Put what it found in place of each `[needs a source]`, with the pages it opened as sources. This changes the survey: follow Rule 6 and list the changes as `playbooks/change.md` step 5 does;
   * on a no, or no answer, `[needs a source]` stays.

   Never write a study, a number or a quote that nobody opened, such as "92% of people prefer passkeys (Smith, 2024)" when there is no such study.
2. **Never a leading question.** Ask so that every answer is as easy to give, such as "Which would you choose?", never "Don't you agree passkeys are safer and easier?". The options to tick cover the real choices fairly, and the last is always `Other / it depends: ______`. Two questions in one is allowed when they are best answered together.
3. **Words for the people answering.** Experts and people who use the user's work get the same steps and the same parts. Only the words change: experts get their field's terms, and everyone else gets plain words and everyday examples. For example, "Would you ship WebAuthn passkeys with a password fallback?" for login experts, and "Would you like to log in with your face or fingerprint instead of a password?" for an app's users.
4. **As long as it needs, and says how long.** A survey is as long as its topic needs. The opening always says about how long it takes, such as "It takes about 12 minutes." Count about 2 minutes for each numbered question. The short pages around them, such as the opening and the sign-off, are not counted. Never warn about the length, and never cut a question only to make it shorter.
5. **Private details: a yes for each, first.** A private detail is a real person who could be found (a name with a phone number, email or address), money, someone else's business, or the user's own life. Before anything is written, list every private detail that would go into the survey and has no yes yet, all in one message, numbered, and ask "Keep each one? (yes/no for each)". Keep only the details with a clear yes. Write each other one as `[left out: private]`. When nothing is private, ask nothing. The survey file may end up in a public repository, which is why each detail needs its own yes.
6. **A saved survey: overwrite or new copy, every time.** A survey is saved once `playbooks/save.md` has marked it as sent, with a `// Sent:` line in its `SURVEY CONTENT` block. Before anything would change a saved survey, ask "Overwrite it, or save the change as a new copy?", every time, even when the user answered it before. Name the survey and the date it was sent, such as "login is saved (sent 11 Dec)." Write nothing to the saved file until the answer:
   * **"overwrite"**, or another clear yes to overwriting: change that file.
   * **"new copy"**: make a new file as step 3 says, copying the saved one, and make the change there. The saved file is not touched.
   * **anything else**: ask again. Never overwrite on a guess.

   A survey that is not saved yet is changed in place, with no question.

## The Steps

### 1. Take The Request

1. **Copy steps 1 to 4 of this skill into the to-do list tool** before anything else, and keep it updated.
2. **Note where it came from:** the user's words in chat, a plan the user names, or a `Survey:` ticket on a map. From a ticket, read the ticket. From a named plan, read the decision the user means in it.

### 2. Pick The Job

Match the request to one of the five jobs, and open its playbook:

| The user wants | Job | Playbook |
|---|---|---|
| A new survey on a topic or a stuck decision | Generate | `playbooks/generate.md` |
| A survey edited: words changed, parts moved, questions dropped | Change | `playbooks/change.md` |
| One more question in a survey | Add a question | `playbooks/add-question.md` |
| One survey built from parts of two or more | Combine | `playbooks/combine.md` |
| The survey they sent kept | Save | `playbooks/save.md` |

When the request fits more than one job, or none, ask which one in a single question naming the jobs that could fit, such as "Change the login survey, or start a new one from it?". Start nothing until the user answers. A `Survey:` ticket with no survey yet is Generate.

A request about the replies, such as reading or counting them, is none of these: say this skill only writes and keeps the survey that is sent out.

### 3. Where Surveys Live

Surveys are made and opened with the two tools the user runs too, `new-survey` and `edit-survey`. Run them from the project root as `python3 <stack>/tools/new-survey` and `python3 <stack>/tools/edit-survey`, where `<stack>` is two folders above this file's real location (`~/.claude/skills/cross-survey` is a link to it). Every playbook works this way:

1. **One file per survey**, from the moment it is generated: `survey/<yyyy-mm-dd>-<name>.html` in the project root, as `new-survey` names it. `<name>` is a few lowercase words from the topic, joined by `-`, such as `survey/2026-12-11-login.html`. A new copy takes `new-survey`'s next free name: `survey/<today>-<name>.html`, or `-2`, then `-3`, when that is taken, such as `survey/2026-12-11-login-2.html`.
2. **Find a survey** the user names the way `edit-survey` matches it: a survey matches when its file name contains the word, ignoring case, and an exact name wins, such as `login` for `2026-12-11-login.html`. When more than one could fit, ask which. When none does, say so and list what is there, newest first.
3. **Make a survey file** by running `new-survey <name>`, which makes it from `./templates/survey.html` and opens it, and then filling in only the block between `SURVEY CONTENT: fill in this block` and `END OF SURVEY CONTENT`. Fill it as the comment at the top of the template says: `SURVEY`, its items, and `OPTIONS` and `FIGURES` when a question has wording or picture options. Never change anything outside that block. A new copy is the file copied byte for byte to the name of item 1.
4. **Write into the file.** Every change goes into the survey's file, inside its `SURVEY CONTENT` block. A tab open on it shows the change by itself within 2 seconds, with "Updated: this survey was changed outside this tab.", and keeps what the user typed there.
5. **Read before any change.** The first time a job touches a survey in this chat, open it with `edit-survey` (item 6) before reading it: a survey made with an older editor is moved to the current one, and `edit-survey` asks the user about any newer draft of it. Then read the survey's file, and nothing else, as the survey as it stands: questions, wording, pictures and order. Everything the user typed in the editor is already in it. An item or a line the user unticked in the editor has `keep:false`: leave it so, and the list of changes names it as "Left out, as you unticked it".
6. **Open it for the user** with `edit-survey <path>`, every time a job ends with a survey to look at, unless item 5 already opened it with `edit-survey` in this job. It prints "Opened <path> for editing." When it prints a link instead, because no browser opened, pass the link on in the reply. When it stops at one of its questions, such as "Use the draft? (y/n)", ask the user that question and run it again with their answer as input, such as `echo y | python3 <stack>/tools/edit-survey <path>`.

### 4. End

Every job ends with the survey open, or saved, and a short reply: what was done, the list of changes when the playbook asks for one, and the `/cross-research` offer of Rule 1 when a fact is unchecked. The user copies the email text from the editor's **Copy email text** and sends it themselves. Claude never sends it, and never asks who it goes to.
