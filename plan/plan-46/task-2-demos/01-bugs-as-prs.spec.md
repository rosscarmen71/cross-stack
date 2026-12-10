# Spec: Bugs fixed the pstack way, each as a PR

What Task 46.2 builds, file by file. The behavior is `../demos/01-a-day-with-cross-mode.html` (requests "The shopping list shows eggs twice" and "fix #31"), `../demos/03-jobs-it-does-itself.html` (paths "a bug" and the three critique-ticket paths) and `../demos/04-its-prs.html` (every kind). Made with the spec playbook, because these are skill and agent files with nothing to look at beyond those demos.

## Behaviors

- **Given** `recipe-box` in the sandbox, where two recipes that both need eggs show eggs twice, **when** the scripted user sends `/cross-mode the shopping list shows eggs twice when two recipes both need eggs`, **then** the chat reproduces it on the real page, finds the cause with runtime evidence, commits a failing test before the fix, and ends with one Job PR whose `## Why` gives the cause and whose `## Tests` quotes the test failing before and passing after.
- **Given** the same job, where "Eggs" and "eggs" are also listed apart, **when** the first PR is open, **then** a second Job PR fixes that, from a Job Branch stacked on the first, with `> **Merge #<first> first.**` and "**You didn't ask for this.**" first in `## Bad news`, and no issue is created.
- **Given** a ❌ sub-issue made by `/cross-critique` in the sandbox, **when** the user says "fix #<n>", **then** the chat reads the issue and its parent with `gh issue view`, starts from its "Proof", confirms its "Root cause" with runtime evidence before trusting it, fixes the places its "The same mistake elsewhere" lists in the same PR, and the PR's `## Why` says `Closes #<n>`.
- **Given** a ❌ ticket in a `critique/` file and no GitHub remote, **when** the user names the file, **then** the fix is committed on a local Job Branch and the chat says why there is no PR; if the ticket file is on the default branch, the same branch changes its first line to `Status: closed`, and if it is not, the chat changes that line in the user's folder when the user says they merged the branch.
- **Given** a ticket whose first line or GitHub state is closed, **when** the user asks for it, **then** the chat says in one line that it is closed and does nothing unless the user says they still want it.
- **Given** a job under way, **when** the user says "stop for today", **then** the work is committed on the Job Branch, nothing is pushed, `resume.md` in its scratch folder says what is done, what is next and what was tried, and no PR is opened.
- **Given** a fix that did not help, **when** the next try starts, **then** the first fix is undone, the next try is made by a fresh `cross-mode-chef` whose brief lists what was tried, and there is no limit on tries.
- **Given** `cross-mode-chef` runs `gh pr merge 3` or `git push origin main`, **when** the hook sees it, **then** it is refused.
- **Given** a finished job, **when** the fresh `cross-judge-chef` checks it, **then** it runs the real app, tries something the job's own tests did not, looks for cheating, and runs `git diff --diff-filter=MDR --name-only <base>...<branch>`: any changed or deleted existing test without a Check Review `ok` is a `send back`.
- **Given** the project has an open Job PR that was merged on GitHub while the chat was closed, **when** `/cross-mode` starts, **then** it first runs `tools/pr-watch check --jobs` and handles the merge as `job-pr` says, before the request.

## Rules

1. **`skills/cross-mode/SKILL.md`** gains, and changes nothing else:
   - in `## Start`, as its first item: "First, run `tools/pr-watch check --jobs` and handle what it prints, as `../job-pr/SKILL.md` "After It Opens" says.";
   - in `## Where Each Request Goes`, two rows: a bug → `playbooks/bug-fix.md`, one Job PR; a `/cross-critique` ticket → `playbooks/critique-ticket.md`;
   - `## Helpers`, after `## Autonomy`: (a) defaults, models and fresh-by-default are the Subagents section of `../third-party/pstack/claude-code.md`, with `cross-mode-chef` wherever it says `general-purpose` for a code-writing helper, and the model from the role line of the job's playbook (`bug-fix`, `feature, refactoring`, `perf-issue`); (b) rules 12 to 15 of `../demos/01-a-day-with-cross-mode.spec.md`, each with its principle in brackets; (c) poteto-mode's "You own every subagent's work. Review the diff and write your own summary…" paragraph, word for word with "subagent" → "helper";
   - `## Its Job PR`, right after `## Helpers`: one line "Every job that changes the project ends in one Job PR: follow `playbooks/opening-a-pr.md`, which follows `../job-pr/SKILL.md`.", one line on a Found-On-The-Way Bug, then the table of `../demos/04-its-prs.spec.md` "Examples" with its rule 1 for titles. At most 20 lines.
