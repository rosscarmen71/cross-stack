# Research

> **Switched off.** The user has not yet said that `/cross-research` is ready. Until they do and this note is deleted, start no research. Leave research tickets open and not taken, skip them when you choose a ticket, and tell the user which ones are waiting for this.

## When To Use

A decision waits for a fact from outside this project, such as documentation, an API or what others do. The ticket finds the fact. What to do about it is a separate ticket that waits for this one.

## Steps

1. Take the ticket before anything else.
2. Open `../../cross-research/SKILL.md` and follow it. It runs in the background and asks the user nothing. Several research tickets can run at once, each with its own call.

   ```
   Caller: cross-map
   Request: <the ticket's question>
   Context: <the map's destination and the answers this ticket relies on, pasted in>
   ```
3. **It succeeds:** post the report text, unchanged, in the ticket as a comment headed `## Research findings`, split as `../trackers/github.md` "Longer than one comment" says. In a local map, append it to the ticket file. Close the ticket without the user, as step 3.7 of `SKILL.md` says for a settled ticket, then update the rest of the map as step 3.9 says. Do this in a charting chat too.
4. **It fails:** add notes, tell the user what went wrong, and ask whether to retry. Keep the ticket open and taken until they say yes, so that no other chat starts it again without asking.

## Leaves Behind

* **Found:** the facts as the answer, with a link to the first `## Research findings` comment.
* **Failed:** notes with what went wrong.

## Never

* Decide anything. If the findings settle a question, the ticket for that question still goes to the user.
