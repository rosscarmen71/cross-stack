# Spec: The Layer View shows one living suite and every plan's history

Builds on plan 9's Layer View (`plan/plan-9/demos/01-layer-view.html`, approved, not yet built). Only what this plan adds or changes is listed here.

## Behaviors
- **Given** the one living suite, **when** you open the Layer View with no filter, **then** it shows every Check grouped by area (what it checks), never by the plan that asked for it, and the totals line ends with `· <n> not built yet · <n> uncovered · <n> quarantined · 0 skipped`.
- **Given** any Check, **when** you look at its row, **then** it carries `made by plan N`, plus `changed by plan M, …` and `cited by plan K` tags when later plans changed or cited it.
- **Given** you click a Check, **when** the detail panel opens, **then** it shows the requirement the Check proves **today** (quoted, with the plan item it comes from) and a **History** section: the plan and date that made it, and for every later change the requirement before → after, the plan, the date and the one-line why. A fix that kept the requirement shows as "(requirement unchanged; …)". A citation shows as "(same requirement, cited, no new Check)".
- **Given** you pick a plan in the filter, **when** the filter changes, **then** the view shows every item that plan asked for, made, changed or cited, as proven today, plus a **Retired** group (struck through, not counted) for that plan's items that a later plan retired, and for items this plan retired.
- **Given** a plan is picked, **when** the view renders, **then** the plan's **record** shows under the overview: done date, items → how they are proven today, changed older Checks, retired, missed impacts, guards ("passed throughout, removed"), quarantined. For a plan in progress it shows the expected-red count and "Not done until every Check for its own items is green".
- **Given** you click a retired item, **when** the detail opens, **then** it shows the history ending in `→ retired ← plan M, <date>: "<why>"` and explains that the deletion was listed in plan M and approved in its review.
- **Given** a Check is red on `main` and no running plan caused it, **when** you open the view, **then** a red banner says so, when you were told, and that no new plan run starts on this baseline until you decide. "Show it" opens the Check, whose detail has a **Who owns this red** section naming you and the Judge's read (regression, stale or flaky, with the cause).
- **Given** the view of `main` while plan B is in progress, **when** you look at it, **then** plan B's unfinished Checks are not there, an older Check that plan B is changing still shows the requirement it had before plan B, and nothing is expected red.
- **Given** the view of plan B's own branch, **when** you look at it, **then** plan B's new and changed Checks are there, `expected red` with a `not built yet` tag until they are built, and they do not raise the red-on-main banner.
- **Given** a quarantined Check, **when** you look at it, **then** it has its own state (⏸ quarantined), and its why gives the reason, the date and the deadline, and says it never counts as a pass.
- **Given** a run-scoped guard of a plan in progress, **when** you look at the Guards area of that plan's branch, **then** it sits under "Plan N run only (never reaches main)". `main` holds no run-scoped guard.

## Rules
- The suite never holds a skipped Check: the totals always read `0 skipped`.
- A retired item is never counted in any total and never shown without a filter.
- Every state keeps its own shape: quarantined is ⏸.
- Areas stay ordered worst first, with quarantined between error and uncovered: fail, error, quarantined, uncovered, expected red, pass.

## Examples
| Input | Expected output |
|-------|-----------------|
| On `main`, filter: plan 2 | 3 Checks, two of them `changed by plan A`; record "Items: 41 → 39 proven today, 2 changed later (by plan A)" |
| Click `test_offers_new_demo_ideas_after_approval` | History: plan 2 "at least 2 new ideas" → "at least 3 new ideas" ← plan A: "missed impact: …" |
| Filter: plan 3 | live refresh ⏸ quarantined; road map table `changed by plan A` (brittle-Check fix); Retired: "Plan View polls every 2 s — retired by plan A" |
| On `main`, look for the word-cap Check | "at most 900 words", pass |
| On plan B's branch, filter: plan B | The word-cap Check says "at most 700 words" and is expected red, with 2 new Checks also expected red and 1 run-scoped guard; "Nothing failing" |
| Click "Show it" in the red banner | `test_catalogue_lists_every_skill`; owner: you; Judge's read: regression from hand-edit commit `4c1d9e0` |

## Not shown in the demo
- The data is fake and the date is a made-up 2026-12-14. Plans A and B are invented. The "Showing" switch stands in for opening the view in the project folder or in plan B's own copy of it.
- Plan 9 says "exactly six states". This plan adds `quarantined` as a seventh, which the user approved. Plan 9's `stale` overlay and Task filter are left out here only to keep the demo small; they are unchanged.
- `expected red` means what plan 9 says: the work the Check is for is not built yet.
- Where the history and records are stored: `plan/plan-14/task-1-demos/01-map-and-record.spec.md`.
