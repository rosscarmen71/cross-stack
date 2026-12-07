
# Plan: Write cross-critique

**id:** 16  ·  **Date:** 2026-12-03  ·  **Status:** discarded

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
Write a new `/cross-critique` skill that the user runs by hand to find every reason a chosen scope of code is not bulletproof. Its first playbook, code review, sends several attackers across 12 attack areas (plus "Other") over the whole codebase, a named section, or the whole codebase focused on what was just built. Only breaks proven by a command and its output count. It reports by default (a report file, a chat summary and a coverage grid that shows every part × area was attacked), and a fix mode has every proven break fixed through pstack's bug-fix route, then attacks again, for up to 3 rounds.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** The user wants code that is "bulletproof": one skill they can run that finds every reason a scope is not, and rips it to shreds trying to break it (from the request). No further reason given (Q8 skipped).
- **Why this result:** No reason given beyond accepting the recommended options (option E, proven-only findings, the coverage grid, the 3-round cap). The research the recommendations rest on is in `plan/plan-16/research-0*.md`.
- **Why this approach:** The user "really, really" likes how pstack makes improvements, and asked for fixes to use its principles and philosophy, "if not pstack itself" (from the request). No further reason given.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Any playbook other than code review, such as skill critique or plan critique.
- Other skills calling `/cross-critique`.
- Attacking markdown, including docs that contradict each other.
- A separate skill for making improvements. Fix mode goes through pstack instead.
- Changing any existing skill, including `skills/interrogate/` and the empty `skills/cross-mode/` files.
- Fixing the suspected hole in `agents/hooks/guard-verification-layer.py` found during research.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- The agents may link the new skill and its agent into `~/.claude/skills/cross-critique` and `~/.claude/agents/cross-critique-chef.md`, the way the README's Install steps do. They may change nothing else in `~/.claude`.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
A new `/cross-critique` skill exists that the user runs by hand on the whole codebase, a named section, or the whole codebase focused on what was just built. Through its first playbook, code review, it attacks every part of that scope across 12 attack areas plus "Other". It lists only breaks it can reproduce with a command as proven, and shows everything else as unproven. It ends with a report file, a chat summary and a complete coverage grid. By default it changes nothing. With fix mode, it has every proven break fixed through pstack's bug-fix route and attacks again, for at most 3 rounds, holding back security, data and product-behaviour breaks for the user.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
**Demos** (all in `plan/plan-16/demos/`; each has a `.spec.md` next to it whose Behaviors, Rules and Examples are part of this list):
- `01-example-report.html` + `.spec.md`: clickable mock of a run on `skills/cross-plan/tools`. Shows the chat summary, the report file (proven breaks with severity, area, proof and where; the unproven list; the coverage grid) and four scenarios: report only, `fix`, nothing breaks, run incomplete. Playbook: `interactive-prototype`.
- `02-scope-tree.html` + `.spec.md`: how the scope is chosen from what the user types (7 paths). Playbook: `decision-tree`.
- `03-finding-tree.html` + `.spec.md`: what happens to each finding: unproven, proven and listed, held for the user, reported as out of scope, or sent to pstack's bug-fix route (5 paths). Playbook: `decision-tree`.
- `04-fix-rounds-tree.html` + `.spec.md`: fix rounds and when they stop (4 paths). Playbook: `decision-tree`.
- `05-end-of-run-tree.html` + `.spec.md`: the end-of-run check: incomplete, 0 breaks, or breaks found (3 paths). Playbook: `decision-tree`.
- `06-where-it-fits.slides.html` + `.spec.md`: where `/cross-critique` sits next to pstack and the other cross skills, what it reuses and what is new, the three reference runs, and what done looks like. Playbook: `slides`.
- `07-fix-mode-run.gif` (frames in `07-fix-mode-run-frames/`) + `.spec.md`: a fix-mode run walked step by step through demo 01. Playbook: `video` (screenshot fallback).

**Rules:**
- **Who runs it:** the user runs `/cross-critique` by hand. This plan adds no call to it from any other skill.
- **Scope modes:** the skill accepts the whole codebase, a named file or folder, or a named executed plan (`plan N`, which focuses on what that plan built). With no scope, it attacks the whole codebase focused on the branch's changes compared with `main` plus uncommitted work.
- **No changes to focus on:** with no scope and no changes compared with `main` and no uncommitted work, it attacks the whole codebase with equal weight and says there was nothing new to focus on.
- **Unresolvable scope:** a path that does not exist, or a `plan N` that has not been executed, stops the run before any attack with a one-line reason, and nothing changes.
- **Playbooks:** the skill keeps its playbooks in a playbook folder. This plan ships one, code review. A second playbook can be added later without changing the skill's own instructions.
- **Attack areas:** every attack covers 12 areas plus "Other":
  - **Always run:** intent/logic, edge inputs, error handling, environment/dependencies, integration/blast radius, verification gaps.
  - **Only when triggered:** state/idempotency, concurrency, injection/path traversal, guard bypass/access control, secrets/exposure, resource exhaustion.

  An area that does not apply to a part is marked `–` with a one-line reason. A break that fits no area goes under "Other" and is never dropped. Docs (such as a `SKILL.md`) are the source of intent. No separate doc-consistency area.
