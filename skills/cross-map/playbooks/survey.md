# Survey

## When To Use

The user asks for a Survey ticket ("Make One"), or names a `Survey:` ticket and wants its survey written, changed or saved ("Steps"). A Survey ticket is a tool for the user: it is never chosen without being named, and nothing waits for it.

## Make One

Only when the user asks for a Survey ticket, in any chat on the map, such as "make a survey ticket for how users want to log in".

1. Make the ticket as `SKILL.md` "Tickets" says, named `Survey: ` and its question, such as "Survey: How do users want to log in?", with the label `cross-map:survey` (`**Type:** survey` in a local map). When the user names a decision for it, link that decision's ticket in its `## Question`.
2. Add no "waits for" to or from it.
3. Give its link, and say that it is worked only when they name it, with `/cross-map <map> <ticket>`.

## Steps

1. Read the ticket in full, and the ticket of any decision it names: its question, its options and what is known about it so far.
2. Open `../../cross-survey/SKILL.md` and follow it. Read it directly: the folder is a link, which search tools skip. Give it the ticket's question and the decision it names, if any:

   ```
   Caller: cross-map
   Request: <the ticket's question>
   Context: <the map's destination, and the named decision with its options and background, pasted in>
   ```

   When the ticket names a decision, that decision's options are the options to tick, and its background is the question's Background. Every question `/cross-survey` asks goes to the user.
3. Once the survey file exists, add its path to the ticket as a comment.
4. When `/cross-survey` has saved the survey as sent, add the answer to the ticket and close it. Add nothing to Decisions so far: a survey is not a decision. Until then, free it and leave it open, so the user can come back to it any time.

## Leaves Behind

* **Saved:** the survey's file path and the date it was sent as the answer. Never who it went to.
* **Not saved yet:** the survey's file path in a comment, and the ticket open and free.

## Never

* Make a Survey ticket the user did not ask for, or one while charting.
* Add a "waits for" to or from a Survey ticket, or make any ticket depend on one.
* Send the survey, or record who it went to.
