# Spec: cross-mode playbooks: understand something

## Behaviors
- **Given** cross-mode is on, **when** the request is "why does cross-execute use worktrees?", **then** it opens playbooks/explain.md, and it answers with a visual plus text in which every claim cites file:line, an ADR or a commit (anything not found is labelled a guess), and ends with a research offer; if the user still does not understand it tries once more with a different visual, then offers /im_not_following.
- **Given** cross-mode is on, **when** the request is "what are best practices for skill descriptions?", **then** it opens playbooks/research.md, and it names the /cross-research Output Type that fits (here best-practices), returns the findings with their sources without asking again, and suggests the next playbook when there is an obvious one.
- **Given** cross-mode is on, **when** the request is "summarise what changed in the repo this week", **then** it opens playbooks/report.md, and it reads git history, plan files and pull requests for the last 7 days unless told otherwise, returns at most 10 one-sentence bullets grouped by plan or skill each citing its source, one timeline or table, and an offer to publish it as a private page that it never acts on without a yes.

## Rules
- Distinct from: explain is for answers that live in this repo; research is for answers outside it; report is for what happened.
- explain never runs research without the user's yes. Typing a research request is itself the yes.
- report never publishes without the user's yes.
- The report playbook says in one line where just-show-me will plug in.
- Every playbook step names only finished skills or principles, and none routes to or depends on cross-map.

## Examples
Each request is checked in 2 wordings; the second wording is written when the Checks are built.

| Input | Expected output |
|-------|-----------------|
| `/cross-mode why does cross-execute use worktrees?` | Opens `playbooks/explain.md` |
| `/cross-mode what are best practices for skill descriptions?` | Opens `playbooks/research.md` |
| `/cross-mode summarise what changed in the repo this week` | Opens `playbooks/report.md` |

## Not shown in the demo
- How cross-mode gets to one playbook (ties, no match, several in a row): `01-routing-control.html`.
- The steps inside each playbook and the skills each step calls: `06-anatomy.slides.html`.
- The boxes show each hand-back in short form; the full hand-back is in Behaviors.
