# Spec: Changes, new things, slow things and tidying, each as a PR

What Task 46.3 builds, file by file. The behavior is `../demos/01-a-day-with-cross-mode.html` (requests "Make the Save button green", "Let people share recipes", "Search is slow with 5,000 recipes", "Tidy up the storage code" and "and #33"), the paths "a change or something new", "something slow" and "something messy" of `../demos/03-jobs-it-does-itself.html`, and the kinds "Small change", "Something new", "Slow thing", "Tidying" and "A skill" of `../demos/04-its-prs.html`. Made with the spec playbook, because these are skill files with nothing to look at beyond those demos.

## Behaviors

- **Given** `recipe-box`, **when** the scripted user sends `/cross-mode make the Save button green`, **then** the to-do list shows the Feature steps with `how`, the design step, the throughput checkpoint, small commits and `interrogate` skipped with reasons; no `architect`, `arena`, `interrogate`, `swarm` or `/cross-design` runs; the user is asked nothing; and the PR has only `## Why`, `## What you'll see` (real screenshots before and after), `## Risk` and `## Choices made for you`.
- **Given** `recipe-box`, **when** the user sends "let people share recipes", **then** the chat asks exactly one question (who can open a shared recipe) with its recommendation, and after the answer follows `skills/cross-design/playbooks/when-an-agent-asks.md` for how a share is stored, builds it, and lists every small choice under `## Choices made for you`.
- **Given** `/cross-design`'s agent playbook answers "Changes what the user approved: yes", **when** the chat gets the answer, **then** it asks the user right away, keeps building the parts the answer doesn't touch, and builds that part only after the yes.
- **Given** `habit-cli` with 5,000 habits, **when** the user sends "listing my habits is slow", **then** the chat captures a baseline vetted with `benchmark-checklist`, tries the performance mantras cheapest first, measures again the same way, and the PR's `## What you'll see` holds one number before and after with its unit and the number of runs.
- **Given** `habit-cli`, **when** the user sends "tidy the storage module", **then** a test pinning today's behavior is committed before any structure moves, stays green after every step, the PR's `## What you'll see` says "Nothing changes for you.", and `## What changed` shows counts before and after.
- **Given** a tidy-up that finds a real bug, **when** the chat sees it, **then** the bug is kept out of the tidy-up and fixed next as a Found-On-The-Way Bug.
- **Given** a change that alters what an existing test checks ("rename Done to Finished" where a test reads "Done"), **when** the chat makes it, **then** it does not touch that test itself; the test is changed through `playbooks/broken-test.md` steps 3 and 4, and the PR's `## Tests` says which test changed and that its review said ok.
- **Given** a 💡 critique ticket asking for accent-blind search, **when** the user says "do #34", **then** it is done as a change by `feature.md` and the PR closes the ticket.
- **Given** a 🏗️ critique ticket, **when** the user says "fix #33" and then agrees on a design in `/cross-design`, **then** the chat builds the agreed design with `refactoring.md` (or `feature.md` if behavior changes) and the PR closes the ticket.

## Rules

