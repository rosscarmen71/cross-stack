# Spec: The front door

What Task 46.1 builds, file by file. The behavior is `../demos/01-a-day-with-cross-mode.html` (requests "How does the shopping list get built?", "Find everything wrong with my app" up to the door opening, and "Make a plan for dark mode") and `../demos/02-where-a-request-goes.html`. Made with the spec playbook, because these are skill files with nothing to look at beyond those demos.

## Behaviors

- **Given** this Task is built, **when** the scripted user types `/cross-mode how does the shopping list get built?` in `recipe-box`, **then** the first message says what it understood, the answer has a picture (an ASCII or drawn diagram) plus text with each claim labelled measured, worked out or guessed, and `git status`, `git branch --list` and `git worktree list` are unchanged.
- **Given** the same chat, **when** the user then sends "find everything wrong with recipe-box", **then** the next message contains `Opening /cross-critique on recipe-box…` and the transcript shows `skills/cross-critique/SKILL.md` read with no question before it.
- **Given** the same chat, **when** the user sends "make a plan for dark mode", **then** no `cross-plan` or `cross-map` file is read, the reply says `/cross-mode` doesn't write plans or maps and offers to build dark mode, ending "(yes/no)".
- **Given** research is not ready, **when** the user asks "how do other apps do login?", **then** `/cross-research` is neither read nor offered, and the answer says it is a guess.
- **Given** a request that fits no row ("move every screen to the new router"), **when** the chat routes it, **then** it says it is using `figure-it-out` and the transcript shows `skills/figure-it-out/SKILL.md` read.

## Rules