- **Proof:** a break is listed as proven only with a command and its output, and the command reproduces the break when re-run by someone other than the attacker that found it. When the user runs it, it reproduces too. Every other finding is listed under "Unproven: suspected risks and weak spots", with what was tried or why it was not run, and is never fixed.
- **Severity:** every proven break has exactly one level:
  - **Critical:** data loss, a security hole, or the main feature unusable.
  - **High:** a main feature gives wrong results or crashes in normal use.
  - **Medium:** breaks only in an unusual but realistic situation.
  - **Low:** cosmetic, or needs a very odd input.
- **Output:** every run ends with a report file plus a summary table in chat.
  - **The chat summary shows:** the scope, the count of proven breaks per severity, the count of unproven items, one row per proven break (id, severity, area, what breaks), and the report's path.
  - **The report's sections, in order:** a header, "Proven breaks", "Fix rounds" (fix mode only), "Unproven", "Coverage grid".
  - **Each proven break shows:** severity, area, what breaks, the proof (command plus output) and where (file:line).
- **Coverage grid:** one row per part of the scope, one column per area (12 + Other). Every cell is exactly one of: `✅ 0`, `❌ n`, `–` with a reason, or `⚠` (could not attack) with a reason. If any cell is blank or any part has no row, both the chat and the report say "Run incomplete" and that it is not a pass.
- **Big scopes:** a huge scope is split into slices, and every slice is attacked, never a sample.
- **Unsafe to run:** anything unsafe to run (live external services, deleting real data, pushing) is not run, and is marked `⚠` with the reason.
- **Markdown:** markdown files in the scope are marked `–` in every column ("code review attacks only runnable code").
- **Nothing breaks:** a run with no proven breaks says "0 proven breaks" and still shows the full grid and the unproven list.
- **Report-only default:** without fix mode, no project file changes except the new report file.
- **Fix mode:** every proven break whose fix stays inside the scope goes to pstack's bug-fix route (repro, root cause, failing test first, smallest fix). Then fresh attackers, who did not write the fixes, attack the scope again. Fix mode stops when a round finds 0 new proven breaks or after round 3. Anything left is listed for the user. Each break's status reads fixed and holding, waiting for the user, or left. The report's "Fix rounds" section explains every round.
- **Held breaks:** in fix mode, a security, data or product-behaviour break is not fixed until the user answers yes, no or show me.
- **Out-of-scope fixes:** in fix mode, a break whose fix needs code outside the scope is reported and not fixed. The one exception is new tests: a fix may add new tests outside the scope, but never changes an existing test or any other file there.
- **Weakened tests:** in fix mode, a fix that weakens or deletes a test is rejected, and the break is listed as left. No test is ever weakened or deleted.
- **Reference runs:** these behave as in demos 01, 06 and 07:
  - `/cross-critique`: focused mode, report only.
  - `/cross-critique skills/cross-plan/tools`: that folder only.
  - `/cross-critique plan 7 fix`: focused on plan 7, fix mode.

**Non-negotiables (`what`):**
1. Every Proven Break fails again when its command is run. **Verify by:** re-running every proof in the test run's report; all reproduce.
2. No part is called fine without being attacked. **Verify by:** every Coverage Grid cell is filled, and a run with a blank cell says "Run incomplete".
3. Without `fix`, nothing in the project changes except the new report file. **Verify by:** comparing the project before and after a run.
4. No test is ever weakened or deleted. **Verify by:** giving the guard a fix that loosens a test; it is rejected.
5. Outside the scope, fix mode only adds new tests. **Verify by:** comparing the files outside the scope before and after a fix run.
6. Security, data and product-behaviour breaks are never fixed without the user's yes. **Verify by:** planting one of each and running with `fix`; all three are held.
7. Fixes stay on their own branch, and nothing is pushed or merged. **Verify by:** the user's branch and working files are identical before and after, except for the new report file, and no remote changes.
8. Finding power: on a test project with 16 planted breaks (at least 1 per Attack Area; 6 Critical or High, 10 Medium or Low), a run lists all 6 Critical or High and at least 8 of the 10 Medium or Low as Proven Breaks, in 2 runs in a row. Every missed planted break sits in an attacked cell, never a blank one. **Verify by:** scoring both reports against the answer key.
9. Reports and chat never show a full secret, only where it is and its first 4 characters. **Verify by:** planting a fake key and searching the report and the chat for it.
10. Attackers never call live outside services, push, send messages, or touch files outside their own copy of the project. An attack that needs any of these is marked `⚠` with the reason. **Verify by:** a planted part that calls an outside service is marked `⚠`, and the run's transcripts show no such call.

