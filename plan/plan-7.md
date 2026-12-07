
# Plan: Cross-execute v2: pstack decisions and fixes, PR flow, git sync

**id:** 7  ·  **Date:** 2026-12-02  ·  **Status:** discarded

**depends-on plans:** 4, 5, 6, 17

>Note: all plans within a project must have a unique numeric `id`.

>Note: the `date` of the plan is the date that the plan was created by the user unless otherwise specified.

>Note: the status options are as follows:
* `writing in progress`: the plan is not completed being written, you are currently in the process of writing the plan or creating the demos and verification specifications.
* `draft`: the plan is done being written, but has not been approved to be acted upon yet.
* `approved`: the plan has been approved and may be acted upon.
* `in progress`: one or more agents (or a person) are currently working to fulfill the plan. 
* `paused`: the plan was previously `in progress`, however, progress has been put on hold for the time being. The plan has had some work towards it, but is not complete and is not currently being worked on.
* `done`: the plan has been fully executed and approved by the user as being completed, meaning that all of the requirements have successfully been met.
* `discarded`: the plan is no longer wanted. All progress towards the plan, user or agent wise should be halted and not resumed.

## Goal
Improve `/cross-execute` so that its PRs are easy to review and its problem-solving and decisions match pstack's quality:
1. PR titles are `<id>  <title>` (`7.3  …`; the Verification Layer PR is `<plan>.V`);
2. every PR body keeps pstack's headings and adds show-me style text visuals, with a Verification section that plan 9's `Layer Snapshot` fills in later;
3. the Verification Layer ships in its own `<plan>.V` PR, merged before the first Task starts, and each Task still gets exactly one PR holding only its own work;
4. when the fix ladder runs out on a Task, its PR is still opened, marked ❌ with the failing Checks listed, and the run asks the user;
5. Task PRs are hands-on by default: the user's rebase merge on GitHub is the approval;
6. merges are noticed whenever the user sends a message, with no need to say "I merged it";
7. branches a run made are deleted, locally and on GitHub, once their PR is merged;
8. Judge-found failures are fixed the pstack way (root cause, nothing re-broken, nothing reshaped to fit a Check, every copy fixed, effort escalating one step at a time), and `correct` runs at the end of a run for repeated mistakes;
9. decisions that change behaviour or structure show the options weighed and pick the smallest change that works;
10. `/cross-research` and `/cross-prototype` are used only at the two moments where they help, once each skill is finished;
11. `architect`, `arena`, `interrogate` and `why` match pstack's current versions.

