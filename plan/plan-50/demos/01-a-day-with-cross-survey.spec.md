# Spec: A day with cross-survey

## Behaviors
- **Given** the user types `/cross-survey <topic>` or names it, or a `Survey:` ticket's chat opens it, **when** it starts on a new survey, **then** it asks exactly three things first (who will answer, what the user will decide from the answers, how long it may take them) and only then writes the draft.
- **Given** a draft is written, **when** it is shown, **then** it is open in the survey editor (`skills/cross-survey/templates/survey.html`), and the survey's opening says how long it takes.
- **Given** a survey of any length, **when** it is written, **then** it is as long as the topic needs, and Claude never warns about its length.
- **Given** a Background or "What I've read" needs a fact Claude has not checked, **when** the draft is written, **then** Claude offers `/cross-research` (yes/no), and without a yes it writes `[needs a source]` in that place.
- **Given** the topic is a fact that research could find, **when** the user asks for a survey on it, **then** the survey is still written, and its Background says the fact is not known.
- **Given** the people answering are experts or are people who use the user's work, **when** the survey is written, **then** the steps and parts are the same, and the words fit those readers.
- **Given** the user's words hold a private detail (a real person's name with contact details, money, someone else's business, the user's own life), **when** a survey is generated, changed, extended or combined, **then** before writing anything Claude lists every such detail and asks yes or no for each, and each detail without a yes is written as `[left out: private]`.
- **Given** a survey, **when** the user asks for a change, **then** the changed survey opens in the editor, with a list of every change (changed, added, deleted) and "Nothing else changed".
- **Given** a saved survey, **when** a change, an added question or anything else would alter it, **then** Claude asks "Overwrite it, or save the change as a new copy?" every time, and overwrites only on the user's yes.
- **Given** a survey, **when** the user asks to add a question about something, **then** Claude writes that one question in full (elaboration, background, options to tick, "Why?", follow-ups, sources), fits it to the readers, puts it in place, and says where it went.
- **Given** two or more surveys, **when** the user asks to combine them for a purpose, **then** Claude ticks the parts it would take and says why. The user changes the ticks or names parts. Claude offers to merge overlapping questions and asks which to keep where two ask the same thing. It rewrites the picked questions for the new readers without being asked, listing every change. Then the user edits it as with Change.
- **Given** a survey was sent, **when** the user says to save it, **then** it is kept as sent with the date it was sent, and never with who it went to.
- **Given** a `Survey:` ticket on a map names a stuck decision, **when** the survey is generated, **then** that decision's options become the options to tick, and its background becomes the Background.
- **Given** a `Survey:` ticket, **when** its survey is saved, **then** the ticket closes.

## Rules
- Never a made-up fact or source. Every source in a survey was opened.
- Never a leading question. Two questions in one is allowed.
- Never overwrite a saved survey without the user's yes.
- Only the user puts a `Survey:` ticket on a map. No agent ever makes a ticket wait for a `Survey:` ticket, or makes anything depend on one.
- `/cross-survey` is never offered. Only the user or a `Survey:` ticket opens it. No other skill creates a survey.
- Claude never sends the email. It stops once the survey is ready. 🟡 (agreed, but unsure)
- "Survey" means the thing sent out, never the replies.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-survey how should people log in to my app?` | The 3 questions, then a draft in the editor whose opening says how long it takes |
| "add a question about forgotten passwords" on a saved survey | A full new question, and "Overwrite the saved survey, or save a new copy?" |
| "combine gym prices and login, for gym members" | Both surveys listed with Claude's ticks and reasons, then merge offers, then the adapted survey with a list of changes |
| A survey to the gym's staff naming "Anna Berg, 0412 555 019" | "Keep it? (yes/no)" before writing, then `[left out: private]` on a no |
| `Survey: How do users want to log in?` in front of `Grill: Should we add passkeys?` | No "blocked by" link between them. The grill's three options are the options to tick. |

## Not shown in the demo
- Where saved surveys live, their file name and format: plan 49 decides them.
- The three tools that run without Claude (new blank survey, open to edit, open to read): their own plans.
- The exact wording of `SKILL.md`, the playbooks and the `cross-doors.md` line: written in the build.
- No checks are run for this plan. The user uses the skill and reports problems.
