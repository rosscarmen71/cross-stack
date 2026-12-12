# Research

## When To Use

A decision waits for a fact from outside this project, such as documentation, an API or what others do. The ticket finds the fact. What to do about it is a separate ticket that waits for this one.

## Steps

1. **Ask first, every time.** Offer it in one message ending with "(yes/no)": the ticket's name, and that `/cross-research` runs in the background for a few minutes. Several ready research tickets can share one message, and the user can say yes to some. Start nothing until they answer. On a no, leave the ticket open and not taken, and offer it again the next time the map is opened.
2. On a yes, take the ticket before anything else.
3. Open `../../cross-research/SKILL.md` and follow it. It runs in the background and asks the user nothing. Several research tickets can run at once, each with its own call.

   ```
   Caller: cross-map
   Request: <the ticket's question>
   Context: <the map's destination and the answers this ticket relies on, pasted in>
   Save: yes
   ```

   It saves the report as `research/<nn>-<topic>.md`, the save path `/cross-research` picks in its step 4, and git skips `research/` on this computer only.
4. **It succeeds:**
   1. **Make its page** beside the saved report: `python3 ../../cross-research/report-page/make-page.py research/<nn>-<topic>.md --saved`, run from the project root, with the path resolved from this file's folder. It writes `research/<nn>-<topic>.html`. Open nothing.
   2. **Post the report** in the ticket as a comment headed `## Research findings`: the report text, unchanged, which is the saved `.md` below its frontmatter, then a last line `Saved: research/<nn>-<topic>.md (and .html), this computer only`. Split it as `../trackers/github.md` "Longer than one comment" says, with the Saved line at the end of the last part. In a local map, append the same to the ticket file. When the saved file is missing, post the returned text unchanged, without the Saved line, and add a note that it was not saved.
   3. Close the ticket without the user, as step 3.7 of `SKILL.md` says for a settled ticket, then update the rest of the map as step 3.9 says. Do this in a charting chat too.
5. **It fails:** add notes, tell the user what went wrong, and ask whether to retry. Keep the ticket open and taken until they say yes, so that no other chat starts it again without asking.

## Leaves Behind

* **Found:** the facts as the answer, with a link to the first `## Research findings` comment.
* **Failed:** notes with what went wrong.

## Never

* Decide anything. If the findings settle a question, the ticket for that question still goes to the user.