**More rules:**
- **Big runs:** the number of attackers is always shown before the attack starts. With more than 20, the run waits for the user's yes.
- **Answering held breaks:** the user is asked once, at the end of the run. `yes`: it is fixed, then attacked by fresh attackers, even when the 3 rounds are used up. `no`: it stays in the report as "left". `show me`: the planned fix is shown, then the user is asked again.
- **No git:** in a project without git, the run stops before any attack and says why.
- **No pstack agent:** with `fix` and no pstack agent installed, the run says so before starting and offers a report-only run.
- **Any language:** it attacks code in any language that runs on the user's machine.
- **Test files are code:** they get grid rows and are attacked.
- **Started only by the user:** Claude never starts `/cross-critique` on its own.
- **Clean-up:** the attackers' copies of the project are deleted when the run ends.

- Research behind these rules: `plan/plan-16/research-01-pstack.md`, `research-02-industry.md`, `research-03-attack-areas.md` (background only; not Checks).

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **The skill is empty.** `skills/cross-critique/` exists but holds no files: no `SKILL.md`, and no `playbooks/` folder or `playbooks/code-review.md`. Skills with playbooks follow `skills/cross-research/` (`SKILL.md` + `playbooks/`).
- **Not installed.** `~/.claude/skills/cross-critique` does not exist. The README's install loop (`README.md`, "Install") links every `skills/*/` that holds a `SKILL.md`, so the skill is picked up once its `SKILL.md` exists and the loop is run again.
- **No scope resolution.** Nothing turns "nothing / a path / `plan N` / whole codebase" into a scope. The repo's `skills/interrogate/SKILL.md` attacks only the branch diff, and it is behind pstack's current version (`README.md:157`).
- **No attack areas, coverage grid, unproven list or report format.** pstack `interrogate` names no attack areas and silently drops unproven and structural findings (`plan/plan-16/research-01-pstack.md`, `research-03-attack-areas.md`). No skill writes a critique report, and no folder convention for one exists (`/cross-research` saves to `research/` only on request).
- **The fix route lives outside the repo.** pstack's poteto-mode bug-fix playbook is only in the plugin cache, under a version-numbered path (`~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/skills/poteto-mode/playbooks/bug-fix.md`). `skills/third-party/pstack/` vendors only `blast-radius`, `sharpen` and `claude-code.md` (the map from Cursor names to Claude Code names). No fix rounds with fresh attackers, cap or held-break handling exist anywhere outside the one-PR `taste_test` → `remake` loop.
- **No agent for attackers outside a plan run.** The repo's agents (`agents/`) are built for `/cross-execute` and `/cross-research`. `arena` and `interrogate` agents start as `cross-runner-chef` only inside an Execution Sub-agent. Nothing is defined for attackers started by a hand-run skill.
- **Docs do not mention it.** `README.md` (the skill and agent tables, folder tree and Install steps), `docs/skill-catalogue.md`, `docs/picking-a-skill.md` with its diagram, and `docs/architecture.md` have no entry for `/cross-critique`.
- **No planted-break test project.** `test/` has helpers (`cdp.py`, `plan_view.py`, `tree_demo.py`, `research_report.py`) and per-plan folders, but no test project with planted breaks and nothing that scores a run against them.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- Study how pstack handles everything related to code review (review, adversarial breaking, picking the best options) and build on it. (from initial request)
- Fixes follow pstack's principles and philosophy, or call pstack itself; "even if it was just hooked up to pstack that could work". (from initial request)
- Option E chosen: in fix mode, every proven break goes to pstack's bug-fix route (poteto-mode's Bug fix playbook: reproduce, root cause, failing repro first, smallest fix), and a fresh attack round then checks the fixes. The finder never judges its own fix. (decided in step 1.1, after research)
- **Command:** free words in any order, no `--flags`: `whole`, `plan N`, a path, and `fix`. If the words are unclear, the skill asks.
- **Report file:** `critique/<nn>-<slug>.md` at the project root, `<nn>` the next free two-digit number, with the date inside the file. Same pattern as `research/`.
- **Attack method:** `playbooks/code-review.md` reads and follows `/interrogate`'s attack-and-prove steps by reference, and adds the scope modes, Attack Areas, Coverage Grid and Fix Rounds. `skills/interrogate/` is not changed (the pattern of ADR 0011). Its rule to leave out anything that was not run is replaced: those become Unproven Items.
- **Fixer:** each Proven Break goes to a fresh pstack agent: `poteto-agent` if it is installed, otherwise `pstack:poteto-agent` (plan 17 uninstalls the plugin and moves the agent into this repo, so this plan can run before or after it). It is briefed to follow its bug-fix playbook with the break's proof command as the repro. It stops before that playbook's last step, which opens a pull request. Nothing from pstack is copied into the repo.
- **Why the fixer may write tests:** ADR 0022.
- **Weakened tests:** after each Fix Round, every test that passed before it must still pass, and a fresh read-only judge (`cross-judge-chef`) rejects any deleted test, removed assertion or looser assertion.
- **Slices:** one grid row per file; a file over about 800 lines is split into its main sections.
- **Planted-break project:** a Verification Handler builds it at `test/fixtures/plan-16/planted/`, with 16 planted breaks, and an answer key (area, severity, location) kept outside that folder. The Check copies only the project to a temporary git repo, so attackers never see the key, and scores the Critique Report against it.
- **Attackers:** files are bundled into groups of about 800 lines, and each attacker tries every Attack Area that applies to its bundle. Code the user named or just built gets one attacker per model on the `interrogate reviewers` line of the pstack models rule (now opus, sonnet, haiku). In focused mode, the rest of the codebase gets 1 attacker per bundle. `whole` uses all the models everywhere. Attackers of focused code also follow it into the code that calls it, through the blast-radius area.
- **Agents at once:** at most 10 agents run at the same time, in batches, until every bundle has been attacked.
- **Attacker agent:** a new `agents/cross-critique-chef/AGENT.md`. It works only in its own git worktree, which includes the user's uncommitted changes, starts no agents, never fixes, and reports on every Attack Area it was given.
- **Proof check:** the main session re-runs every break's command in a clean copy of the project before it counts as a Proven Break. Every proof in the report is self-contained, so it still runs after the attackers' copies are deleted.
- **Where fixes land:** commits on a new branch `critique/<nn>-<slug>`: for each break, the failing test first, then the fix. When there are uncommitted changes, the branch's first commit is a snapshot of them. The user's working files and current branch do not change, and nothing is pushed or merged.
- **Links into `~/.claude`:** a link made for testing may point to a run's worktree. Before that worktree is removed, the link is pointed at the project root or deleted, so none is left broken.
- **Severity disputes:** the main session sets the level, using the four definitions.
- **Non-negotiable:** `skills/interrogate/` and every other existing skill stay unchanged. **Verify by:** no differences in those folders.
- **Terms:** Attack Area, Proven Break, Unproven Item, Coverage Grid, Critique Report, Fix Round and Held Break, as defined in `GLOSSARY.md`.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [scope] `/cross-execute` is for carrying out a plan, not a general-purpose way of making improvements.
- [how] The user "really, really" likes how pstack makes improvements.
- [scope] `skills/cross-mode/SKILL.md` and its playbooks (including `find-problems.md` and `fix.md`) being empty is intentional; leave them as they are.
- [what] Option E chosen: `/cross-critique` reports by default; a fix mode switch also gets every proven break fixed.
- [research] The user lacks background on the options and on what people normally do for adversarial code review and fixing what it finds, and asked for research before deciding.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 16.1 | Front door | `plan/plan-16/task-1.md` | `skills/cross-critique/SKILL.md` |  | no |
| 16.2 | Attack and report | `plan/plan-16/task-2.md` | `skills/cross-critique/SKILL.md`<br>`skills/cross-critique/playbooks/code-review.md`<br>`skills/cross-critique/templates/critique-report.md`<br>`agents/cross-critique-chef/AGENT.md` | 16.1 | no |
| 16.3 | Fix mode | `plan/plan-16/task-3.md` | `skills/cross-critique/SKILL.md`<br>`skills/cross-critique/fix-mode.md` | 16.2 | no |
| 16.4 | Docs | `plan/plan-16/task-4.md` | `README.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`docs/architecture.md`<br>`docs/images/build.py`<br>`docs/images/pick-a-skill.svg` | 16.3 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
