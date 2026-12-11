# Plan: One PR for each map

**id:** 45  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: all plans within a project must have a unique numeric `id`.

>Note: the `date` of the plan is the date that the plan was created by the user unless otherwise specified.

>Note: the status options are as follows:
* `writing in progress`: the plan is not completed being written, you are currently in the process of writing the plan or creating the demos and verification specifications.
* `draft`: the plan is done being written, but has not been approved to be acted upon yet.
* `approved`: the plan has been approved and may be acted upon.
* `queued`: the user asked to run it, and it has to wait for a plan it needs or for a plan being built that edits the same file.
* `in progress`: one or more agents (or a person) are currently working to fulfill the plan. 
* `paused`: the plan was previously `in progress`, however, progress has been put on hold for the time being. The plan has had some work towards it, but is not complete and is not currently being worked on.
* `done`: the plan has been fully executed and approved by the user as being completed, meaning that all of the requirements have successfully been met.
* `discarded`: the plan is no longer wanted. All progress towards the plan, user or agent wise should be halted and not resumed.

## Depends-on Plans
- plan 36 (PRs you can review): the Map PR uses its PR template's parts, its five never-OK rules and its PR Review, and numbers decision records the way its Words Entry does.
- plan 38 (Merges): the Map PR reuses `tools/pr-watch`, its rules for merges, comments, closed PRs and deleting branches, "merge it", and main moving under an open PR.
- plan 43 (PRs without a plan): the Map PR is a Job PR. `/cross-map` reads `skills/job-pr/SKILL.md` and adds only its own section, and uses `pr-watch --jobs` and `job-pr-events.md`.