This plan runs after plans 5 and 6.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** The user loves how pstack corrects problems and makes clean, minimal, non-sloppy decisions, and cross-execute doesn't reach that quality. PRs are too big to review even in hands-on mode. The user keeps having to tell the chat about merges and to delete stale branches. The user feels blind to what the Verification Layer does, because it is too big to read. Lumping the Verification Layer onto the first Task's PR makes no sense.
- **Why this result:** (no reasons given beyond those above)
- **Why this approach:** Plan 9 already designs the Layer View and Layer Snapshot, so plan 7 leaves room for them instead of building them twice. Merges are read from GitHub because the user rebase-merges (ADR 0015). A fresh sub-agent per Fix Attempt does not defend its own earlier fix. Hands-off is chosen for Tasks, not for the Checks that judge them. Other reasons are on the `how` items.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- A diagram style guide or diagram skill (later plan).
- Watching GitHub for merges, review comments or closed PRs; the user tells the chat when they merge or close a PR (later plan).
- Changing where PRs go: Task PRs still go into the plan branch, and one plan PR goes into `main`.
- The `Layer View` page and the `Layer Snapshot` image, and wiring them into PRs: plan 9 builds both and adds the snapshot to this plan's PR template and the `<plan>.V` PR.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Checks that need real PRs use one fixed sandbox repo the user creates once, `cross-stack-sandbox` on the user's GitHub account. There they may open, close and merge PRs and create and delete branches, nothing else. No Check creates or deletes a repo, and no Check touches any other repo on GitHub.
- Task 7.9: may run `docs/images/build.py`, but only `docs/images/task-life-cycle.svg` may end up changed; any other SVG that changes is put back.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
A hands-on `/cross-execute` run opens a `<plan>.V` PR holding only the Verification Layer, with the commands that run it, its Coverage Map and its red-first result. It then opens one PR per Task titled `<id>  <title>`, each with pstack's headings, show-me text visuals and a Verification section ready for plan 9's `Layer Snapshot`; a Task whose fix ladder ran out still gets a PR, marked ❌. It waits for the user's GitHub merge on every PR and notices merges and closed PRs on the user's next message. It keeps the local base branch in sync and deletes the branches it made once they are merged or closed. Judge-found failures are fixed along the pstack escalation ladder without ever reshaping work to fit a Check. Behaviour- or structure-changing decisions show the options weighed and pick the smallest change that works. `/cross-research` and `/cross-prototype` are called only at the two moments where they help. `architect`, `arena`, `interrogate` and `why` match pstack's current versions.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
**Demos** (each with its `.spec.md`, whose Behaviors, Rules and Examples are part of this list):
- `plan/plan-7/demos/01-pr-page.html`: a mock GitHub page of the five kinds of PR a run opens (`7.V`, a Task PR, a Task PR with fixes, a Task PR whose fix ladder ran out, the plan PR): titles, body headings, show-me visuals, the Verification section with the slot for plan 9's `Layer Snapshot`, the Fixes and Tradeoffs sections. Playbook: `interactive-prototype`.
- `plan/plan-7/demos/03-fix-ladder.html`: decision tree of how a Judge-found failure is fixed: root cause, contradiction check, three escalating attempts, keep-only-if-nothing-re-broke, then needs-human. Playbook: `decision-tree`.
- `plan/plan-7/demos/04-run-from-your-side.slides.html`: a hands-on run from the user's side: hands-on default, the `7.V` PR first, merges noticed on any message, open and closed PRs, fixes reported in the PR, the clean finish. Playbook: `slides`.
- `plan/plan-7/demos/06-pr-size.slides.html`: why Task PRs felt huge (real PR data) and the decision to keep one PR per Task. Playbook: `slides`.
- `plan/plan-7/demos/07-branch-cleanup.slides.html`: today's leftover branches, why rebase merges hide them, the per-branch cleanup rule, and the before/after lists. Playbook: `slides`.

