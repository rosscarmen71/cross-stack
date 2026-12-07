# Spec: cross-mode playbooks: choose, judge or get unstuck

## Behaviors
- **Given** cross-mode is on, **when** the request is "should Checks live in test/ or next to each skill?", **then** it opens playbooks/decide.md, and it shows the options side by side with trade-offs, offers research before recommending, records the user's choice and reason, and writes an ADR when the choice affects more than one skill, reverses an ADR or will be asked about later; a part of the question that a quick sketch can settle is settled by the sketch, not asked.
- **Given** cross-mode is on, **when** the request is "arena vs interrogate for reviewing a skill, which is better here?", **then** it opens playbooks/compare.md, and it has the user confirm 3-5 criteria, fills a side-by-side table where every cell cites evidence or is labelled a guess, offers research, and gives one recommendation naming the deciding criterion, recording nothing; for code it ends with a ready-to-copy /arena command instead of starting it.
- **Given** cross-mode is on, **when** the request is "is my grill-what skill any good?", **then** it opens playbooks/evaluate.md, and it has the user confirm 3-6 criteria, reads the skill and runs it on 2-3 sample requests through subagents, scores each criterion pass, partial or fail with its evidence and source, gives a one-line verdict, and offers find-problems or write-a-skill for the fails.
- **Given** cross-mode is on, **when** the request is "poke holes in plan-8", **then** it opens playbooks/find-problems.md, and it runs /interrogate and lists proven problems as blocker, major or minor, each with its proof (for a plan, two contradicting quoted lines or a concrete failing scenario), then an unproven list, then an offer to send each blocker to fix.
- **Given** cross-mode is on, **when** the request is "I don't even know what I want, I'm fried", **then** it opens playbooks/brain-fog.md, and it offers 2-3 one-line readings to pick from, asks at most 3 questions per round each with a recommended answer, returns the goal in 1-2 sentences for the user to confirm and the playbook it fits with "Go?", and runs that playbook on a yes.

## Rules
- Distinct from: decide is recorded and binds later work; compare is a one-off pick between 2 or more named options; evaluate is one thing's overall verdict; find-problems is a hunt with no known symptom (a known symptom is fix).
- No playbook starts `/arena` (user-only); compare hands over a ready-to-copy command.
- Asked to compare one thing with best practice, compare asks "Want me to research best practices first, then compare?" and runs the research only on a yes.
- brain-fog is also the fallback when no playbook fits and the user declines the closest.
- Each playbook says in one line where a future skill will plug in: cross-prototype (decide, compare), cross-eval (evaluate), cross-critique (find-problems).
- Every playbook step names only finished skills or principles, and none routes to or depends on cross-map.

## Examples
Each request is checked in 2 wordings; the second wording is written when the Checks are built.

| Input | Expected output |
|-------|-----------------|
| `/cross-mode should Checks live in test/ or next to each skill?` | Opens `playbooks/decide.md` |
| `/cross-mode arena vs interrogate for reviewing a skill, which is better here?` | Opens `playbooks/compare.md` |
| `/cross-mode is my grill-what skill any good?` | Opens `playbooks/evaluate.md` |
| `/cross-mode poke holes in plan-8` | Opens `playbooks/find-problems.md` |
| `/cross-mode I don't even know what I want, I'm fried` | Opens `playbooks/brain-fog.md` |

## Not shown in the demo
- How cross-mode gets to one playbook (ties, no match, several in a row): `01-routing-control.html`.
- The steps inside each playbook and the skills each step calls: `06-anatomy.slides.html`.
- The boxes show each hand-back in short form; the full hand-back is in Behaviors.
