# Something New

The user wants something that does not exist yet. They get 2 or 3 really different designs, recommended first, and end on one they agree on.

## 1. Sharpen

If the idea is vague, ask before drawing anything, the way `grill-what` asks: one question at a time, about what they want and what done means, never how. Stop once you can say what it must do and who uses it. If it is already clear, skip this step.

## 2. Look

* Read the parts of the project the new thing would sit beside or use, and any `GLOSSARY.md` words and decision records about them. Treat a decision record as settled unless its reason is gone [principle-shaping-or-settled-work].
* When the design depends on a tool, such as a library, a framework or Claude Code skills, read that tool maker's own guide on the point, one or two pages. Note its name and link for the page.
* Tell the user in one line what you looked at.

## 3. Design

Read `../../architect/SKILL.md` and follow only Phase A (ground) and Phase B (sketch), with these changes:

* Give each designer its own folder inside the session folder, `<session folder>/designer-<n>/`. Never a git worktree, because that adds files to the project.
* Use several designers on different models, as `architect` does, unless the question is really small: one file, easy to undo, with nothing else depending on its shape. Then design it twice yourself [principle-use-helpers-on-purpose].
* Architect's Phase B runs `arena`. Run only arena's Phase A (frame) and Phase B (fan out), never its Phase C (cross-judge), D (pick a base) or E (graft), because the user picks.
* Screen every candidate against `../../architect/references/design-red-flags.md`, then keep the 2 or 3 strongest that are really different. Really different means switching later would mean reorganizing, not changing a setting. When only one is good, or the designers all land on one shape, keep 1 and say why. Never make up a second.
* Rank them by the principles in `SKILL.md`, in order. Put the better-organized one first only if it is not harder to use [principle-shaping-or-settled-work].
* Stop there. Never architect's Phase C going straight on, its Phase D or Phase E.

## 4. Show

Write the page (see `SKILL.md`, "The Page") with the designs side by side, recommended first. For each: a name, a picture from the user's project, what is good, what is bad, and the maker's guide it follows when a tool decides it. In the chat, give the same designs in a few lines each and ask which they want.

## 5. The User Picks

* **The recommended one:** go on to step 6.
* **One that is less organized or harder to use:** push back once, in one message: what it would cost them, in their own terms, and "Still <their pick>?". Whatever they answer, go with it. Never push back on that choice again.
* **Every design turned down:** ask what is wrong with them. Draw new ones from that answer, back at step 3.
* **A change to one:** redraw it on the page and ask again.

## 6. End

End as `SKILL.md` says in "How Every Session With The User Ends": the picture and story on the page and in the chat, the code-level sketch folded under them, then "Agree?", then the offer of `/cross-plan`.
