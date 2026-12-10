# Spec: The Layer View

What `01-the-layer-view.html` shows, in full. The prototype holds this project's real Checks, run on 2026-12-09 at commit `defd1e8` and sorted into the eight parts plan 33 gives them, so it shows how the page will look the first time it is opened here. 🟡 The first screen is an unsure yes from [What does the picture of the layer look like?](https://github.com/rosscarmen71/cross-stack/issues/42), shown again here for the user to look at.

## Behaviors

- **Given** a one-set project with a Run Record, **when** the user says "show me my tests" (or "what's tested?", "open the picture of my tests") in any chat, or runs `python3 <stack>/tools/show-layer` in the project, **then** the page is built from the latest Run Record and the Coverage Maps and opens in the browser, and the chat answers with one line: the headline counts and the page's path.
- **Given** the page opens, **when** the user looks at the first screen, **then** they see, top to bottom: the header (project name, when the tests last ran, the commit, how many approved things in how many parts, the plan filter), the warning if files changed since the run, **What needs you** (four count tiles, then the problems), **How the parts fit together** (the map), and **What is tested in each part** (the table).
- **Given** some things are broken, unknown or wait for the user, **when** **What needs you** is drawn, **then** they are grouped by sign in the order ✗ Broken, ? Don't know, ◉ Needs your eye. Inside a sign, three or more things in one part with the same reason are one row ("65 things are broken: the samples they check in plan/plan-3/ were deleted on 2026-12-08"), and the rest are one row each. Six rows show per sign, then "Show <n> more".
- **Given** every approved thing works, **when** **What needs you** is drawn, **then** it says "Nothing needs you. All <n> things you approved work." and shows the four tiles.
- **Given** the map, **when** it is drawn, **then** each part is a box with its sign, its name and its counts per sign, and an arrow from one part to another means "uses", labelled with the Layer File's words. The parts and arrows come from the Layer File's `## Areas` table. Parts that check things across every part (such as `whole app` and `guides`) stand apart with no arrows.
- **Given** the table, **when** it is drawn, **then** it has one row per part, sorted by sign (broken first) and then by the number of problems, with the part's sign, name and one-line description, a bar of its four counts, and the counts in numbers.
- **Given** the user clicks a part on the map, a row of the table, or a grouped problem row, **when** the click lands, **then** the part's list opens below the table: every approved thing in it, problems first, each with its sign, the requirement in the map's words, the short reason when it is not ✓, and its labels.
- **Given** the user clicks one thing, in the problems or a part's list, **when** the click lands, **then** its card opens (demo 02).
- **Given** the user picks "plan 33 only" in the filter, **when** the page redraws, **then** every count, problem, box, row and list holds only the things whose labels name plan 33 (any of its Tasks), and parts with none are left out of the table and greyed on the map with "not in this plan".
- **Given** the Run Record's commit is not `HEAD`, or the files' fingerprint now differs from the Run Record's, **when** the page opens, **then** the amber warning says how many files changed since and names up to two, says that opening the page never runs the tests, and gives the run command from the Layer File.
- **Given** a Coverage Map lists a Check that the Run Record does not hold, **when** the page draws it, **then** it shows `? Don't know · not run yet`.
- **Given** the Run Record holds Checks that no Coverage Map lists, **when** the page opens, **then** one line under the problems says "<n> tests ran that no map lists. check-coverage-maps will name them."
- **Given** a one-set project with no Run Record, **when** the user asks for the page, **then** it opens with every approved thing as `? Don't know · not run yet`, and a banner with the run command. Nothing is run.
- **Given** a project still filed by plan, **when** the user asks for the page, **then** no page opens, and the chat says in one line that the picture needs the project's tests in one set first, and which plan or skill moves them.
- **Given** a project with no Verification Layer, **when** the user asks for the page, **then** no page opens, and the chat says the project has no tests the stack knows of and offers `/cross-verification`.
- **Given** a finished build, **when** its last chat message is written, **then** it ends with `See all your tests: <path to the page>`, built from the final verification's Run Record (demo 03's spec).

## Rules

- 🟡 The first screen is, in this order: problems on top, the map, the table. The user's earlier suggestion, if it is too much, was to drop the table and open each part's list from the map. The prototype's demo controls show both (A: agreed, B: map only).
- The four signs follow `04-which-sign.spec.md`. Each is a shape and a word, never color alone: ✓ Works (green circle), ✗ Broken (red square), ? Don't know (amber square), ◉ Needs your eye (purple circle).
- A part takes the sign of its worst thing: broken, then don't know, then needs your eye, then works.
- Looking never runs a Check and never changes a file the project's git tracks. The page is written to `<evidence folder>/layer-view.html`, which git ignores, and rebuilt each time it is asked for.
- The page is one self-contained HTML file: no server, no internet, no outside scripts or fonts.
- Work that is not built yet is not shown: only what the Coverage Maps on the current branch list.
- The words on the page are plain: "things you approved", "parts", "works", "broken", "don't know", "needs your eye". `Check`, `Area`, `Run Record` and file paths appear only inside a card's "More".
- It follows the system's light or dark mode, in the Plan View's colors.
- It stays usable with 2,000 approved things: it opens in under 2 seconds on this Mac, and a part's list shows at most 200 rows before "Show <n> more".
- Keyboard: every box, row and problem can be reached with Tab and opened with Enter, and Escape closes a card.

## Examples

| Input | Expected output |
|-------|-----------------|
| This project on 2026-12-09 (real run, plan 33's parts) | The first screen of `01-the-layer-view.html`: 500 things, ✓ 383 · ✗ 66 · ? 43 · ◉ 8. First under ✗ Broken, one row: "65 things are broken: the samples they check in plan/plan-3/ were deleted on 2026-12-08". The table starts with `cross-plan` and `whole app` (✗) and ends with `cross-execute`, `cross-map` and `cross-prototype` (✓) |
| "plan 19 only" | Only `cross-prototype` has things; every other box is greyed |
| `README.md` edited after the run | The amber warning: "1 file changed since: README.md" |
| A project filed by plan, "show me my tests" | "Your tests here are still filed by plan, so they can't be drawn yet. Plan: Move your other projects' tests moves them." No page |

## Not shown in the demo

- The prototype's data was taken from a real run (475 Checks: 383 passed, 66 failed, 25 were skipped as guards of finished plans, 1 crashed) of `python3 -m unittest discover -s test -t .` in a throwaway copy, not from a Run Record, because the runner does not exist yet. Each result was turned into a sign as demo 05 says.
- The parts and the new Check paths are plan 33's first sort. Plans built before plan 33 may add parts, and the real page will show them.
- The proof-run Checks of plan 5 are drawn as "not run yet", as they will be after the move.
- The approved things with no Check come from the old maps' `uncovered` rows. Those whose reason is "only you can approve" or "needs a person" are drawn as ◉ Needs your eye, as plan 34's needs-human Checks will make them. Their pictures are not real.
- "Catches" and "misses" are empty on every real card, because today's Checks do not write them down. Demo 02 shows a filled one.
- The stale warning's file names, and the history dates "when plan 33 is built", are examples.
- Opening from a chat, and the link at the end of a build, cannot be shown in a file. They are in demo 03's spec and Task 39.2's and 39.3's demos.
