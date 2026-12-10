# Spec: Choices a professional would make

The detail behind slides 3 and 6 of `plan/plan-42/demos/01-a-build-that-solves-problems.slides.html` and paths 3 to 9 of `plan/plan-42/demos/02-when-something-is-in-the-way.html`. Rules 14 to 17 and 24 to 28 of `plan/plan-42/demos/01-a-build-that-solves-problems.spec.md` hold; this file adds the exact wording.

## Behaviors

- **Given** `cross-execute-chef`'s Default Run Settings, **when** `/cross-execute` step 0 shows them, **then** the table has no `Undecided choices` row and no `Fix attempts` row, and the `Mode` row's notes say what Mode decides about a Major Change.
- **Given** a plan that leaves open which library draws a chart, **when** the builder reaches it in either Mode, **then** it picks the one a top professional would pick for this project, as long as it fits the plan, and its report has `- <the choice> · why: <one line>` under `Choices made`.
- **Given** a Major Change in `Hands-on`, **when** the builder reaches it, **then** it reports `needs-human` of kind `major change`, and the record's `Recommendation` holds its pick and why.
- **Given** a Major Change in `Hands-off`, **when** the builder reaches it, **then** it makes its pick and its report has `**Major changes made:** <what> · <why> · <how to undo it>`, which becomes the first line of the Task PR's `## Bad news`.
- **Given** an Actionable Item no row of `task-decompose.md` step 5's table asks for, **when** the request cannot really work without it, **then** it is kept and listed under `Choices made` with why.
- **Given** an open design choice that other parts depend on, **when** the builder reaches it, **then** its transcript shows it reading `skills/cross-design/SKILL.md` and `playbooks/when-an-agent-asks.md`, and its report lists the answer with the one line why.
- **Given** a plan that links `prototype/date-picker`, **when** the builder reaches the date picker decision, **then** it reads that branch's note with `tools/show-prototype date-picker` or `git show`, follows its decision, and builds no throwaway prototype for it.
- **Given** a `Hands-on` Major decision where seeing versions run would help, **when** the record reaches the main agent, **then** the main agent offers `/cross-prototype` in one line, and on a yes opens it in the chat and passes its verdict back as the answer.

## Rules

1. **`cross-execute-chef`.** The `Undecided choices` row is deleted. The `Mode` row's notes gain: "It also decides what happens with a `Major Change` the plan did not settle: `Hands-on` asks first, and `Hands-off` makes the pick a top professional would make and puts it first in the PR's `## Bad news`. Every other open choice is decided the same way in both: see `handle-task.md`, `Choices`."
2. **`handle-task.md`, Rules For The Execution Sub-agent.** The `Undecided choices` bullet becomes:
   "**Choices** the plan leaves open, and anything the work needs that `Permissions` do not mention, such as adding a library, deleting a file your own work created or a design choice, are yours to decide as a top professional would, as long as it fits the plan (`principle-work-like-a-professional`). List each under "Choices made" with one line why. Ask first, by reporting `needs-human`, only for: a `Major Change` when `Mode` is `Hands-on`; anything that cannot be undone, in either Mode; and anything that would change what the user approved and has no other way. In `Hands-off` a `Major Change` is made, and listed under "Major changes made". A design choice other parts depend on goes to `/cross-design` first."
