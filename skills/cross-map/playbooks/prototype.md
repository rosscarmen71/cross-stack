# Prototype

## When To Use

The ticket's question is easier to react to than to describe: how something should look, behave or work.

## Steps

1. Check that the `cross-prototype` skill is installed. If it is not, this ticket is not ready: say that it waits for that skill. Never prototype in another way.
2. Open `../../cross-prototype/SKILL.md` and follow it:

   ```
   Caller: cross-map
   Request: <the ticket's question>
   Context: <the map's destination, its notes, and the answers this ticket relies on, pasted in>
   ```

   That skill decides how many ways to show, asks the user before it builds, and revises with them. Every question it asks goes to the user.
3. The result is right only when the user says so.
4. `/cross-prototype` saves it on a branch of its own. Link to that branch from the ticket, and save nothing again.

## Leaves Behind

* **The user says one is right:** their pick, the changes they asked for and why, with a link to any saved files.
* **They do not:** notes with what was shown and their reasons.

## Never

* Pick for the user.
* Use prototype code in the project's own code, or merge its branch.