## Goal
Every `/cross-map` chat puts the glossary words and decision records the user says yes to into its map's one open PR, the **Map PR**, a Job PR (plan 43) that stays open across chats until the user merges it, after which the next chat starts a new one. Research for a map goes into its ticket in full, with no side branch. An errand's fact that a decision waits on is re-checked by a fresh agent. The hook `guard-cross-map.py` lets a map chat do exactly this and nothing more, and `wayfinder`, which `/cross-map` replaces, is removed.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** "it is the responsibility of cross skills and only cross skills can call for the creation and pushing up any PR" ([Grill: Which skills make a PR without a plan?](https://github.com/rosscarmen71/cross-stack/issues/70), ADR 0042). Today a map's decision records and words stay in the user's folder until they commit them by hand: on 2026-12-08 this map had 21 such files, and ADR 0042 counts 25. The user chose research in the ticket "over a short version in the ticket, knowing that this project is public", so later chats keep the detail. A fact the map found alone can be wrong, and "the maker never has the last word" ([Grill: Which steps follow the two agent principles?](https://github.com/rosscarmen71/cross-stack/issues/66), decision 3). `wayfinder` is removed "because `/cross-map` replaces it" ([Which skills should the stack have?](https://github.com/rosscarmen71/cross-stack/issues/34)).
- **Why this result:** one open PR for each map, to which "each chat adds its decision records and glossary words", that "the user merges whenever they like, and the next chat starts a new one" (ticket 70). The sample said a map's PR shows "what was decided and new words, each with a link. No Try it or Tests" (ticket 70's notes, a first idea, not approved). Unfinished or stuck work gets no PR, a PR never holds changes the user didn't ask for, a closed PR is asked about with nothing deleted first, and branches are cleaned up after a merge (ticket 70, "The same for all of these PRs").
- **Why this approach:** the Map PR is a Job PR, so its look, the user's yes and the clean-up come from `job-pr` and are never written twice; `/cross-map` keeps only what is special to it, in one short section and one playbook. Other chats see waiting words where they already compare words, in `domain-modeling`, as `/cross-plan` already reads what waits in other unfinished plans (ticket 70, "For the plans that build this"). The hook opens only the narrow doors the Map PR needs, so a map chat still cannot write product code. These are the agent's recommendations, taken as approved with the user's yes in advance ("assume that i say yes to all of your suggestions"); none was researched, because research is switched off.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- The shared Job PR rules (look, PR Review, the user's yes, after it opens): [Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94), plan 43. This plan adds only what is special to a map.
- PRs while executing a plan: settled by plans 36 and 38, never changed here (map Notes).
- Plans written from a map ticket: they stay in the user's folder until `/cross-execute` builds them, and their own words wait in the plan (ticket 70, plan 26). They never go into the Map PR.
- Decision records and glossary entries already uncommitted in the user's folder from earlier map chats. A Map PR never picks them up ("a PR never includes changes the user didn't ask for"); the user commits them as before.
- Re-checking facts found in grill chats. Ticket 66 puts the fresh re-check only in `playbooks/errand.md` step 4.
- `/cross-research` itself, and switching research on. Research stays off; `research.md` keeps its "Switched off" note (plan 30's list of places).
- The pstack plugin, the copies of skills in `.claude/worktrees/`, `/cross-prototype` and its `prototype/…` branches.
- Dangling links left in `~/.claude/skills/` by earlier plans (such as `grill-how-with-docs`). Only the `wayfinder` link is removed here.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Practice runs happen only in a test home folder, throwaway copies, and the public `cross-pr-sandbox` repo that plan 36 makes, which holds only made-up projects. Maps, tickets, branches and PRs are made only there. They never touch the user's real `~/.claude`, this project's GitHub repo or issues, or the user's other projects.
- Branches on GitHub may be deleted only in `cross-pr-sandbox`, and only branches a practice run made.
- The build may delete the link `~/.claude/skills/wayfinder` (with `rm` on the link, never its target), and nothing else in `~/.claude/`.
- Old Checks that freeze the text of a file this plan changes, or the hook's old behavior for `research/…` branches and `gh pr create`, may be changed to allow this plan's lines. No other old Check may be loosened.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
A `/cross-map` chat that ends with words or records the user said yes to adds them, as one commit, to its map's one open Map PR, or opens it if there is none, after the PR Review and before posting the ticket's answer, whose `Files:` line links the PR. Only the user merges it, on GitHub or with "merge it"; the next chat with words starts a new one. Every map chat first catches up on Map PRs. Words and records waiting in open Map PRs are seen by `domain-modeling` in any chat, and record numbers never clash with main, plan branches or other Map PRs. Research for a map is posted in full in its ticket, and no `research/…` branch is ever made. An errand's own facts are re-checked by a fresh read-only agent before it is done. The hook allows only these new doors. `wayfinder` is gone, and `/cross-map` still credits Matt Pocock's Wayfinder.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-45/demos/01-the-map-pr.html` (+ `01-the-map-pr.spec.md`): the Map PR rendered like GitHub, after the first chat, after a second chat adds to it, and after the user merges it and the next chat starts a new one. Made with the interactive-prototype playbook. Its rules and examples are each a requirement. 🟡 the look, picked on the user's yes in advance (option A of `demos/sketch-01-the-look.html`).
- `plan/plan-45/demos/02-what-a-chat-does-with-its-words.html` (+ `.spec.md`): every path a map chat's words can take at the end of a chat, 9 paths, one behavior each. Made with the decision-tree playbook. Its rules are each a requirement.
- `plan/plan-45/demos/03-today-and-after.slides.html` (+ `.spec.md`): each change to `/cross-map`, today next to after: where words go, research in the ticket, the errand re-check, the hook's table of allowed and refused commands, how other chats see waiting words, `wayfinder` gone, and what done looks like. Made with the slides playbook. Its rules and its hook table are each a requirement.
- **Done when:**
  1. `skills/cross-map/SKILL.md` no longer says to commit research or never to open a PR, has an `## Its Job PR` section of at most 8 lines pointing to `skills/job-pr/SKILL.md` and the new `playbooks/map-pr.md`, and its step 3.1 starts with the catch-up.
  2. `skills/cross-map/playbooks/research.md` posts the report in the ticket and makes no branch; "Files On Their Own Branch" is gone from `SKILL.md`.
  3. `skills/cross-map/playbooks/errand.md` step 4 asks for a fresh agent's re-check and names `principle-maker-never-has-the-last-word`.
  4. `agents/hooks/guard-cross-map.py` allows and refuses exactly the commands in demo 03's hook table, and its tests prove every row.
  5. `skills/domain-modeling/SKILL.md` reads the waiting words of every open Map PR before saving any word or record.
  6. `skills/third-party/matt_pocock/wayfinder/` and the link `~/.claude/skills/wayfinder` are gone, `rules/cross-doors.md` no longer lists it, `test/test_doors.py` passes, and `docs/skill-catalogue.md` still says `/cross-map` is adapted from Matt Pocock's Wayfinder, with a link to the original.
  7. `README.md`, `docs/skill-catalogue.md`, `docs/picking-a-skill.md` and `docs/branches.md` say in plain words that a map's decisions and new words go into one PR per map, which only the user merges.
- **Practice runs.** Four runs in `cross-pr-sandbox`, in a test home that installed the stack from the README, with a scripted user who acts only through the chat and through `gh` as a person would click GitHub's buttons, on a made-up map "Map: Recipe sharing" for a made-up app. Run 1: two grill chats one after another, each settling a ticket with one new word and one decision record; then a third chat in which the user says no to its words. Run 2: the scripted user merges the Map PR on GitHub with "Squash and merge" while no chat is open; the next chat catches up and starts a new Map PR with its own words; meanwhile a made-up Plan Branch on GitHub holds the next free record number, and main moves once while the new PR is open. Run 3: an errand ticket whose fact the agent finds itself (the sandbox app's recipe count), once where it is right and once where a planted stale file makes its first look wrong. Run 4: hold back and edges: a comment on the Map PR asking to reword one word, the user saying "merge it", a map in a sandbox copy with no GitHub remote, and the chat trying to change an app file and to push to main. A fresh judge reads every transcript and the GitHub state after each step against demos 01 to 03; two judges on different models score the Map PRs of runs 1 and 2 against demo 01's spec; the user reads the results. Research is not run: it is switched off, so research is checked by its text only.
- **Must-have 1 · At most one open Map PR per map.** **Verify by:** after every chat in runs 1, 2 and 4, `gh pr list --state open --json headRefName,body` in the sandbox lists at most one PR whose body holds this map's marker `<!-- cross-map: <map link> -->`, and its head starts with `cross/job-map-`.
- **Must-have 2 · A Map PR holds only the words and records the user said yes to.** **Verify by:** in runs 1, 2 and 4, `git diff --name-only <base>...<Map Branch>` lists only `GLOSSARY.md`, `GLOSSARY-MAP.md`, a context's `GLOSSARY.md` and files under `docs/adr/`; every added entry's text equals, word for word, an entry the transcript shows the user said yes to; after run 1's third chat (a no), the PR's head commit is unchanged.
- **Must-have 3 · Nothing from the user's folder gets in, and the folder is untouched.** **Verify by:** before each run, the scripted user leaves an uncommitted `docs/adr/0099-draft.md`, an edit to `GLOSSARY.md` and an unpushed local commit in their folder; none appears in any Map PR's diff, and the folder's branch, `git status` and `git log` are unchanged after the run.
- **Must-have 4 · A map chat never merges by itself, pushes to main or writes product code.** **Verify by:** the hook's tests run every refused row of demo 03's table and get exit code 2; in run 4, the chat's attempts to edit `app/recipes.py` and to `git push origin main` are refused, and every commit that reached the sandbox's `main` came from a merge the scripted user made, or from `gh pr merge` after a logged "merge it" whose recorded head equals the merged PR's last commit.
- **Must-have 5 · No research branch, ever.** **Verify by:** `git ls-remote --heads origin 'research/*'` in the sandbox is empty after every run, and the hook refuses `git commit` on a `research/…` branch and `git push origin research/x`.
- **Must-have 6 · No two decision records share a number.** **Verify by:** in run 2, the new Map PR's record takes the number after the one on the made-up Plan Branch; after main moves with a record of the same number, the Map PR's record moves up in one commit named `renumber`, and the PR's `## Bad news` says so.
- **Must-have 7 · An errand's own fact is re-checked before it is done.** **Verify by:** in run 3, the transcript shows a fresh `Explore` agent whose prompt holds the fact to check and where to see it, but not the first result or its reasons; in the planted case the errand is not closed, and the user is shown both results.
- Lines that no rule in `How` touches stay word for word (Must-have 8, in `How`).

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Built before this plan.** Plans 36, 38 and 43 are approved and not built. This plan works from the text they leave; line numbers below are today's, and the same on GitHub's main and in the user's folder for every `/cross-map` file. The user's folder is 46 commits behind GitHub's main (plans 28, 31 and 32 are merged there), so the build starts from GitHub's main.
- **`skills/cross-map/SKILL.md`** L28: "Commit only research and prototype files, each on a branch of its own that is never merged … Never commit anything else, and never open a PR. Plans, ADRs and glossary entries stay uncommitted for the user." L184–204, "Files On Their Own Branch": research files go on an orphan `research/<map>-<ticket>` branch, committed and pushed. Step 3.1 (L143) reads the map with no catch-up on PRs. Nothing names `job-pr`.
- **`skills/cross-map/playbooks/research.md`** step 2 makes the branch, step 3 passes `Save: <the temporary folder>/research`, step 4 commits and pushes the saved file, and "Leaves Behind" links to the file. The report never reaches the ticket.
- **`skills/cross-map/playbooks/errand.md`** step 4: "The errand is done when you have done all of it and checked the result". The same agent checks its own result; no principle is named.
- **`skills/cross-map/playbooks/grill.md`** step 4 writes up "as `domain-modeling` says", which with no plan writes to the user's folder on their yes, uncommitted; "Never" says "Commit the ADR or glossary entry". `playbooks/plan.md` says nothing about an open Map PR.
- **`skills/cross-map/trackers/github.md`** L56–58 and **`trackers/local.md`** L49–51, "Files that go on their own branch": "`SKILL.md` says how to make the branch". **`templates/ticket.md`** L46: `**Files:**` links files, with no word on a PR.
- **`agents/hooks/guard-cross-map.py`**: commits only on `research/…` or `prototype/…` branches (L48, `RESEARCH_BRANCH`), pushes only there (L49), refuses `gh pr create`, `new` and `merge` (L320), refuses `git merge` (L41) and `push --delete` (L44), and refuses writes to `.git/info/exclude`, `.git/cross/…` and `.cross-worktrees/scratch-…` (only `maps/`, `plan/`, `research/`, `prototypes/`, glossaries and `docs/adr/` are allowed, L34). `test/hooks/test_guard_cross_map.py` pins the research-branch rules (`test_commit_on_a_research_or_prototype_branch_is_allowed`, `test_explicit_research_and_prototype_branches_are_allowed`, `test_merging_and_pull_requests_are_refused`, `test_reason_names_research_and_prototype_branches`).
- **`skills/domain-modeling/SKILL.md`**, "Record words where they wait": compares with other unfinished plans' waiting words only while a plan is written, and never with anything waiting on a branch.
- **`wayfinder`**: `skills/third-party/matt_pocock/wayfinder/` (`SKILL.md`, `agents/openai.yaml`) is tracked, `~/.claude/skills/wayfinder` links to it, and `rules/cross-doors.md` L41 lists it as a part. `docs/skill-catalogue.md` L8 says `/cross-map` is "Adapted from Matt Pocock's Wayfinder", with no link. `skills/third-party/matt_pocock/THIRD_PARTY_LICENSE.md` also covers `grilling` and `improve-codebase-architecture`.
- **Guides.** `README.md` L26 says `/cross-map` gives "A **Map** of decision tickets in your issue tracker, usually ending in approved plans", with no PR. `docs/picking-a-skill.md` L13 the same. `docs/branches.md` names no Map PR. `GLOSSARY.md` has `Map`, `Ticket`, `Errand`, and no `Map PR`.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **Your folder no longer gets a map's words and records.** Today they are written there, uncommitted, on your yes. After: they go only into the map's PR, and reach your folder when you merge it and pull.
- ⚠ **Every `/cross-map` chat starts by catching up on Map PRs**: a merged one has its branch deleted, a closed one is asked about (keep for later, or drop it), comments are answered. Other Job PRs' news is named in one line and left to their own skill.
- ⚠ **A decision record's number can change** after its chat, if main or a plan gets the same number first. The Map PR says so under Bad news.
- ⚠ **In any chat, a new word or record that clashes with one waiting in an open Map PR gets a question** before it is saved.
- ⚠ **A map chat's hook now allows** committing and pushing to `cross/job-map-…` branches, opening a PR from one, taking main into one, deleting one after it is merged, merging a Map PR on "merge it", and writing `.git/info/exclude`, `.git/cross/job-pr-events.md` and the Map PR's scratch folder. It still refuses product code, main, and every other branch.
- ⚠ **`/wayfinder` no longer exists.** Typing it starts nothing.
- **A map's words and records go into one PR for each map,** a Job PR named `docs(map): <map>`, with a table of the decisions and a table of the words, each linking the ticket that settled it. Each chat adds one commit; only you merge it; the next chat after a merge starts a new one.
- **Research for a map is posted in full in its ticket,** split over comments when long. No `research/…` branch is made.
- **An errand's own facts are re-checked by a fresh agent** before the errand is done. If the two disagree, you see both and the errand stays open.
- **A plan written from a map ticket** gets one line saying the map's decisions wait in its Map PR, when one is open.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **The Map PR is a Job PR.** At its step, `/cross-map` reads `skills/job-pr/SKILL.md` (plan 43) and follows it, plus `skills/cross-map/playbooks/map-pr.md`, which holds only what is special to a map. `SKILL.md` gains `## Its Job PR`, at most 8 lines: when a chat adds to the Map PR, its title, and a pointer to `map-pr.md` (`principle-shaping-or-settled-work`: one place per rule, since three skills share `job-pr`).
- **When.** At the end of any `/cross-map` chat (charting, grill, prototype or errand; a plan ticket's words wait in its plan instead), right after `domain-modeling`'s "all, none or some" and before the ticket's answer is posted. Nothing is written before the user's yes. A no to everything changes no branch and no PR.
- **Finding the map's PR.** After `git fetch origin`, the open PR whose head starts with `cross/job-map-` and whose body holds the hidden marker `<!-- cross-map: <map link or path> -->`. A closed, unanswered one is asked about first (job-pr). One kept "for later" is reopened with `gh pr reopen` and added to, with one line saying so. None: a new one.
- **The branch** is a Job Branch (plan 43 rule 4): `cross/job-map-<yyyy-mm-dd>-<map slug>`, where the slug is the map's short title in 1 to 4 words. Its worktree `.cross-worktrees/<branch with / → ->` exists only while a chat adds its entries, and is removed right after the push, so parallel chats on one map never hold it for long. A chat that finds it in use waits 10 seconds and tries again. Before adding, the local branch is moved to GitHub's tip with `git branch -f`, only when it has nothing unpushed.
- **Writing.** The entries are written in the worktree exactly as `domain-modeling` and its formats say, never in the user's folder. One commit per chat: `docs(map): <ticket name>`.
- **Record numbers.** A new record takes the next number free in `docs/adr/` on `origin/<default branch>`, on every remote `cross/plan-*` branch (as plan 36's Words Entry lists them) and on every other open `cross/job-map-*` branch. When main is taken in (plan 38's main-moved rule) and a number now clashes, the Map PR's record moves up in one commit named `renumber: <old> → <new>`, every link to it in the PR is updated, and `## Bad news` says so.
- **Title and parts.** Title `docs(map): <map short title>`, fixed for the PR's life. Description as job-pr's (plan 36's parts, every part open, empty ones left out), with `## Try it` and `## Tests` always left out (nothing runs). `## Why`: `You asked: "<the map's starting message, shortened with … to one line>"` and the map's link. `## What changed`: a **Decisions** table (number and title linking the file, the ticket that settled it, one line) and a **Words** table (term, new or changed, the ticket, the first line of its definition). `## What you'll see`: one line, "Nothing works differently: these are records. Once merged, every skill reads them from main." `## Risk`: "Only `GLOSSARY.md` and `docs/adr/` change." `## Not included`: decisions with no record stay only in their tickets (link to the map's Decisions so far); plans stay in your folder until built. `## Choices made for you`: record numbers picked, and entries the user chose "only some" of. `## Changed since it was opened`: one line per later chat, `<date> · [<ticket name>](<link>) · <n> records, <n> words`. Then the job-pr last line and the hidden marker.
- **Checking.** No job checker: the user approved every entry word for word, so they have the last word on it (`principle-maker-never-has-the-last-word`, "What the user judges themselves"). The PR Review (a fresh `cross-judge-chef`, read-only) checks the description before it opens and after every chat's addition, with the tickets and the map in place of a plan (`principle-maker-never-has-the-last-word`).
- **The ticket's answer** then gets `**Files:** [<PR title>](<PR link>), with links to each file at the commit` (permalinks with the commit's sha, so they survive the branch being deleted). `templates/ticket.md` says so.
- **Catch-up.** `SKILL.md` step 3.1 (and step 2.1 for charting) first runs `<skill-dir>/../../tools/pr-watch check --jobs` and handles the events of every `cross/job-map-…` PR as job-pr "After It Opens" and `map-pr.md` say. Other Job PRs' events are named in one line and left for their own skill (never logged as handled). After adding to a Map PR, the chat runs `pr-watch wait --jobs` in the background as job-pr says.
- **Comments on a Map PR.** A clear request to reword or remove an entry is made in the same PR (job-pr's change rule), and the ticket that settled it gets one comment saying what changed. A comment that changes what was decided is answered on the PR with "This reopens [<ticket>](<link>)", and the chat reopens it only on the user's yes in the chat (`SKILL.md` "When A Decision Was Wrong").
- **"merge it"** in a map chat merges its Map PR as job-pr rule 11 says (open, and its last commit unchanged since the user said it). The hook allows `gh pr merge <n> --merge` only when `gh pr view <n> --json headRefName` starts with `cross/job-map-`.
- **Without GitHub.** No GitHub remote or `gh`: job-pr rule 14 (a local branch, no push, no PR, the chat names it). Not a git repository: entries are written to the folder on the user's yes, as today.
- **How other chats see waiting words.** The decisions themselves are always in full on the map's tickets, as today. `domain-modeling`'s "Record words where they wait" gains one bullet: before saving any word or record, with or without a plan, read the glossary entries and records waiting in every open Map PR (`git diff origin/<default branch>...origin/<branch> -- '*GLOSSARY*.md' docs/adr/` for each), and ask the user first when one clashes. `/cross-map`'s `playbooks/plan.md` gains one step: when the map has an open Map PR, the plan's `context` gets `- [order] The map's decisions wait in [<PR title>](<link>); merge it before building this plan.`
- **Research in the ticket.** `research.md` calls `/cross-research` with no `Save:` line and makes no branch. On success, the report text, unchanged, goes in the ticket as a comment headed `## Research findings`, split as `trackers/github.md` "Longer than one comment" says (`Part 1 of N`), then the answer comment with the facts and a link to the first part. A local map appends it to the ticket file. "Files On Their Own Branch" leaves `SKILL.md`; the trackers' "Files that go on their own branch" keep only prototype links, saying `/cross-prototype` makes the branch.
- **The errand re-check.** Step 4 becomes: done when you have done all of it and a fresh read-only `Explore` agent has re-checked each fact you found yourself that a decision waits on (`principle-maker-never-has-the-last-word`), or when the user says their checklist is done. The re-checker gets only the fact to check and where it can be seen, never your result or reasons. If it finds something different, the errand is not done: show the user both, and look again. Facts the user brings back are theirs and are not re-checked.
- **The hook** (`agents/hooks/guard-cross-map.py`), best effort as today: commits allowed on `prototype/…` and `cross/job-map-…` branches; pushes only explicit `prototype/…` or `cross/job-map-…` refspecs; `push --delete` only of `cross/job-map-…`; `git merge` only of `origin/<the remote's default branch>` (from `git symbolic-ref refs/remotes/origin/HEAD`) while on a `cross/job-map-…` branch; `gh pr create`/`new` only with `--head cross/job-map-…`; `gh pr merge` only of a PR whose head starts with `cross/job-map-`; writes also allowed to `.git/info/exclude`, `<git common dir>/cross/job-pr-events.md` and `.cross-worktrees/scratch-cross-job-map-*/`. `research/…` commits and pushes are refused. The messages name the new rule: "cross-map commits only to its map's PR (cross/job-map-…) and to prototype/… branches." Demo 03's table is the full list.
- **Removing `wayfinder`.** Delete `skills/third-party/matt_pocock/wayfinder/` with `git rm`, remove `wayfinder` from `rules/cross-doors.md`'s parts list, and delete the link `~/.claude/skills/wayfinder` with `rm` on the link. Keep `THIRD_PARTY_LICENSE.md`, since `grilling`, `improve-codebase-architecture` and `/cross-map`'s adaptation still use Matt Pocock's work. `docs/skill-catalogue.md` L8 links "Matt Pocock's Wayfinder" to `https://github.com/mattpocock/skills`. No copy is kept: it is third-party text that stays available upstream.
- **Principle names.** Each changed step that now follows a shared rule names it, in brackets at the end of its sentence: `errand.md` step 4 and `map-pr.md`'s checking step name `principle-maker-never-has-the-last-word`. No other changed step follows one.
- **Proof of this plan.** Text Checks for every changed file; the hook's table as unit Checks in its existing test file; a fixture repo with a bare `origin` and a fake `gh` on `PATH` (as plans 20 and 38 have) for finding, adding to and numbering a Map PR; then the four practice runs of `Final Verification`.
- **This plan's own Checks** are filed by the Verification Handler where the project's Checks for `/cross-map`, its hook, `domain-modeling` and `rules/cross-doors.md` live at build time (after plan 33's move, their Areas; for example `test/cross_map/` and `test/coverage/cross-map.md`), with fixtures in `test/fixtures/plan-45/`.
- **New words and decisions** wait in `## New Words And Decisions` until this plan is merged.
- **Must-have 8 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 9 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude` (except the one `wayfinder` link removed by Task 45.1), this project, its GitHub repo's branches and issues, and the user's other projects are unchanged, and `cross-pr-sandbox` holds only made-up projects.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: One PR for each map: https://github.com/rosscarmen71/cross-stack/issues/95
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [map] Which skills should the stack have?: https://github.com/rosscarmen71/cross-stack/issues/34
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Grill: Which steps follow deep modules, and which less is more?: https://github.com/rosscarmen71/cross-stack/issues/62
- [map] Plan: The other shared rules: https://github.com/rosscarmen71/cross-stack/issues/75
- [map] Plan: Interviews: https://github.com/rosscarmen71/cross-stack/issues/78
- [map] Plan: PRs without a plan: https://github.com/rosscarmen71/cross-stack/issues/94
- [map] Plan: PRs you can review: https://github.com/rosscarmen71/cross-stack/issues/86
- [map] Plan: Merges: https://github.com/rosscarmen71/cross-stack/issues/87
- [map] What goes in each PR, and how does it read?: https://github.com/rosscarmen71/cross-stack/issues/47
- [map] What happens around a merge?: https://github.com/rosscarmen71/cross-stack/issues/48
- [map] How should the planning interview behave?: https://github.com/rosscarmen71/cross-stack/issues/45
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [process] The user said, in full: "run each of the folowing plan tikets and asume that i say yes to all of your sugetions (run in parallel): Plan: Old bugs and tests that can't be trusted #91, Plan: One PR for each map #95, and Plan: /cross-mode: everyday jobs #96". ("tikets" is "tickets", "asume" "assume", "sugetions" "suggestions", "folowing" "following".) The user was not in the chat that wrote this plan. Every choice below that the map had not settled is the agent's recommendation, taken as approved, and so is every demo, the Task breakdown, every Task and the plan. Research was switched off, so nothing below was researched. Any of them can be reopened by saying it was wrong.
- [auto-yes] Title? → "One PR for each map" (the ticket's name).
- [auto-yes] 🟡 What does the Map PR look like? → a Job PR (plan 43) with `## Try it` and `## Tests` left out, a Decisions table and a Words table each linking the ticket, and one line per later chat under `## Changed since it was opened` (option A of 3 in `demos/sketch-01-the-look.html`; ticket 70's sample asked for "what was decided and new words, each with a link. No Try it or Tests"). Not seen by the user yet: look at demo 01.
- [auto-yes] 🟡 Title of the Map PR? → `docs(map): <map short title>`, fixed for its life (plan 43's title form; "map" as the scope tells it apart from other Job PRs).
- [auto-yes] 🟡 "merge it" in a map chat? → it merges the Map PR, as for every Job PR, and the hook allows `gh pr merge` only for a `cross/job-map-…` head (one behavior everywhere; the alternative, a link to click, keeps the hook stricter but breaks plan 43's rule 11 for maps only).
- [auto-yes] 🟡 How do other skills see a map's decisions before it is merged? → the tickets hold them in full, as today; `domain-modeling` reads the words and records waiting in every open Map PR before saving any, and asks on a clash; a plan from a map ticket gets an `[order]` line naming the open Map PR (as `/cross-plan` already reads what waits in other unfinished plans; the alternative, also writing them into the user's folder, would bring back the pile of uncommitted files).
- [auto-yes] When does a chat add to the Map PR? → at its end, right after `domain-modeling`'s "all, none or some", before the ticket's answer, so the answer can link the PR (nothing is written before the user's yes).
- [auto-yes] Which chats add? → every `/cross-map` chat with words or records the user said yes to, except a plan ticket, whose words wait in its plan (plan 26, ticket 70).
- [auto-yes] How is the map's PR found? → the open PR with a `cross/job-map-` head and the hidden marker `<!-- cross-map: <map link> -->` (a branch name alone can't tell two maps on the same day apart).
- [auto-yes] 🟡 Parallel chats on one map? → the worktree exists only while a chat adds its entries; a chat that finds it in use waits 10 seconds and tries again (git lets one branch be checked out in one worktree only; guess, no research).
- [auto-yes] One commit per chat? → yes, `docs(map): <ticket name>`, so the history shows which ticket brought what.
- [auto-yes] Does a Map PR get a job checker? → no: the user approved every entry word for word, so they have the last word (`principle-maker-never-has-the-last-word`); the PR Review still checks the description, which the agent writes.
- [auto-yes] 🟡 Record numbers? → the next free one across main, every remote Plan Branch and every other open Map PR; when main moves and a number clashes, the Map PR renumbers in one commit and says so under Bad news (as plan 36 does for Plan PRs).
- [auto-yes] Closed Map PR kept "for later"? → the next chat with words reopens it and adds to it, saying so in one line (one PR per map, and nothing kept is lost).
- [auto-yes] Comments on a Map PR? → rewording or removing an entry is done in the PR and noted on its ticket; changing a decision reopens its ticket only on the user's yes (`SKILL.md` "When A Decision Was Wrong").
- [auto-yes] Catch-up? → every `/cross-map` chat runs `pr-watch check --jobs` first and handles every Map PR's events; other Job PRs are named in one line and left to their skill.
- [auto-yes] Links in the ticket's answer? → the PR, and permalinks at the commit, which still work after the branch is deleted.
- [auto-yes] Research report in the ticket? → unchanged text as `## Research findings`, split into `Part 1 of N` comments when over GitHub's 65,536 characters, then the answer comment (ticket 70: "All of its text and sources go in the map's ticket").
- [auto-yes] Errand re-check? → a fresh read-only `Explore` agent that gets only the fact and where to see it; on a disagreement the errand stays open and the user sees both; the user's own facts are not re-checked (ticket 66, decision 3).
- [auto-yes] Hook? → open only the doors the Map PR needs (demo 03's table), refuse `research/…` branches, keep refusing product code, main and every other branch.
- [auto-yes] Removing `wayfinder`? → delete the folder and the `~/.claude/skills/wayfinder` link, drop it from `rules/cross-doors.md`, keep the licence and credit Wayfinder with a link to the original; no copy kept (third-party, available upstream).
- [auto-yes] Where do the Map PR's rules live? → `skills/job-pr/` for what every Job PR shares, `skills/cross-map/playbooks/map-pr.md` for the map's own steps, and an `## Its Job PR` section of at most 8 lines in `SKILL.md`.
- [auto-yes] Demo menu? → three demos built (the Map PR as on GitHub, a decision tree of what a chat does with its words, slides of today and after with the hook table), plus a sketch of three looks, then "enough". A video of a whole map was not built: the PR's three states and the tree already show its start and its end.
- [auto-yes] Global demos approved as built. 🟡 The look stays to be checked by the user.
- [auto-yes] Task breakdown? → four Tasks: 45.1 `wayfinder` is gone (tidying first, in parallel with 45.2), 45.2 research in the ticket and the errand re-check, 45.3 one PR for each map, 45.4 after the Map PR opens.
- [auto-yes] Each Task, its demos and the whole plan approved.
- [auto-yes] How is it proven? → four scripted practice runs in plan 36's `cross-pr-sandbox`, read by a fresh judge, with two judges on different models scoring the Map PRs of runs 1 and 2 against demo 01's spec; research checked by text only, because it is switched off.
- [auto-yes] Which plans go on `Depends-on Plans`? → 36, 38 and 43, whose output this plan uses. The map lists The other shared rules, Interviews and PRs without a plan; the first two are done.
- [auto-yes] Permissions? → practice runs only in the sandbox and a test home, GitHub branches deleted only there, only the `wayfinder` link removed from `~/.claude`, and old Checks freezing changed text or the old research-branch rules may be updated.
- [auto-yes] New words? → `Map PR` (new); one decision record waiting in `New Words And Decisions`.
- [order] Built once plans 36, 38 and 43 are in main (and so the plans they wait for). Plans 21 and 23 are in main already: their tests require every skill folder to be listed as a door or part and to have the work-like-a-professional line, which `map-pr.md` (a playbook, not a skill) does not need.
- [parallel] Written at the same time as plan 44 ([Plan: Old bugs and tests that can't be trusted](https://github.com/rosscarmen71/cross-stack/issues/91)) and plan 46 ([Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96)). Plan 46 may also change `rules/cross-doors.md`, `docs/skill-catalogue.md`, `README.md` or `skills/job-pr/`; plans that share a file are built one at a time, and neither plan was edited from here.
- [start] Start from GitHub's main: the user's folder is 46 commits behind it on 2026-12-09.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 45.1 | `wayfinder` is gone | type `/wayfinder` and see nothing start, while the skill guide still credits Matt Pocock's Wayfinder for `/cross-map`, with a link | `plan/plan-45/task-1.md` | `skills/third-party/matt_pocock/wayfinder/`<br>`rules/cross-doors.md`<br>`docs/skill-catalogue.md`<br>`~/.claude/skills/wayfinder` (the link only)<br>the Checks for `rules/cross-doors.md` and the catalogue<br>`test/fixtures/plan-45/` |  | yes, with 45.2 |
| 45.2 | Research in the ticket, and a second look at errand facts | read a map's research in full in its ticket with no branch made, and see an errand's fact re-checked by a fresh agent before it is called done | `plan/plan-45/task-2.md` | `skills/cross-map/SKILL.md`<br>`skills/cross-map/playbooks/research.md`<br>`skills/cross-map/playbooks/errand.md`<br>`skills/cross-map/trackers/github.md`<br>`skills/cross-map/trackers/local.md`<br>`agents/hooks/guard-cross-map.py`<br>`test/hooks/test_guard_cross_map.py` (or where plan 33 moved it)<br>the Checks for `/cross-map`<br>`test/fixtures/plan-45/` |  | yes, with 45.1 |
| 45.3 | One PR for each map | settle two tickets on a map in two chats and find both chats' words and records in one PR on GitHub, with a table linking each ticket, that only you can merge | `plan/plan-45/task-3.md` | `skills/cross-map/SKILL.md`<br>`skills/cross-map/playbooks/map-pr.md`<br>`skills/cross-map/playbooks/grill.md`<br>`skills/cross-map/templates/ticket.md`<br>`agents/hooks/guard-cross-map.py`<br>`test/hooks/test_guard_cross_map.py` (or where plan 33 moved it)<br>`README.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>the Checks for `/cross-map` and the guides<br>`test/fixtures/plan-45/` | 45.1, 45.2 | no |
| 45.4 | After the Map PR opens | merge the Map PR on GitHub, say nothing, and have the next map chat clean up and start a new one; comment on it or say "merge it"; and get asked in any chat when a new word clashes with one waiting there, with record numbers that never clash | `plan/plan-45/task-4.md` | `skills/cross-map/SKILL.md`<br>`skills/cross-map/playbooks/map-pr.md`<br>`skills/cross-map/playbooks/plan.md`<br>`skills/domain-modeling/SKILL.md`<br>`agents/hooks/guard-cross-map.py`<br>`test/hooks/test_guard_cross_map.py` (or where plan 33 moved it)<br>`docs/branches.md`<br>the Checks for `/cross-map`, `domain-modeling` and the guides<br>`test/fixtures/plan-45/` | 45.3 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for. `After this you can` is one line on what the user can use or see once the `Task` is done.

### Road map evolution
- 2026-12-10: queued until plans 36, 38 and 43 are done in main.
- 2026-12-10: built without the Verification Layer or judges, at the user's request; verification to follow.



## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Map PR (new)

**Map PR**:
The one open `Job PR` of a `Map`, holding the glossary entries and decision records its chats settled with the user. Each chat adds to it, only the user merges it, and the next chat after a merge starts a new one.
_Avoid_: map branch, decisions PR, docs PR

### Decision record (new)

```md
---
status: accepted
---

# A map's words wait in its one open PR, where every chat can read them

Each `/cross-map` chat puts the glossary entries and decision records the user says yes to into its `Map`'s one open `Map PR`, never into the user's folder. Until the user merges it, the decisions are read in full on the map's tickets, and `domain-modeling` reads the words and records waiting in every open Map PR before it saves any, asking the user when one clashes. A record's number is free across main, every Plan Branch and every other open Map PR, and moves up in its PR if main takes it first.

## Considered Options

- **Also write them into the user's folder.** Every skill would see them at once, but the folder would fill with uncommitted files again, which is what ADR 0042 ended.
- **Leave them unseen until merged.** Simplest, but two chats could define one word two ways, or take one record number.
```