1. **`skills/cross-mode/SKILL.md`** keeps its frontmatter and its work-like-a-professional line unchanged, and gains, in this order:
   1. `# Cross Mode` above the existing line, so the line stays in the first 15 lines after the frontmatter.
   2. `## Goal`: rule 1 of `../demos/01-a-day-with-cross-mode.spec.md`, in at most 5 lines.
   3. `## Start`: (a) it stays on for every later message until the user says stop or starts a new chat; (b) the first-message rule (demo 01 rule 5, poteto-mode's first Non-negotiable trigger, word for word except "subagent brief" → "helper's brief"); (c) ask first only if the request could mean two really different things, with a recommendation; (d) a request about work that exists only in the user's folder is asked about first (demo 01's third behavior); (e) open a to-do list whose first items are the matched playbook's steps, copied word for word, a skipped step kept as `skip: <reason>` (poteto-mode's "Playbooks" paragraph). Task 46.2 adds the catch-up line here.
   4. `## Always`: rules 6 to 11 of demo 01's spec, one line each, numbered.
   5. `## Where Each Request Goes`: a table with columns `The user asks for` and `What happens`, and this Task's rows: a question about the project → `playbooks/investigation.md`, no change and no PR; building an approved plan → opens `/cross-execute`; finding problems → opens `/cross-critique`; a design question, or seeing the design before a job → opens `/cross-design`; seeing a few versions → opens `/cross-prototype`; what others do → opens `/cross-research` once the user has said it is ready, until then answered from one or two trusted pages and marked as a guess; a plan or a map → never opened or offered, offer to do the job itself; large or cross-cutting work, a long job, or anything else → `figure-it-out`. Then rules 2, 3, 4, 6, 7 and 8 of `../demos/02-where-a-request-goes.spec.md` as short bullets.
   6. `## Working Rules`: poteto-mode's "Non-negotiables" bullets, adapted as rule 3 below.
   7. `## Principles`: poteto-mode's "Principles" section word for word, plus one group **This stack** listing `principle-work-like-a-professional`, `principle-shaping-or-settled-work`, `principle-use-helpers-on-purpose` and `principle-maker-never-has-the-last-word`, each with the one line of its own description's "Apply at…".
   8. `## Autonomy`: poteto-mode's "Autonomy" section, adapted as rule 4 below.
   9. `## Writing the reply` and `## Comments`: poteto-mode's sections word for word, except that "PR link as `https://github.com/<owner>/<repo>/pull/<number>`" stays and one bullet is added to "Writing the reply": "**A picture whenever you explain.** A diagram, a table or a screenshot, plus text."
2. **What stays out of `SKILL.md`** in this Task: `## Helpers` and `## Its Job PR` (Task 46.2), and the rows for jobs that change the project (Tasks 46.2 to 46.4). Until 46.2, a request for a job that changes the project goes to `figure-it-out`.
3. **`## Working Rules`** copies each poteto-mode Non-negotiable bullet with these changes only:
   - the first-message bullet moves to `## Start` (rule 1.3b);
   - "→ the **how** skill" gains ", except for a one-line change or code already studied in this chat (ticket 37)";
   - the `AskQuestion` bullet keeps its first four sentences, with `AskQuestion` → "asking the user" and "Sketch it via the Prototype playbook (`playbooks/prototype.md`)" → "Try it in a throwaway script in a scratch folder outside the project"; the sentences about a full-autonomy grant are removed (long jobs, ticket 97);
   - "Code crossing a function boundary → the **architect** skill" becomes "More than one sensible way to arrange the pieces, and other parts depend on it → follow `../cross-design/playbooks/when-an-agent-asks.md` with `Caller: /cross-mode` and the user's request as `Approved`; it runs `architect` [principle-shaping-or-settled-work]";
   - the `swarm`/`arena` and `interrogate` bullets gain ", when it clearly helps; the agent judges (ticket 61)", and `swarm`'s gains "Tell the user how many agents and why before starting them";
   - "Agent-facing prose also follows the **create-skill** skill (Cursor's built-in…)" → "Agent-facing prose also follows `skill-creator`";
   - "Shipping UI / IDE / CLI → the matching control skill…" becomes "Proving UI or CLI work → the project's own `verify-<app>` skill if it has one; otherwise drive it yourself: a page in headless Chrome, a command by running it, a full-screen terminal app in `tmux`. With none, say in one line that `/create-verification-skill` could make one. For bug fixes, reproduce first on the same surface yourself.";
   - removed, each with a row note in `ADAPTED.md`: the `deslop` and `no-comments` bullets (Task 46.2 puts them in `playbooks/opening-a-pr.md`), the Babysit and Shipping bullets (merging is the user's; looking after a PR is ticket 97), and the Bugbot bullet (Cursor only);
   - kept word for word: the principles grounding paragraph, data shape first, throughput checkpoint, `unslop`, `technical-writing`, `benchmark-checklist`, broken skill mid-task, and `show-me-your-work`.
4. **`## Autonomy`** keeps "Just do it." and "No is an acceptable answer." word for word; "Always pause" gains ", publishing a security problem, and anything else that can't be undone"; the "Session overrides" line is removed (ticket 97).
5. **`skills/cross-mode/playbooks/investigation.md`** is poteto-mode's `investigation.md` with: step 1's "**why** skill" → "the related commits and PRs, read yourself with `git log`, `git blame` and `gh pr view` (`why` is the user's to start)"; step 3 gains "with a picture"; "hand back to the user and re-route to Bug fix or Feature" → "say what the change would be, and start it only when the user asks". Nothing else changes.
6. **The ten empty playbooks** (`brain-fog.md`, `build.md`, `compare.md`, `decide.md`, `evaluate.md`, `explain.md`, `find-problems.md`, `fix.md`, `report.md`, `research.md`) are deleted.
7. **`skills/third-party/pstack/ADAPTED.md`** gains rows: `poteto-mode` (`skills/poteto-mode/SKILL.md` → `skills/cross-mode/SKILL.md`, "the user (a door)") and `poteto-mode investigation` (`skills/poteto-mode/playbooks/investigation.md` → `skills/cross-mode/playbooks/investigation.md`), each with the changes of rules 3 to 5 summarized in Notes.
8. **Guides.** `docs/skill-catalogue.md` "The cross skills" gains a `cross-mode` row: "Does almost any job in your in-depth way: answers questions, fixes, changes, builds, speeds up and tidies, each as one PR you merge, and opens the other cross skills when a request asks for them. Never writes plans. Adapted from pstack's poteto-mode." `docs/picking-a-skill.md` "The skills you call yourself" gains a first row: `/cross-mode` | "You want almost any job done, or a question answered, in your in-depth way" | "An answer, or the job done and proven as one PR you merge". `README.md` L230 becomes "`/cross-mode`'s long jobs (working alone until done, looking after a PR and the rest) are not written yet; it uses `figure-it-out` for them." No other line of these files changes.
9. **Lines no rule here touches stay word for word.**

## Examples

| Input | Expected output |
|---|---|
| `grep -c "^## " skills/cross-mode/SKILL.md` after this Task | 9: Goal, Start, Always, Where Each Request Goes, Working Rules, Principles, Autonomy, Writing the reply, Comments |
| `ls skills/cross-mode/playbooks` | `investigation.md` only |
| `grep -n "cross-plan\|cross-map" -r skills/cross-mode` | only lines that also say "never" |
| `python3 -m pytest test/test_doors.py test/test_work_like_a_professional.py` | passes unchanged |
| a line-by-line comparison of `investigation.md` with pstack 0.15.36's | differs only in the three places of rule 5 |

## Not shown in the demo

n/a