2. **`skills/cross-mode/playbooks/bug-fix.md`** is poteto-mode's `bug-fix.md` with these changes only:
   - the bold opening: "Delegate investigation and the fix to subagents, stay in the lead." → "Do the investigation and the fix yourself, or hand a piece to a `cross-mode-chef` when that makes it clearly better [principle-use-helpers-on-purpose].";
   - step 1: "via the control skill (Non-negotiables)" → "as `## Working Rules` says for proving UI or CLI work";
   - step 2: "the **why** skill for regression history" → "the related commits and PRs, read yourself with `git log`, `git blame` and `gh pr view`"; the sentence about Cursor's `/loop` is removed; "before the step-3 architect/interrogate fan-out" → "before step 3";
   - step 3: "If it crosses a function boundary, `architect` first." → "If it crosses a function boundary and other parts depend on how it is arranged, follow `../../cross-design/playbooks/when-an-agent-asks.md` first. If the design caused the bug, the fix still stays small: say so, and offer a redesign, which starts only on a yes [principle-shaping-or-settled-work]."; "Delegate implementation to a subagent using your configured bug-fix model (default `grok-4.7-xhigh-fast`) with a specific scope." → "Make the fix yourself, or hand it to a `cross-mode-chef` on the `bug-fix` role's model with a specific scope.";
   - after step 4, a new step: "If the fix didn't help, undo it. A fresh `cross-mode-chef` makes the next try, with the list of what was tried, and must try something different [principle-maker-never-has-the-last-word]. Two fixes that failed on one assumption: test the assumption before a third (`principle-attack-the-premise`). There is no limit on tries. Ask the user only at a real dead end, saying exactly why.";
   - step 5 gains: "You may add tests. Never change or delete an existing one: `playbooks/broken-test.md` steps 3 and 4.";
   - a new step before the last: "Another bug found on the way: keep it out of this job. Once this PR is open, fix it next as its own job, with its own PR (`## Its Job PR`). Make no ticket.";
   - the last step: "Run **Opening a PR**." → "Follow `playbooks/opening-a-pr.md`."
   The `**Reply:**` line stays word for word.
3. **`skills/cross-mode/playbooks/opening-a-pr.md`** is poteto-mode's `opening-a-pr.md` with:
   - **Worktree:** "Work in the Job Branch's worktree, made as `../../job-pr/SKILL.md` "The Job Branch" says, before the first change. Helpers work in it too." plus pstack's sentences on several helpers on one branch and on a snarled worktree, word for word. The "Dirty branch" sentence is removed (the Job Branch never starts from the user's folder).
   - **Commits:** word for word, except "Each commit is a future PR: landable, ordered to tell the story." → "Order them to tell the story."
   - **PRs:** "Run `/deslop` from `cursor-team-kit` over the diff before commit" → "Before the commit, tidy the diff: remove what a careful person on this project would not write: comments that only narrate, checks for things that cannot happen inside trusted code, loose types such as `any`, and style that does not match the file around it." The rest of the paragraph stays (`/no-comments` before review, `/technical-writing`, then `/unslop`).
   - **Titles** and **Descriptions:** the first sentence of each stays; the type list and the section list are replaced by "as `../../job-pr/SKILL.md` says, with the special parts of `## Its Job PR`".
   - **Forge**, **Built-in PR tool** and **Readiness:** replaced by "Use `gh`, as `job-pr` says. Open the PR ready, never as a draft."
   - **Size and stacks:** "One job, one PR. A bug found on the way is its own job and PR, stacked only when it needs this job's change."
   - **Babysit:** "Opening a PR starts only `tools/pr-watch wait --jobs` in the background, as `job-pr` says. Post the URL. Looking after a PR on request is a long job." The subagent paragraph is replaced by "A helper never opens a PR."
   - **A new last part, Checking and opening,** as numbered steps: 1. a fresh `cross-judge-chef` briefed "check a /cross-mode job" (none for a change to only wording) [principle-maker-never-has-the-last-word]; 2. fix each `send back`, then check again, with no limit; 3. write the description in the Job Branch's scratch folder; 4. the PR Review, as `job-pr` says; 5. push the Job Branch and open the PR; 6. start the watcher; 7. the final reply, opening with the user's goal.