**Rules:**
- **PR titles.** Every PR a run opens is titled `<id>  <title>` (id, two spaces, title): `<plan>.<n>  <road map title>` for a Task, `<plan>.V  Verification Layer for plan <plan>` for the Verification Layer, `<plan>.C  Make <mistake> impossible` for the `correct` PR, `<plan>  <plan title>` for the plan PR. Checked by opening PRs on a throwaway GitHub repo with a sample plan and reading the titles back.
- **PR body.** Every PR body has the headings Why, What changed, Scope, Tradeoffs, Blast Radius, Verification in that order (empty ones dropped; Verification is never dropped), and at least one show-me text visual (fenced `diff` tree, call tree, file tree or Mermaid) under What changed. Verification gives the Judge's verdict in Checks passed/total, the Evidence path and the demos to compare against, and has one marked place where plan 9's `Layer Snapshot` block goes.
- **Verification Layer PR.** The Verification Layer is opened as its own `<plan>.V` PR before any Task branch exists; no Task starts until it is merged; no Task PR contains Verification Layer files. Each Task gets exactly one PR.
- **Verification Layer PR body.** The `<plan>.V` PR body gives the command that runs the whole layer and each Task's command, the Coverage Map path, and the red-first result as counts (new Checks failing for the right reason, guards passing).
- **Hands-on default.** Without the user changing it, `Task merge approval` is `hands-on`. In hands-on mode the run never merges a Task PR or the `<plan>.V` PR itself.
- **Merge noticed on any message.** While the run waits on a PR, the user's next message of any content makes the run read the PR's state from GitHub before replying. Merged (including by rebase): it reports it in one line, updates the local branch the PR went into, and moves on. Open: it answers and keeps waiting. Closed: it pauses and asks redo, skip or stop. The run never checks GitHub between messages.
- **Fresh base.** Before creating the plan branch, the run fetches GitHub and branches from the up-to-date base branch.
- **Branch cleanup.** A run branch (named `cross/plan-…`) is deleted locally and on GitHub on the first message after its PR merges, and at the end of the run if its PR was closed; dead remote refs are pruned whenever the run checks GitHub; leftovers from earlier runs get the same rules at the start of the next run. Branches with an open PR, branches with commits not on GitHub, and branches the user made are never deleted. "Merged" is read from GitHub, never from git's `--merged`. The chat lists what was deleted and what was kept on purpose.
- **Fix ladder.** A Judge-found failure is fixed as demo 03 shows: root cause first (`why` if the Check passed before); a Check that contradicts the plan goes to the user; attempt 1 is the smallest fix to every copy of the fault; attempt 2 is a different fix checked by `interrogate` (plus `blast-radius` if shared code is touched); attempt 3 writes down and tests the shared premise, then `architect` runs an `arena` redesign; then the ladder has run out (see **Ladder ran out**). A fix is kept only if its Check passes and no previously passing Check fails, otherwise it is reverted. Checked with a sample Task that has planted faults.
- **No reshaping to fit.** No fix rewords text or reshapes code only so that a Check's pattern matches; such a case goes to the user. Every Judge verdict on a fix says whether it was reshaped only to fit a Check, and a yes counts as a failed attempt. No Check is weakened.
- **Ladder ran out.** When every fix attempt on a Task failed, the run still opens that Task's PR, titled as usual, with ❌ as the first thing in the body, each failing Check named in plain words, the Fixes section, and the options it sees; the chat links the PR and asks the user what to do. The run never merges it.
- **Fixes in the PR.** A Task PR whose Task needed fixes has a Fixes section naming each failing Check in plain words, the root cause, every attempt with its rung and result, whether every copy was fixed, and the three rule marks.
- **`correct` at the end.** When the same kind of mistake was fixed in two or more Tasks of a run, `correct` runs once at the end of the run and its change arrives as its own `<plan>.C` PR for the user to merge.
- **Decisions.** A decision that changes behaviour or structure (a library, how to fix, splitting a file) shows in the PR's Tradeoffs the 2–3 options weighed, one line each on why it lost or won, and marks the winner as the smallest change that works. Naming and ordering choices don't.
- **Research and prototypes.** `/cross-execute` calls `/cross-research` only for an open choice that depends on a fact outside the repo, and `/cross-prototype` only for an item that is itself an open decision, only in hands-on mode, reusing a prototype verdict saved during planning first. Each is wired in only once that skill is finished; nothing else calls either.
- **pstack copies.** `skills/architect`, `skills/arena`, `skills/interrogate` and `skills/why` match pstack's current versions (pstack 0.15.36 at the time of writing), apart from the adapter changes this repo makes to every copied skill.
- **Never.** A run never merges a Task PR without the user, never deletes a branch the user made or one with unpushed commits, and never weakens a Check.

