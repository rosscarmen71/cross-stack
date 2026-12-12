# Prototype

## When To Use

The ticket's question is easier to react to than to describe: how something should look, behave or work.

## Steps

1. **Ask first, every time.** Offer it in one message ending with "(yes/no)": the ticket's name, and that `/cross-prototype` will propose a few rough versions to try before it builds anything. Start nothing until they answer. On a no, free the ticket, leave it open, and say so. Never prototype in another way.
2. On a yes, read `../../cross-prototype/SKILL.md` directly (the folder is a link, which search tools skip) and follow it:

   ```
   Caller: cross-map
   Request: <the ticket's question>
   Context: <the map's destination, its notes, and the answers this ticket relies on, pasted in>
   ```

   That skill decides how many ways to show, asks the user before it builds, and revises with them. Every question it asks goes to the user.
3. The result is right only when the user says so.
4. `/cross-prototype` saves it in the project's `prototype/<name>/` folder, on this computer only. Name that folder in the ticket, with the name `/cross-prototype` reports (it may be `calendar-2` when `calendar` is taken), as `Prototype: prototype/<name>/ (this computer only)`, and save nothing again.

## Leaves Behind

* **The user says one is right:** their pick, the changes they asked for and why, and the `Prototype: prototype/<name>/ (this computer only)` line.
* **They do not:** notes with what was shown and their reasons.

## Never

* Pick for the user.
* Use prototype code in the project's own code, or commit or push anything in `prototype/`.