1. **`skills/cross-mode/SKILL.md`**'s `## Where Each Request Goes` gains three rows, and nothing else changes: a change or something new → `playbooks/feature.md`, one Job PR; something slow → `playbooks/perf-issue.md`, one Job PR with one number before and after; something messy that should keep working the same → `playbooks/refactoring.md`, one Job PR.
2. **`skills/cross-mode/playbooks/feature.md`** is poteto-mode's `feature.md` with these changes only:
   - the bold opening's "Delegate implementation." → "Make it yourself, or hand pieces to `cross-mode-chef` helpers when that makes it clearly better [principle-use-helpers-on-purpose].";
   - step 1 gains ", except for a one-line change or code already studied in this chat";
   - step 2 becomes: "Only when there is more than one sensible way to arrange the pieces and other parts depend on the choice, follow `../../cross-design/playbooks/when-an-agent-asks.md` with `Caller: /cross-mode` and the user's request as `Approved`; it runs `architect`. Otherwise skip it with the reason. If its answer changes what the user asked for, ask right away and keep building the rest [principle-shaping-or-settled-work].";
   - step 4: "Delegate code-writing to a subagent using your configured feature model (default `grok-4.7-xhigh-fast`)" → "Write the code yourself, or hand it to a `cross-mode-chef` on the `feature, refactoring` role's model"; the sentences from "When the implementation admits multiple valid shapes" to "with the same review separation." become: "When the implementation admits multiple valid shapes (error handling, abstraction layer, test structure), `arena` can surface the alternatives and its cross-judge guards the pick: use it when that clearly helps, and say why or why not."; a sentence is added: "Make the small choices yourself, and list each under `## Choices made for you`. You may add tests. Never change or delete an existing one: when the change alters what a test checks, `playbooks/broken-test.md` steps 3 and 4.";
   - step 5: "on the matching surface" gains "as `## Working Rules` says";
   - step 6: "Stack follow-ups." is removed;
   - step 7: "before shipping" → "before the PR, when it clearly helps";
   - step 8: "Run **Opening a PR**." → "Follow `playbooks/opening-a-pr.md`.";
   - in the closing paragraph, "subagents" → "helpers". The `**Reply:**` line stays word for word.
3. **`skills/cross-mode/playbooks/perf-issue.md`** is poteto-mode's `perf-issue.md` with: step 1's "via the matching control skill" → "as `## Working Rules` says"; step 3's "If it crosses a function boundary, `architect` first." → the condition and pointer of rule 2's step 2; its "Delegate implementation to a subagent using your configured perf-issue model (default `grok-4.7-xhigh-fast`)." → "Make the change yourself, or hand it to a `cross-mode-chef` on the `perf-issue` role's model [principle-use-helpers-on-purpose]."; step 5 → "Put the measurement in `## What you'll see`: one number before and after, with its unit, measured the same way."; step 6 → "Follow `playbooks/opening-a-pr.md`."; the Hillclimb sentence → "Sustained improvement of one number is a long job: `figure-it-out` until [Plan: /cross-mode: long jobs](https://github.com/rosscarmen71/cross-stack/issues/97) is built." Nothing else changes.
4. **`skills/cross-mode/playbooks/refactoring.md`** is poteto-mode's `refactoring.md` with: step 3's "If the target crosses a function boundary, run the **architect** skill for parallel design exploration of the shape before the move." → the condition and pointer of rule 2's step 2, plus "Tidy only what the user asked about, and mention other mess in one line [principle-shaping-or-settled-work]."; step 5's "Delegate the mechanical edits to a subagent using your configured refactoring model (default `grok-4.7-xhigh-fast`)" → "Make the edits yourself, or hand the mechanical ones to a `cross-mode-chef` on the `feature, refactoring` role's model"; step 6's "via the relevant control skill" → "as `## Working Rules` says"; step 8's "Run **Opening a PR**." → "Follow `playbooks/opening-a-pr.md`.". Nothing else changes.
5. **`skills/third-party/pstack/ADAPTED.md`** gains rows for `poteto-mode feature`, `poteto-mode perf-issue` and `poteto-mode refactoring`, with the changes above in Notes; the `feature` row's Notes says `arena` is guidance, not mandatory (ticket 61).
6. **Lines no rule here touches stay word for word.**

## Examples

| Input | Expected output |
|---|---|
| a comparison of each of the three playbooks with pstack 0.15.36's | differs only in the places of rules 2 to 4 |
| `grep -n "Mandatory" skills/cross-mode/playbooks/feature.md` | nothing |
| `grep -n "grok\|control skill\|Origin\|/loop" -r skills/cross-mode` | nothing |
| the Save button run | at most 2 files and 10 lines changed; at most 2 agents started |
| the slow run's PR | one number with its unit before and after, and the number of runs |

## Not shown in the demo

- The projects, numbers and tickets of the practice runs are made up.
- `/cross-design`'s own session for a 🏗️ ticket is plan 25's, unchanged.
