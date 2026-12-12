### Prototype

## When To Use
The Actionable Item is a decision the Sub-plan leaves open, and building something throwaway is the cheapest way to settle it.

## Steps

**You own the design decision, not the code. The prototype is a throwaway instrument. The real build follows Feature.**

The one playbook where the Laziness Protocol's "smallest change" and the verification bar invert. Speed over polish, code quality does not matter, no planning. The rigor is in picking the right design cheaply. Propose variations the user didn't ask for, throw an approach away and try another.

0. **Look for a saved prototype first.** Saved prototypes live in the project root's `prototype/<name>/` folder, on the user's computer only: worktrees do not have it. Read the plan's and Sub-plan's links to `prototype/<name>`, read each `<project root>/prototype/<name>/note.md` they name, and list the rest by running `<stack root>/tools/show-prototype` in the project root. Look in `prototype/` first; old `prototype/<name>` branches, listed as "old branch", come after it. If one's note answers this decision, follow its decision, add the build as the next Actionable Item, and stop here. Reuse only the parts its note lists as real, and only through the normal checks; never the parts it lists as fake (decision records 0010 and 0047). To see the pick's code, open it with `show-prototype <name>`, which unpacks `pick.zip` outside the project; never unpack it into `prototype/` or your worktree.
1. Scope the decision the prototype exists to make: which layout, which interaction, which density, or for an empirical fork which behavior, timing, or approach. No decision means no prototype. Route to Feature.
2. Gather references when the design space is open. Search for prior art, summarize a moodboard of themes, palettes, and layouts, pick directions as `./handle-task.md`, "Choices", says before building. Skip when the direction is set.
3. Build throwaway in your scratch folder, separate from production source. Nothing of it is committed. For a visual decision, vanilla HTML/CSS/JS or the lightest stack that renders the idea, CDN deps, a dev server with hot reload. For a behavioral or timing decision, the smallest script that exercises the question. No production framework, no tests, no abstractions.
4. When comparing alternatives, build them behind one switcher (buttons or a keypress), each variant labeled. This is the **exhaust-the-design-space** principle skill made cheap.
5. Verify on the matching surface. For a visual decision, screenshot each variant and drive the interaction. For a behavioral or timing decision, observe the thing you are deciding by logging the timing, printing the output, or watching the render. The observation is the test here, not an assertion.
6. Decide as `./handle-task.md`, "Choices", says. When the decision is a `Major Change` and `Mode` is `Hands-on`, report `needs-human` of kind `major change` with the alternatives, tradeoffs and a recommendation, and add `offer /cross-prototype` to it when seeing versions run would help the user choose. The output is the decision plus the throwaway artifact, not shippable code. Hand the chosen direction to **Feature** (or `/cross-design` for the shape) for the real build: add it as the next Actionable Item (`./task-decompose.md`, "Changing The List").

**Report**, in the notes for `road map evolution` (`handle-task.md` step 5.4): the variants explored, the evidence (screenshots for a visual decision, the observed output or timing for a behavioral one), tradeoffs, your recommendation, and the scratch path. Say plainly that the prototype is throwaway.