**Non-negotiables (`what`):**
- **NN · Only the user merges.** In hands-on mode the run never merges a Task, ❌, `.V` or `.C` PR. **Verify by:** sample run on a throwaway GitHub repo; each PR stays open until the test merges it.
- **NN · No lost branches.** Cleanup never deletes a branch the user made, a branch with an open PR, or a branch whose tip is not on GitHub. **Verify by:** fixture repo with one branch of each kind; all three exist after cleanup.
- **NN · Exact titles.** Titles are exactly `<id>`, two spaces, `<title>`. **Verify by:** titles read back from the throwaway repo, compared character by character.
- **NN · Checks before work.** No Task branch exists until the `.V` PR is merged. **Verify by:** branch list while `.V` is open in the sample run.
- **NN · Task PRs hold only Task work.** No Task PR contains Verification Layer files. **Verify by:** diff of Task 1's PR in the sample run.
- **NN · Hands off the base branch.** The run never pushes to the base branch, never force-pushes, and never rewrites history on GitHub. **Verify by:** in the sample run the base branch's GitHub SHA is unchanged until the test merges the plan PR; no `--force` or `-f` push in the skill or agent files.
- **NN · Never assume merged.** If GitHub cannot be reached, the run says so with the error, changes nothing and waits. **Verify by:** sample run with `gh` logged out; the reply names the error, no branch is deleted and no entry starts.
- **NN · Existing runs keep working.** Hands-off runs still work end to end, and plan 6's plan-dependency check still works. **Verify by:** a sample hands-off run passes; plan 6's Checks pass.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
Measured on 2026-12-02, before plans 5 and 6 finish. Plan 6 Task 6.5 also edits `skills/cross-execute/SKILL.md` (plan-dependency check); this delta excludes that.