3. **`handle-task.md` step 1.** The brief's Run Settings list names `Mode` and no longer names "the rule for undecided choices" or "fix attempts".
4. **`handle-task.md` step 5.4.** The report gains `- **Major changes made:** <each: what · why · how to undo it, or "none">` after `Choices made`.
5. **`task-decompose.md` step 5.** "An item that appears in no row: drop it. It is work the Sub-plan does not ask for." becomes "An item that appears in no row: drop it, unless the request cannot really work without it. Then keep it, and list it under "Choices made" with why. (`principle-work-like-a-professional`)"
6. **`feature.md` step 2.** "`architect` for the shape." becomes "Follow the shape the plan settled. If the plan left open a design choice that other parts depend on, read `../../cross-design/SKILL.md` and follow its `playbooks/when-an-agent-asks.md` yourself, then build its answer. Never redo a design the plan settled. (`principle-shaping-or-settled-work`)"
7. **`feature.md` step 7** keeps its `interrogate` line until Task 42.5 moves it, and "Settle what it leaves open by the Run Settings' rule for undecided choices" becomes "Settle what it leaves open as `handle-task.md`, "Choices", says".
8. **`bug-fix.md` step 3** "If it crosses a function boundary, `architect` first." becomes "If the fix needs a design choice that other parts depend on, ask `/cross-design` as `feature.md` step 2 says. A bug the design caused still gets a small fix; say so in your report."
9. **`refactoring.md` step 3** "If the target crosses a function boundary, run the **architect** skill for the shape before the move." becomes "If the plan left the target shape open and other parts depend on it, ask `/cross-design` as `feature.md` step 2 says, before the move."
10. **`prototype.md`.** A new step 0: "**Look for a saved prototype first.** Read the plan's and Sub-plan's links to `prototype/<name>` branches, and list the project's saved prototypes with `<stack root>/tools/show-prototype`. If one's note answers this decision, follow its decision, add the build as the next Actionable Item, and stop here. Reuse only the parts its note lists as real, and only through the normal checks; never the parts it lists as fake (decision record 0010)." Steps 2 and 6: "by the Run Settings' rule for undecided choices" becomes "as `./handle-task.md`, "Choices", says", and "With `hands-on`, report `needs-human` with the alternatives, tradeoffs, and a recommendation." becomes "When the decision is a `Major Change` and `Mode` is `Hands-on`, report `needs-human` of kind `major change` with the alternatives, tradeoffs and a recommendation, and add `offer /cross-prototype` to it when seeing versions run would help the user choose."
11. **`/cross-execute` non-negotiable 4.** Its last sentence "Anything `Permissions` do not mention is an undecided choice, handled by the `Undecided choices` Run Setting." becomes "Anything `Permissions` do not mention is a choice the agent makes as a top professional would, asked first only as `handle-task.md`, "Choices", says."
12. **`/cross-execute` step 4.4.** "the choices made under the Run Settings' rule for undecided choices" becomes "the choices made, and every Major Change made without the user (Hands-off), first".
13. **`/cross-execute` step 1.4, main agent.** One sentence: "When a record says `offer /cross-prototype`, offer it in one line; on a yes, open `/cross-prototype` here, in the chat, and pass its verdict on as the answer."
14. **The plan template** `skills/cross-plan/templates/plan.md`, the `permissions` note: "Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting." becomes "Anything not listed here is a choice the Execution Agent's builders make as a top professional would, asking first only about a `Major Change` in `Hands-on` and anything that cannot be undone." Existing plan files are not changed.
15. **Guides.** `docs/execution-settings.md` loses the `Undecided choices` row and its two-column table's `hands-off`/`hands-on` row "The work needs a library the plan never mentioned" says "picks as a top professional would, in both modes". `docs/when-it-asks-you.md`'s row "The plan leaves a choice open, such as adding a library · only with `Undecided choices` set to `hands-on`" becomes "A `Major Change` the plan did not settle · only in `Hands-on`", and a row "Anything that can't be undone · always" is added. Its settings table loses `Undecided choices`.
16. **Decision record 0006** gains one sentence at the end of its first paragraph of "Changed by" lines: "Changed by the decision record "`Undecided choices` is folded into `Mode`": there is no `Undecided choices` setting." It names the new record by its title, because the record gets its number only from the words entry (plan 36), which runs after every Task.

## Examples

| Situation | Hands-on | Hands-off |
|---|---|---|
| Which chart library, the plan says nothing | picks, `Choices made` | picks, `Choices made` |
| How event colors are saved (Major) | asks, with a recommendation | picks; first line of `## Bad news` |
| Delete the old sample data in the real database | asks | asks |
| Where the delete rule lives, other parts call it | `/cross-design`, then builds it | `/cross-design`, then builds it |
| A `/cross-design` answer flagged "different from what you approved" | another way first, then asks | another way first, then asks |
| The plan links `prototype/date-picker` with pick B | builds B's way | builds B's way |
| Which date picker, no saved prototype, Major, two looks worth seeing | asks and offers `/cross-prototype` | picks; `## Bad news` |
| A login form with no "forgot password" link, which the Sub-plan didn't list, for an app whose users can't reset otherwise | kept, `Choices made` | kept, `Choices made` |

## Not shown in the demo

- How "a top professional" picks: by the builder's judgment, guided by `principle-work-like-a-professional`. No list of preferred libraries.
- Practice run 4 runs the same plan twice, once in each Mode.
