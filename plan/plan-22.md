
# Plan: The pstack skills

**id:** 22  ·  **Date:** 2026-12-08  ·  **Status:** in progress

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
Bring the chosen skills of pstack 0.15.36 and its `comment-sicko` agent into this stack, changed as little as possible. Give the cut-down copies (`why`, `architect`, `arena` and 14 principles) back everything they lost, and remove `sharpen`. Each skill starts only the way the map decided: some only when the user types them, some also when a skill's step names them, some whenever an agent finds them useful. Anyone who installs the stack from its README then has pstack's problem-solving, without the pstack plugin.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** the stack is bad at problem-solving, and the user really likes how pstack does it.
- **Why this result:** pstack's skills are kept as close to the original as possible, because cut-down copies lost behavior (`why` went from 810 lines to 8). Only cross skills make PRs, so the user can use these skills while building "without having to worry about whether it's gonna create a bunch of PR's". The cross skills must keep working, because the next plans build on these skills.
- **Why this approach:** editing pstack's text in place keeps every behavior and a small difference from pstack. The user chose exactly this, in decision record 0021. Live runs only where the answer depends on searching the project keeps the cost down. The rest are near-copies that a line-by-line comparison covers.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Touching the pstack plugin, or bringing in newer versions of pstack. The user does both.
- `setup-pstack`, `ketchup-video`, `statechart`, `create-formal-verification-skill`, `maintain-formal-verification-skill`, `poteto-help`, `automate-me`, `typescript-best-practices`, `make-bot-ui`, `poteto-mode`, `poteto-agent`, `control-ui`, `control-cli` and `deslop`.
- Changing the steps of the cross skills so they name the pstack skills. That belongs to [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89), [Plan: /cross-critique](https://github.com/rosscarmen71/cross-stack/issues/93) and [Plan: /cross-design](https://github.com/rosscarmen71/cross-stack/issues/77). The one exception in this plan is step 2 of `skills/cross-execute/playbooks/bug-fix.md`, which stops starting `why`.
- The line that tells every skill to read `principle-work-like-a-professional`. That belongs to [Plan: Work like a professional](https://github.com/rosscarmen71/cross-stack/issues/74).
- `maintain-verification-skill` no longer making PRs. That belongs to [Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94).
- What takes the place of `poteto-mode` and its helpers, and PRs for what `/correct` leaves in the folder. Those belong to [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96) and [Plan: /cross-mode: long jobs](https://github.com/rosscarmen71/cross-stack/issues/97).
- The overview of the whole stack. That belongs to [Plan: Guides and clean-up](https://github.com/rosscarmen71/cross-stack/issues/100). This plan updates only its own lines in the guides.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Test installs and live runs always use a temporary test home folder, never the user's real `~/.claude`. If one can't work that way, stop and ask the user.
- Moving `blast-radius` out of `skills/third-party/pstack/` and deleting the `sharpen` folder may go ahead without asking.
- Task 22.7: always stop and ask the user right before deleting the link `~/.claude/skills/sharpen`. It is the only change to the user's own Claude setup.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
The stack holds Claude Code versions of 14 more pstack 0.15.36 skills and the `comment-sicko` agent, and its cut-down copies (`why`, `architect`, `arena` and 14 principles) do everything pstack's do. Each skill keeps pstack's text except where it can't work here, and starts only as the map decided. `sharpen` is gone. No pstack skill pushes or makes a PR, and the pstack plugin is untouched. Anyone who installs the stack from its README has all of it.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-22/demos/01-before-and-after.html` (+ `.spec.md`). Pretend chats in this project, today next to after the plan: `/how` "how does /cross-map pick the next ticket?", `/why` "why did the verification hook start blocking edits?", `/correct`, and a plain chat. Made with the interactive-prototype playbook.
- `plan/plan-22/demos/02-skill-map.slides.html` (+ `.spec.md`). Every pstack skill: what comes in, who can start each one, which copies are restored, the only differences from pstack, what leaves no trace on GitHub, and what is left out. Made with the slides playbook.
- `plan/plan-22/demos/03-nothing-lost.html` (+ `.spec.md`). The 92 things missing today from the 17 cut-down copies, all back after the plan, with the deliberate differences marked. Made with the interactive-prototype playbook.
- Done when `/how` "how does /cross-map pick the next ticket?" walks the steps in order, and every `file:line` it names exists and says what the answer claims.
- Done when `/why` "why did the verification hook start blocking edits?" names commits `e66bbbb` and `bfce77c`, marks each claim as found or guessed, and lists every source it couldn't reach.
- Done when `/correct` finds a mistake that really happened at least twice in this project, adds a guard, shows the guard failing on the code from before one of those fixes, and leaves one commit on the current branch for each mistake. Nothing is pushed and no PR is made.
- Done when a fresh agent compares every incoming and restored skill and agent with pstack 0.15.36, behavior by behavior, and finds 0 missing and 0 partial apart from the differences listed in demos 2 and 3.
- Only the user can start `why`, `correct`, `reflect`, `recall`, `bro`, `ketchup` and `teach`.
- `how`, `swarm`, `arena`, `interrogate`, `architect`, `no-comments`, `blast-radius`, `show-me-your-work` and `figure-it-out` start only when the user types them or a step of a skill names them. A chat in which the user typed no skill never starts them.
- Any agent can start `benchmark-checklist`, `unslop` and `technical-writing` when it judges they fit.
- Principles are read only when a skill or step points to them. In a chat in which the user typed no skill, none is read.
- `tdd`, `in-your-own-words`, `create-verification-skill` and `maintain-verification-skill` start the same way as today.
- The deliberate differences from pstack: `architect` always uses several designers unless the change is really small; `swarm` tells the user how many agents and why before it starts them; `reflect` asks before adding to a task list, and changes the user's skills in their folder only after their yes, committing nothing; `recall`, `teach`, `comment-sicko` and step 2 of `skills/cross-execute/playbooks/bug-fix.md` read the related commits and PRs themselves and never start `why`.
- `/why` uses only the sources it can reach, and lists the ones it couldn't check.
- `/recall` reads only the current project's past chats, unless the user names another project.
- Everything works for anyone who installs the stack from the README. This is proven in a test home folder with no pstack plugin and none of the user's personal files.
- No skill or agent names a Cursor-only thing (`.mdc`, `generalPurpose`, `readonly`, `mcps/`, `AskQuestion`, Grok models, `~/.cursor`, Cursor cloud machines, `create-skill`, Bugbot), or anything that is left out or doesn't exist in the stack or in Claude Code.
- Where pstack's default model is Grok, the default is Sonnet, and `~/.claude/rules/pstack-models.md` overrides it. Opus, Sonnet and Haiku count as different models.
- No pstack skill or agent pushes, opens a PR or merges.
- `sharpen` is gone from the stack, and `~/.claude/skills/sharpen` no longer exists.
- The pstack plugin is not touched.
- `principle-redesign-from-first-principles` keeps "or feature", and `blast-radius` keeps its quick look at PRs and commits in place of `why`.

**Non-negotiables (what)**
- **NN1 · Nothing lost.** Every incoming and restored skill and agent does everything pstack 0.15.36's does, apart from the differences listed in demos 2 and 3. **Verify by:** a fresh agent lists each original's behaviors and finds 0 missing and 0 partial.
- **NN2 · Nothing points nowhere.** No skill or agent names a Cursor-only thing, a left-out skill, or anything that doesn't exist in the stack or in Claude Code. **Verify by:** a text check over every adapted file with 0 hits, and a link check with 0 broken links.
- **NN3 · Nothing reaches GitHub.** No pstack skill or agent pushes, opens a PR or merges. `/correct` makes only local commits, one for each mistake. **Verify by:** after the live `/correct` runs, nothing new is on GitHub and the only new commits are guards. Also a text check of every adapted skill for push, PR and merge instructions.
- **NN4 · Only the user starts the typed skills.** `why`, `correct`, `reflect`, `recall`, `bro`, `ketchup` and `teach` start only when the user types them. **Verify by:** each has `disable-model-invocation: true`, and no skill, playbook or agent in the stack tells an agent to start one.
- **NN5 · Plugin untouched.** The pstack plugin's files and its on/off line in `~/.claude/settings.json` are the same before and after. **Verify by:** comparing both before and after the build.
- **NN6 · No invented facts.** Every commit, PR, file and line cited in the 9 live answers exists and says what the answer claims. **Verify by:** looking up each one in the saved answers.
- **NN7 · Works from the README alone.** Following the README's install steps in an empty test home, with no pstack plugin, gives every incoming skill and agent. **Verify by:** installing into a test home, then listing the skills and agents there.
- **NN8 · The user's chats stay private.** `/recall`, `/reflect` and `show-me-your-work` read only the current project's chats, unless the user names another project. **Verify by:** a text check for the rule in all three, and a live `/recall` that opens no other project's folder under `~/.claude/projects/`.
- **NN10 · The cross skills keep working.** Every test of this project that passes before the build still passes after it. **Verify by:** running `python3 -m unittest discover -s test -t .` before and after.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
Measured on 2026-12-08 against pstack 0.15.36 (`~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/`, marketplace commit `05b49176`) and GitHub's main at `69ec71b`. Every pstack-derived file is the same in the user's folder and on GitHub.

**Not in the stack yet**
- 14 skills: `how` (3 files, 128 lines), `swarm` (43), `no-comments` (26), `show-me-your-work` (3 files, 127, including `scripts/log.sh`), `figure-it-out` (54), `correct` (32), `reflect` (5 files, 250), `recall` (37), `bro` (7), `ketchup` (43), `teach` (23), `benchmark-checklist` (39), `unslop` (62), `technical-writing` (108). So `/how`, `/correct` and the others are "Unknown skill" without the plugin.
- The agent `comment-sicko` (`agents/comment-sicko.md`, 32 lines). `agents/` holds only the six cross agents, and the README links only those.
- `blast-radius` and `sharpen` sit unchanged in `skills/third-party/pstack/`. `~/.claude/skills/sharpen` links to the copy there. `sharpen` is also named in `docs/skill-catalogue.md:58` and in test fixtures.

**Cut-down copies** (demo 3 lists each missing piece)
- `skills/why/SKILL.md`: 8 lines in 1 file, against 810 lines in 13 files. All 12 reference files and every step are missing.
- `skills/architect/SKILL.md`: 10 lines in 1 file, against 193 lines in 4 files. Phases A to E and the 3 reference files are missing.
- `skills/arena/SKILL.md:19` drops the end of its line, which points to poteto-mode's Subagents section.
- 14 principles are 3 to 23 lines shorter than pstack's: attack-the-premise, boundary-discipline, build-the-lever, explain-the-number, fix-root-causes, foundational-thinking, make-operations-idempotent, minimize-reader-load, model-the-domain, prove-it-works, separate-before-serializing-shared-state, sequence-verifiable-units, test-behavior-not-implementation, type-system-discipline.
- `principle-explain-the-number:14` links to `../benchmark-checklist/SKILL.md`, which doesn't exist.

**Cursor-only text** (pstack is written for Cursor)
- Line 9 of 13 originals points to "the Claude Code adapter" at `../../docs/harness/claude-code.md`. The repo has it as `skills/third-party/pstack/claude-code.md` (67 lines, the same as pstack's). It tells agents to call pstack skills as `/pstack:<name>`, which only works with the plugin.
- Cursor tool and model names in the new skills: `how:13`, `swarm:13,24,29,31`, `no-comments:21`, `show-me-your-work:59`, `figure-it-out:15,36`, `why:13,15,25,37,51`, `reflect` (SKILL `:17,20,27,29,34,37,41,53,58-60`, and all 4 reference files), `recall:17`, `comment-sicko` none.
- Still in copies here: `arena:19,24,30` (`~/.cursor/rules/pstack-models.mdc`, Grok, Task tool, readonly judge), `interrogate:16` (`generalPurpose`, and its adapter line was removed), `create-verification-skill:11,27,38` and `maintain-verification-skill:25` (`.cursor/skills/verify-*`).
- `reflect` copies skills to `.cursor/skills/` and hands off to Cursor's `create-skill`. `recall` and `show-me-your-work` read Cursor chat transcripts under `~/.cursor/projects/`. In Claude Code they are `~/.claude/projects/<slug>/<session>.jsonl`.

**Pointers to things that are left out**
- 9 lines say "per the Subagents section of the poteto-mode skill": `how:13`, `swarm:24`, `arena:19`, `no-comments:21`, `show-me-your-work:69`, `figure-it-out:33`, `why:13`, `reflect:29`, `recall:21`. `figure-it-out:15` reads poteto-mode's Principles section.
- `recall:19` names `automate-me` and the `session-pickup` playbook. `principle-type-system-discipline:9` names `typescript-best-practices`.

**Who can start what** (the `disable-model-invocation` switch)
- All 19 originals have it on. The copies of `why`, `architect`, `interrogate`, `tdd`, `in-your-own-words` and `principle-separate-before-serializing-shared-state` lost it. The other 23 principles, `arena`, `create-verification-skill` and `maintain-verification-skill` keep it.

**`why` started by others**
- `skills/cross-execute/playbooks/bug-fix.md:13` (step 2) starts `why`. In pstack, `recall:15,22`, `teach` and `comment-sicko:26` start it too.

**What leaves the chat**
- pstack's `correct:26` makes one commit for each mistake and pushes nothing.
- `reflect:51` files to a tracker without asking, and `:53` copies and edits skills after approval.
- Models file: `how`, `swarm`, `arena`, `architect`, `interrogate`, `why` and `reflect` read role lines. `~/.claude/rules/pstack-models.md` already has all 12 roles. pstack's default for a missing line is Grok in several of them.

**Install and guides**
- `README.md:140-143` links every `skills/*/` and `skills/third-party/*/*/` folder, so new skills in `skills/<name>/` are linked automatically. `:149-155` link agents by name. `:7`, `:120` and `:218` describe the pstack copies, `:218` saying `architect` is "a two-line version".
- `docs/skill-catalogue.md:41-58` lists the pstack skills, calling `architect` "shortened" and `blast-radius` and `sharpen` "unchanged". `docs/picking-a-skill.md:24`, `GLOSSARY.md:261,409` and `docs/architecture.md:23` name some of them.

**Tests**
- No test checks the text of a pstack copy. `test/plan_2/test_plan_level.py:66-69` checks every `skills/principle-*` for a `hooks:` line. Snapshot guards in `test/plan_1` and `test/plan_5` list 50 pstack-copy files, but run only while those plans are in progress.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- **Edit in place, change as little as possible** (decision record 0021). Keep pstack 0.15.36's text line for line. Change only lines that name Cursor-only things, words `GLOSSARY.md` says to avoid, things that are left out, and the four deliberate differences. A clause that names a left-out skill is removed, not reworded around it.
- **Folders.** Every incoming skill goes in `skills/<name>/`, with all of its reference and script files, so the README's install loop links it. `blast-radius` moves there from `skills/third-party/pstack/`. `comment-sicko` goes in `agents/comment-sicko/AGENT.md`, and the README's install steps link it.
- **Source record.** `skills/third-party/pstack/ADAPTED.md`, next to pstack's license, lists every adapted skill and agent with its pstack path and version 0.15.36 (commit `05b49176`).
- **Shared notes.** `skills/third-party/pstack/claude-code.md` stays as the table for turning Cursor names into Claude Code names. It gains poteto-mode's "Subagents" section. Its `/pstack:<name>` rows become the plain names. The 9 lines that point to "the Subagents section of the poteto-mode skill", and `figure-it-out:15`, point there instead.
- **Who can start what.** Skills that only the user may start, and skills that the user or a step may start, keep `disable-model-invocation: true`. The copies that lost it get it back, except `tdd` and `in-your-own-words`, which stay as today. A step that names one tells the agent to open its file. `benchmark-checklist`, `unslop` and `technical-writing` have the switch removed. Principles keep it.
- **Helpers inside `/cross-execute`.** Agents that an `arena` or `interrogate` starts during a build are still started as `cross-runner-chef`, as today.
- **Models.** Where pstack defaults to Grok, the default is Sonnet. `~/.claude/rules/pstack-models.md` still wins.
- **`/reflect`** asks before adding anything to the project's GitHub issues. It edits a skill of this stack in place, and commits nothing. For a skill from elsewhere, it shows the change and asks where to put it.
- **Chat history.** `recall`, `reflect` and `show-me-your-work` read Claude Code's transcripts at `~/.claude/projects/<slug>/`, with helpers' transcripts in `<session>/subagents/`.
- **`sharpen`** is deleted from `skills/third-party/pstack/`, from `docs/skill-catalogue.md`, and as the link `~/.claude/skills/sharpen`.
- **Guides.** Only the lines this plan makes wrong change: the README's folder list, install steps and its lines about the pstack copies, the pstack rows of `docs/skill-catalogue.md`, and lines in `docs/picking-a-skill.md` and `GLOSSARY.md` that name these skills. No new guide pages.
- **How skills are proven.** `/how`, `/why` and `/correct` each run on 3 requests (a normal one, a hard one, and one where the skill should hold back), in a test home folder that installed the stack from the README, with no pstack plugin. That is 9 runs, judged by two judges on different models, and read by the user. Every other incoming and restored skill and agent is checked by a fresh agent comparing it with pstack 0.15.36, behavior by behavior.
- **NN9 · Same source.** Every incoming and restored skill and agent comes from pstack 0.15.36 (commit `05b49176`), even if a newer version comes out during the build. **Verify by:** every row of `ADAPTED.md` says 0.15.36, and a diff against that version shows only the allowed changes.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Which pstack skills come in?: https://github.com/rosscarmen71/cross-stack/issues/37
- [map] Grill: Which steps of the cross skills name the pstack skills?: https://github.com/rosscarmen71/cross-stack/issues/61
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [users] "Anyone" means anyone who installs the stack from its README, with Claude Code and without the pstack plugin. On the user's own computer, the plugin's copies show up beside these until they remove it.
- [scope] The source is pstack 0.15.36, at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (marketplace commit `05b49176`).
- [scope] On 2026-12-08, the user's folder was 11 commits behind GitHub's main (the `/cross-prototype` work) and 2 ahead, with many uncommitted decision records.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 22.1 | /how and /why, and what every pstack skill shares | `plan/plan-22/task-1.md` | `skills/how/`<br>`skills/why/`<br>`skills/third-party/pstack/claude-code.md`<br>`skills/third-party/pstack/ADAPTED.md`<br>`skills/cross-execute/playbooks/bug-fix.md` |  | no |
| 22.2 | /correct, /reflect and /recall | `plan/plan-22/task-2.md` | `skills/correct/`<br>`skills/reflect/`<br>`skills/recall/` | 22.1 | yes |
| 22.3 | Explaining to you: bro, ketchup and teach | `plan/plan-22/task-3.md` | `skills/bro/`<br>`skills/ketchup/`<br>`skills/teach/` | 22.1 | yes |
| 22.4 | Design, contests and long jobs | `plan/plan-22/task-4.md` | `skills/architect/`<br>`skills/arena/`<br>`skills/interrogate/`<br>`skills/swarm/`<br>`skills/figure-it-out/`<br>`skills/show-me-your-work/` | 22.1 | yes |
| 22.5 | Writing and code clean-up | `plan/plan-22/task-5.md` | `skills/no-comments/`<br>`agents/comment-sicko/`<br>`skills/unslop/`<br>`skills/technical-writing/`<br>`skills/benchmark-checklist/`<br>`skills/blast-radius/`<br>`skills/third-party/pstack/blast-radius/`<br>`README.md` (agent install lines) | 22.1 | yes |
| 22.6 | The principles get back what they lost | `plan/plan-22/task-6.md` | `skills/principle-attack-the-premise/`, `-boundary-discipline/`, `-build-the-lever/`, `-explain-the-number/`, `-fix-root-causes/`, `-foundational-thinking/`, `-make-operations-idempotent/`, `-minimize-reader-load/`, `-model-the-domain/`, `-prove-it-works/`, `-separate-before-serializing-shared-state/`, `-sequence-verifiable-units/`, `-test-behavior-not-implementation/`, `-type-system-discipline/`<br>`skills/create-verification-skill/`<br>`skills/maintain-verification-skill/` | 22.5 | yes |
| 22.7 | sharpen gone, and the guides say what's true | `plan/plan-22/task-7.md` | `skills/third-party/pstack/sharpen/`<br>`~/.claude/skills/sharpen`<br>`README.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`GLOSSARY.md`<br>`test/fixtures/` (files naming `sharpen`) | 22.2, 22.3, 22.4, 22.5, 22.6 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-09: Tasks 22.1 to 22.7 built on branch `worktree-plan-22`. 22.1's shared notes (`claude-code.md`, `ADAPTED.md`) were written first, then 22.1 to 22.5 ran together, 22.6 after 22.5, and 22.7 last.
- 2026-12-09: The user chose to keep the link `~/.claude/skills/sharpen`. The final verification line saying it no longer exists is not met, by the user's choice.
- 2026-12-09: The user chose to skip the live runs of `/how`, `/why` and `/correct`. The three "Done when" lines for them, NN3's check after the `/correct` runs, and NN6 were not run. The text checks (`plan/plan-22/run/pstack.py`) and three fresh judges' comparisons with pstack 0.15.36 stand in their place.
