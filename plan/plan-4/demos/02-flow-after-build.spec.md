# Spec: /cross-prototype flow, after the build

## Behaviors
- **Given** built options, **when** the person rejects every option, **then** nothing is kept, it says so, and the save question is not asked.
- **Given** an approved prototype whose what did not change, **when** the person saves it into a plan they pick and says yes to the old → new list, **then** the README and the picked option are saved to plan/plan-N/prototypes/<nn>-<slug>/, that plan's how gets specs that link back to it, and any how line the pick contradicts is replaced.
- **Given** an approved prototype in which the person changed the what, **when** the person saves it into a plan they pick and says yes to the old → new list, **then** the README and the picked option are saved to plan/plan-N/prototypes/<nn>-<slug>/, and that plan's how, its what, its demo and any affected task are updated to match.
- **Given** an approved prototype, **when** the person picks project prototypes/, **then** the README and the picked option are saved to prototypes/<nn>-<slug>/ at the project root and no plan file is touched.
- **Given** an approved prototype, **when** the person picks don't save, **then** nothing is saved and no plan file is touched.

## Rules
- Every option contains code that runs. Whatever the prototype exists to compare or decide is real, working code; parts already decided or unrelated may be dummy. The README marks every part real or dummy.
- Every option produces output when output is possible, and visual output when that is possible. A logic option is a clickable page whenever there is something to press or watch. Each option with a page opens in its own tab.
- An option starts tiny and stand-alone. It starts on a copy of the real page or code when the question is how something looks on an existing page, or whether it works with the project's code.
- Each option is at most 600 non-blank code lines and at most 5 files (hard limit). When one won't fit, it stops and asks: cut it down, allow more, or drop it.
- The person can ask for more real code (higher fidelity) at any revision, or for a mix of options, which is built as a new option.
- When the person asks for something that changes the what, it says so and builds it. The demo stays as it is until the plan update.
- The revise loop ends only on the person's explicit verdict: approval of an option, or rejection of every option.
- The save question is asked after every approval, every time, including outside a plan, with exactly four answers: current plan, another plan (both "into a plan"), project `prototypes/`, don't save.
- A saved prototype is a folder `<nn>-<slug>/` holding a one-screen README and the picked option only. The other options are deleted.
- Plan changes are shown as one old → new list and made only after one yes. On a no, the prototype stays saved and the plan is unchanged.
- Prototype code is never written into the project's real source, only into a `prototypes/` folder or scratch.
- No plan file is edited except in the one plan the person picked. Other affected plans are named, not edited.

## Examples
| Input | Expected output |
|-------|-----------------|
| A (the page checks) and B (the server announces) built; the person approves B and picks plan 5 | `plan/plan-5/prototypes/01-plan-view-refresh/` with README and `option-b-sse/` only; after a yes, `plan-5.md` `how` gets specs such as "the server announces a change within 1 s of the file being saved (from prototype …, option B)" |
| Same, but `how` already said "the page checks every second" | The old → new list replaces that line |
| Same, but the person also asked for changed lines to be highlighted | The list also covers plan 5's rules and its demo |
| "A's layout with B's refresh" | A new option C is built; approving it saves only C |
| The person approves and picks project `prototypes/` | `prototypes/01-plan-view-refresh/` at the project root; no plan file changes |
| The person rejects both options | "Nothing kept." The save question is not asked |
| An option grows past 600 non-blank code lines without the person allowing it | Breaks the size rule: a failing case |

## Not shown in the demo
- What real vs dummy code looks like inside an option, and what happens when an option doesn't fit the size limit.
- The README's contents (🟡 unsure).
- A no to the old → new list.
- Whether "into a plan" is the current plan or another one: both behave the same.
- `/cross-execute` reusing a saved prototype's verdict, and `/cross-research` handing "try it" requests to `/cross-prototype`.