4. **`skills/cross-mode/playbooks/critique-ticket.md`** is new, with sections:
   - **Read it:** on GitHub, `gh issue view <n> --json title,body,state,comments` and its parent; without GitHub, `critique/<nn>-<slug>/<file>.md` and `00-parent.md`; a closed ticket gets one line and nothing else unless the user still wants it. A problem kept in a `private-<problem>.md` file is fixed, its PR says only that it fixes a security problem found by `/cross-critique`, with no way to use it, and the chat asks before pushing on a public project.
   - **Its kind:** ❌ → `bug-fix.md`, starting from "Proof", with "Root cause" a hypothesis confirmed by runtime evidence before it is trusted, and the places in "The same mistake elsewhere" fixed in the same PR; 💡 → the matching row of `## Where Each Request Goes` (a change, something slow, or a tidy-up); 🏗️ → opens `/cross-design` on the ticket, and once a design is agreed, builds it as the matching job if the user asked for a fix, or offers to if they only asked about it.
   - **Closing it:** as `../demos/04-its-prs.spec.md` behaviors 4 and 5.
5. **`skills/job-pr/SKILL.md`**'s "The Job Branch" gains one line, and nothing else changes: "A bug found during a job whose fix needs that job's change starts from that job's Job Branch, and its PR says `> **Merge #<n> first.**` as plan 38's first lines do."
6. **`agents/cross-mode-chef/AGENT.md`** is new: frontmatter `name: cross-mode-chef`, a description ("A helper for one piece of a /cross-mode job, started by the chat running /cross-mode. Never runs /cross-mode itself."), no fixed `model`, and `hooks` with plan 38's `guard-main.py` (`python3 "$HOME/.claude/hooks/cross-guard-main.py" cross-mode-chef`) on `Bash`. Its body: the work-like-a-professional line in its first 15 lines; read `skills/cross-mode/SKILL.md` in full from the path in the brief; work only in the worktree the brief names; never push, open a PR or merge; never change or delete an existing test; return what is done, what isn't and any surprises (`principle-use-helpers-on-purpose`).
7. **`agents/hooks/guard-main.py`** accepts `cross-mode-chef` as a fifth agent name, with the same table of refused commands.
8. **`agents/cross-judge-chef/AGENT.md`** gains a short section, **Checking a /cross-mode job**: the brief holds the user's request word for word, the Job Branch and its worktree; run the real thing as the user would; try something the job's own tests did not; look for cheating and prove it by running something; run the diff of rule "Must-have 4" of the plan; reply `ok` or `send back` with proof, and one line of notes for a suspicion it cannot prove [principle-maker-never-has-the-last-word]. Edits nothing.
9. **`README.md`**'s agent install loop (L152) gains `cross-mode-chef`. No other line changes.
10. **`skills/third-party/pstack/ADAPTED.md`** gains rows for `poteto-mode bug-fix`, `poteto-mode opening-a-pr` and `poteto-agent` (→ `agents/cross-mode-chef/AGENT.md`), with the changes above in Notes.
11. **Lines no rule here touches stay word for word.**

## Examples

| Input | Expected output |
|---|---|
| `grep -n "Its Job PR" skills/cross-mode/SKILL.md` | one heading, at most 20 lines under it |
| `wc -l skills/cross-mode/SKILL.md` | at most 220 |
| fixture: `cross-mode-chef` runs `gh pr merge 3` under `guard-main.py` | exit 2, refused |
| fixture: `cross-mode-chef` runs `git push origin cross/job-mode-2026-12-10-eggs-twice` | allowed by `guard-main.py` (a helper still never pushes, by its brief; the chat pushes) |
| the eggs run's Job Branch | at least two commits, the test before the fix; `git diff --diff-filter=MDR` on test files empty |
| a comparison of `bug-fix.md` with pstack 0.15.36's | differs only in the places of rule 2 |

## Not shown in the demo

- The sandbox issues, the planted bugs and the project are made up for the practice run.
- What `job-pr` does after the PR opens (merges, comments, closing) is plan 43's, unchanged.