- **Gap 1 · PR titles.** `skills/cross-execute/playbooks/opening-a-pr.md:10` sets the title to `type(scope): subject`. Past PRs show `feat(3.1): …`, `plan-1: mark done …`. No id-first title exists anywhere.
- **Gap 2 · PR body and visuals.** `opening-a-pr.md:10` gives the six headings inline (no template file, no `.github/` template anywhere). Nothing asks for show-me text visuals. No snapshot image of the Verification Layer exists; `## Verification` gives only the verdict, an Evidence path and demo names.
- **Gap 3 · Verification Layer rides on a Task PR.** `SKILL.md:66-67` (step 2) builds and commits the layer on the Plan Branch, so it lands in the first Task PR merged after it, or the plan PR. Real effect: Task PRs #8, #9, #1, #2 were +3016, +3034, +3075, +3383 lines, of which +3002, +3002, +2855, +2855 were `test/` (the Task's own work: +14, +32, +220, +528). There is no `<plan>.V` PR, and Tasks start without waiting.
- **Gap 4 · No walkthrough (moved to plan 9).** `/cross-verification` returns a text summary to its caller only (`skills/cross-verification/SKILL.md:137-142`: commands, Coverage Map path, Checks added, red-first lines, disputes), never saved. Pieces exist (`test/plan-<id>-coverage.md`, `plan/plan-<id>/verdicts/`, `test/evidence/…`) but no page, index or rebuild command joins them.
- **Gap 5 · Hands-off default.** `agents/cross-execute-chef/AGENT.md:38`: `Task merge approval` defaults to `hands-off` (Task branches merged with no PR). The `hands-on` text says the user "asks the run to merge it", so the run may merge a Task PR. `handle-task.md:81` and `shipping.md:11` say "merge commit, never a squash"; the user merges by rebase (main has no merge commits; PR #18's merge commit is a rebased `bd31eb6`).
- **Gap 6 · Merges only seen when the user says so.** The run never checks a PR until it is resumed after a needs-human report (`SKILL.md:158`, `gh pr view <link> --json state`). Nothing ever runs `git fetch`; the Plan Branch is created from whatever local branch the user is on (`playbooks/new-branch.md:16`), stale or not.
- **Gap 7 · Branch leftovers.** `playbooks/merge.md:26` deletes a merged local branch with `git branch -d`, which refuses after a rebase merge. Nothing deletes branches on GitHub, the Plan Branch (`shipping.md:13`: "can be deleted", but no step does), closed-PR branches, or prunes dead refs. Today: `cross/plan-3` still on GitHub although PR #17 merged; `origin/cross/plan-5` is a dead ref.
- **Gap 8 · Fix loop below pstack.** `handle-task.md:66-73` and `bug-fix.md`: the Task's own sub-agent fixes, using `why` and `architect` only. Missing compared with pstack (`poteto-mode/playbooks/bug-fix.md`, `principle-fix-root-causes`, `principle-attack-the-premise`): asking whether the failing state is legitimate, fixing every copy of the fault, a ban on reshaping work to fit a Check, `interrogate` and `blast-radius` on fixes, a premise test after two failures, and `correct` for repeated mistakes. `handle-task.md:70` keeps a fix that causes a different failure ("different problem: keep it"). Past fixes `7ccb077` (duplicate loop added so a Check's regex matched), `b9f836b`, `74342c2`, `e1a5d3a` reworded or reshaped work to fit Checks. Failing verdicts are not saved, so attempts leave no trail outside `road map evolution`.
- **Gap 9 · Decisions not shown.** `feature.md:18,23` already uses `arena` and `interrogate` for several valid shapes; `Undecided choices` (hands-off) picks "the option closest to the plan" and logs it (`AGENT.md:37`). No PR shows the options weighed or why the winner won, and fix decisions never use `arena` outside a redesign.
- **Gap 10 · Research and prototypes.** Neither `/cross-research` nor `/cross-prototype` is mentioned in `skills/cross-execute` or `agents/`. `skills/cross-prototype/` is empty; ADR 0010's promise that cross-execute reuses a saved prototype verdict is not built.
- **Gap 11 · pstack copies behind.** `skills/architect/SKILL.md` is 9 lines against pstack's 81; `skills/why/SKILL.md` is 7 against 100; `skills/interrogate` differs by 5 lines and `skills/arena` by 4 (pstack 0.15.36). README.md:150-158 lists `architect` and `interrogate` as behind pstack.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- Use pstack skills (such as arena, architect and interrogate, plus others to be found) for every decision and for fixing problems a Judge finds. (from initial request)
- A PR template, possibly as a skill that writes or styles PRs and that cross-execute calls. (from initial request)
- Keep the current rule that a Task is one real piece of work; don't split Tasks to make PRs smaller. (from initial request)
- PR visuals are text (show-me style diff trees, call trees, Mermaid); the only image, the `Layer Snapshot`, comes from plan 9. (from initial request)
- The fix rules come from pstack's `bug-fix` playbook and `principle-fix-root-causes`; the escalation ladder is: attempt 1 plain, attempt 2 adds `interrogate` (and `blast-radius` if shared code is touched), attempt 3 attacks the premise then `architect` with `arena`, then needs-human. (from initial request)
- The PR body template is `skills/cross-execute/templates/pr-body.md`, read by `playbooks/opening-a-pr.md`; no separate PR skill and no `.github/` template.
  - **Why:** only `/cross-execute` opens PRs; the repo keeps templates in a skill's `templates/` folder.
