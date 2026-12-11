# Save

`principle-work-like-a-professional`, read at the start of `SKILL.md`, still holds here.

Opened by step 2 of `SKILL.md` when the user has sent a survey and says to save it. It keeps the survey that was sent out, never the replies. It follows the rules of `SKILL.md`, "The Rules Every Job Follows", Rule 6 most of all.

## Steps

1. **Find the survey** and read it as it stands (`SKILL.md` step 3, items 2 and 5), so the saved survey is the one the user sent, with their own edits.
2. **The date sent** is today, unless the user names another day.
3. **Never who it went to.** Keep no names, addresses or count of the people it went to, even when the user gives them. `Hi [name]` stays as it is.
4. **Not saved yet:** write the survey as it stands into its own file, and mark it as sent by making the first line inside the `SURVEY CONTENT` block `// Sent: <YYYY-MM-DD>`. Give it a new `STORE_KEY` (`SKILL.md` step 3, item 4).
5. **Already saved** (its block has a `// Sent:` line): ask "Overwrite it, or save the change as a new copy?" (Rule 6).
   * **"overwrite"**: replace the saved survey with the one as it stands, with the new date sent.
   * **"new copy"**: write it as a new copy (`SKILL.md` step 3, item 1) with its own `// Sent:` line. The old one is not touched.
6. **Reply** in one or two lines: which file, the date sent, and that who it went to is not kept. When this run came from a `Survey:` ticket, say the survey is saved, so the ticket can close as `/cross-map` says.

## Example

```
You:    I sent it to 8 people. save it
Claude: Saved survey/login.html as sent, 11 Dec 2026. Who it went to is not kept.
```