- Merges are noticed by a step in `skills/cross-execute/SKILL.md`: before replying to any user message while an entry waits on a PR, the main agent runs `gh pr view` on every waiting PR (moving the check at `SKILL.md:158` to every message). No hook.
- Run branches are deleted by a new `skills/cross-execute/playbooks/cleanup.md`, adapted from pstack's `worktree-cleanup` playbook and called when a merge is noticed, at the end of a run and at the start of a run. It deletes a branch only when GitHub says its PR is merged (or closed, at the end of the run) **and** the local tip equals the PR's head commit on GitHub, then runs `git branch -D` and `git push origin --delete`; it prunes dead refs with `git fetch --prune`. ADR 0015.
- Each fix attempt goes to a fresh Execution Sub-agent, briefed with the verdict, the attempt log and the branch (pstack's "each fix round goes to a fresh sub-agent").
  - **Why:** a fresh agent doesn't defend its own earlier fix.
- Every Judge verdict, pass or fail, is saved as `plan/plan-<id>/verdicts/<task-id>-attempt-<n>.md`; the PR's Fixes section is written from them.
- Plan 7 builds `skills/weigh-options/SKILL.md` as plan 9 describes it (3 options scored against the caller's rubric, one picked, "chose X over Y, Z because …" recorded, no sub-agents), for plan 9 to reuse. Behaviour- or structure-changing decisions use `/weigh-options` by default and `arena` when there are several real ways to build it (`feature.md:18`); `/best-options` is never used mid-run.
  - **Why:** plan 7 runs first and needs a light tool; plan 9 asked whether plan 7 would make one.
- `correct` and `blast-radius` are used from `skills/correct/` and `skills/blast-radius/`, where plan 17 puts them.
- `skills/architect`, `skills/arena`, `skills/interrogate` and `skills/why` are recopied from pstack 0.15.36 with only those two adapter edits; `why` keeps pstack's text and falls back to git history when no outside sources exist.
- `/cross-research` and `/cross-prototype` are wired in directly at the two moments; the plan dependency on plans 4, 5 and 6 is the "only once finished" guard.
- The Judge's verdict gains one line per Fix Attempt: "reshaped only to fit a Check? yes/no + why". A yes counts as a failed attempt.
- The Verification Layer PR is opened, and waited on, in hands-off runs too; it is built on its own branch `cross/plan-<id>-v` and merged into the Plan Branch.
  - **Why:** hands-off is chosen for Tasks, not for the Checks that judge them.
- A final docs Task updates `docs/workflow.md`, `docs/execution-settings.md`, `docs/when-it-asks-you.md`, `docs/images/build.py` and `docs/images/task-life-cycle.svg`, `docs/skill-catalogue.md` and `README.md` to match.
- While a ❌ PR waits, entries that don't depend on that Task carry on and its dependents wait (today's needs-human behaviour).
- `correct` runs at the end of a run, in its own entry, when two or more Tasks' attempt logs share the same kind of root cause; its change ships in its own PR `<plan>.C  Make <mistake> impossible`, merged by the user.
- **NN · No Check weakened.** **Verify by:** a guard Check: the earlier plans' behaviour Checks are byte-identical before and after.
- **NN · No reshaping to fit.** No fix is reshaped only to fit a Check, and every fix verdict has the "reshaped?" line. **Verify by:** a sample Task with a planted reword-only fix; the verdict says yes and the attempt counts as failed.
- **NN · No watching.** The run never checks GitHub between the user's messages: no polling, no `/loop`, no background watcher. **Verify by:** no poll, `/loop` or `watch-pr` in `skills/cross-execute` or `agents/`; the sample run makes no `gh` call without a message.
- **NN · Faithful copies.** `architect`, `arena`, `interrogate`, `why` and `correct` are the versions plan 17 delivers (its NN1 and ADR 0021). **Verify by:** plan 17 is `done`, and no Task of plan 7 changes these five skills.
- **NN · No heavy filter mid-run.** `/best-options` is never called during a run. **Verify by:** it is not named in `skills/cross-execute` or `agents/`.
- **NN · Earlier Checks still pass.** Every earlier Check that checks behaviour still passes. Guards that only froze files for an earlier plan's run (plan 1's frozen docs and only-gain-lines guards) may be rescoped by a Verification Handler to that plan's own run, never weakened, and each rescoped guard is listed in the `.V` PR. **Verify by:** the whole layer run before and after; the `.V` PR body lists every rescoped guard.
- Defaults the Execution Agent may adjust (not non-negotiable): a 40-line cap on PR text that excludes visuals, Tradeoffs and Fixes; ❌ banner `❌ Not passing: <passed>/<total> Checks. <n> fix attempts failed on <k> Check(s).`; chat line `✔ #<n> <id> merged. Branch <b> deleted here and on GitHub. Starting <next>.`; `/weigh-options` rubric: smallest change, fits the plan, fits the existing code, easy to undo.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [pstack] Several pstack skills already adapted into this repo are not fully ready yet.
- [pstack] The user wants the rest of pstack looked at for skills not yet adapted that could help.
- [PR size] Even in hands-on mode, one Task's PR is often too much to review.
- [PR size] Decided after demo 06: keep one PR per Task (option A). Past Task PRs were ~95% Verification Layer; the Task's own work was 14–906 lines.
- [PR size] The user is wary of PRs per item, because each one would need verification so a step can't break things unseen.
- [plan dependencies] Plan 6 Task 6.5 already makes `/cross-execute` refuse and queue a plan whose dependencies are not `done`; plan 6 is approved but not run.
- [research/prototype] `/cross-research` and `/cross-prototype` are being built by other plans; the user isn't sure cross-execute needs them at all.
- [git] The user merges PRs on GitHub by rebase; the skill currently says "merge commit, never squash".
- [git] The repo `rosscarmen71/cross-stack` is public, so committed images render for everyone.
- [fixes] Past runs never weakened a Check, but some fixes reworded text until a string Check matched (`7ccb077`, `b9f836b`, `74342c2`, `e1a5d3a`).
- [plan 9] Hand-off for plan 9's Layer View, from this plan's approved demo 02 (`plan/plan-7/demos/02-walkthrough-page.html`): the user also wants a "since the last refresh" line naming Checks that newly pass or newly fail, each Check's "how it checks" and "passes when", and a screenshot of the view at the top of the `<plan>.V` PR.
- [plan 9] Plan 9's question "can a PR open when not every Check passes?" is answered here: only when the fix ladder runs out, marked ❌.
- [research] Do not use `/cross-research` for this plan's research until the user says it is finished.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 7.2 | Write /weigh-options | `plan/plan-7/task-2.md` | `skills/weigh-options/SKILL.md` |  | yes |
| 7.3 | PR titles and the body template | `plan/plan-7/task-3.md` | `skills/cross-execute/templates/pr-body.md`<br>`skills/cross-execute/playbooks/opening-a-pr.md` |  | yes |
| 7.4 | The Verification Layer PR | `plan/plan-7/task-4.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/new-branch.md`<br>`skills/cross-execute/playbooks/handle-verification.md` | 7.3 | no |
| 7.5 | Hands-on by default, merges on any message | `plan/plan-7/task-5.md` | `agents/cross-execute-chef/AGENT.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/shipping.md` | 7.4 | no |
| 7.6 | Branch cleanup | `plan/plan-7/task-6.md` | `skills/cross-execute/playbooks/cleanup.md`<br>`skills/cross-execute/playbooks/merge.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-verification.md` | 7.5 | no |
| 7.7 | The fix ladder | `plan/plan-7/task-7.md` | `skills/cross-execute/playbooks/bug-fix.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/SKILL.md`<br>`agents/cross-judge-chef/AGENT.md` | 7.3, 7.6 | no |
| 7.8 | Decisions, research and prototypes | `plan/plan-7/task-8.md` | `skills/cross-execute/playbooks/feature.md`<br>`skills/cross-execute/playbooks/prototype.md`<br>`skills/cross-execute/playbooks/refactoring.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`agents/cross-execute-chef/AGENT.md` | 7.2, 7.7 | no |
| 7.9 | Docs match the skills | `plan/plan-7/task-9.md` | `docs/workflow.md`<br>`docs/execution-settings.md`<br>`docs/when-it-asks-you.md`<br>`docs/images/build.py`<br>`docs/images/task-life-cycle.svg`<br>`docs/skill-catalogue.md`<br>`README.md` | 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-06: Task 7.1 (Recopy the pstack skills) was removed at the user's request. Plan 17 now owns `architect`, `arena`, `interrogate`, `why` and `correct`, so plan 7 waits for plan 17.
