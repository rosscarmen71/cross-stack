
# Plan: Integrate pstack

**id:** 17  ·  **Date:** 2026-12-03  ·  **Status:** discarded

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
Adapt the pstack plugin's problem-solving and communication skills, `poteto-mode`, and the agents `poteto-agent` and `comment-sicko` into Cross_Skills. Bring the 32 pstack skills already copied there back to their full pstack behavior. Then anyone who installs Cross_Skills through the README can use pstack's problem-solving in any project with Claude Code, and the pstack plugin is uninstalled. In-scope skills: how, figure-it-out, blast-radius, correct, sharpen, swarm, reflect, recall, benchmark-checklist, statechart, create-formal-verification-skill, maintain-formal-verification-skill, show-me-your-work, teach, bro, ketchup, ketchup-video, unslop, technical-writing, no-comments, poteto-mode. Also adapt three skills from Cursor's `cursor-team-kit` plugin that pstack relies on: control-cli, control-ui and deslop.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** The user's stack is "god-awful at problem-solving", and they really like how pstack problem-solves. They want to use pstack for problem-solving in their stack. That is most of the reason.
- **Why this result:** The adapted skills are not wired into the cross workflows or cross skills because many changes to those are coming (the user, step 1.1).
- **Why this approach:** The user gave no reasons of their own for the `how` choices. They accepted the agent's recommendations, whose main reason is in ADR 0021: in-place edits keep every behavior and a small diff against pstack.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Wiring pstack skills into the existing cross workflows or cross skills (`/cross-plan`, `/cross-execute`, `/cross-mode` and the others). Many changes to those are coming, so this plan does not integrate into them yet.
- The pstack skills `poteto-help`, `setup-pstack`, `automate-me`, `typescript-best-practices`, `make-bot-ui`, and the `benny` automation. Once the plugin is uninstalled they are no longer available.
- Support for Cursor or any tool other than Claude Code.
- Cursor's separate `orchestrate` plugin (it is built on Cursor's cloud-agent SDK). `poteto-mode`'s own Orchestrate playbook is in scope.
- Changing `cross-mode`. It stays as it is, next to the adapted `poteto-mode`; merging them is a later plan.
- Anything from `Pstack_Based_Software_Factory`. It is old and broken, and was deleted on 2026-12-03.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Tools needed for testing may be installed only in a temporary folder that is deleted afterwards. Nothing is added to the user's Mac or Claude Code settings. If a tool cannot be installed that way, stop and ask the user.
- Test installs and live runs use a temporary home folder, never the user's real `~/.claude`. If a live run cannot work that way, stop and ask the user.
- Task 17.10: always stop and ask the user right before uninstalling the pstack plugin. It is the only change allowed to the user's real Claude Code setup.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Cross_Skills holds Claude Code versions of 21 pstack skills, 3 `cursor-team-kit` skills and 2 pstack agents that were not there before, and its 32 earlier pstack copies do everything their originals do. Each adapted skill is credited and records the commit it came from. Anyone who runs the README's Install steps gets pstack's problem-solving in any project, with no pstack plugin installed and no skill listed twice. The cross skills are unchanged.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-17/demos/01-problem-solving-in-action.html` (+ `.spec.md`). Mock Claude Code sessions for S1 `/why`, S2 `/how` and S3 `/correct` in a test project with no pstack plugin, today next to after the plan. Made with the interactive-prototype playbook.
- `plan/plan-17/demos/02-skill-map.slides.html` (+ `.spec.md`). Where every pstack skill lives before and after: the 24 new skills and 2 agents, the 32 restored skills, what replaces each Cursor thing pstack relied on, what is left out, what stays untouched. Made with the slides playbook.
- `plan/plan-17/demos/03-adapted-skill-anatomy.slides.html` (+ `.spec.md`). pstack's `why` next to the adapted `why`, showing the four adaptation rules, the recorded source commit and the credit line. Made with the slides playbook.
- `plan/plan-17/demos/04-missing-tool.html` (+ `.spec.md`). What a skill does when the outside tool it needs is missing: stop, name the install command, change nothing. Made with the decision-tree playbook.
- `plan/plan-17/demos/05-poteto-mode-routing.html` (+ `.spec.md`). How the adapted `poteto-mode` routes a request to `/how`, `/why`, `figure-it-out` or a playbook, including the Orchestrate playbook and local runs. Made with the decision-tree playbook.
- `plan/plan-17/demos/06-behavior-audit.html` (+ `.spec.md`). The 208 behaviors of the 32 copied skills' pstack originals, each marked kept, partial, missing, Cursor-only or added, as of 2026-12-03. After the plan, none is missing or partial. Made with the interactive-prototype playbook.
- These are proven by live Claude Code sessions in a test project, started by typing what a user would type, with the transcript stored as Evidence: scenarios S1–S3 (Demo A), the stop when a tool is missing (Demo D), and the 5 example requests in Demo E's spec.
- Every other skill requirement is proven by text Checks (Cursor-only words, names that do not exist, glossary words to avoid, credits) and by a Judge comparing each adapted skill with its original, behavior by behavior.
- `arena`'s cross-judge runs when only Claude models are available: Opus, Sonnet and Haiku count as different families, and the judge is never on the parent's model.
- Every in-scope skill from the `goal` (the pstack skills and `control-cli`, `control-ui` and `deslop`) is in Cross_Skills, and running the README's Install steps makes each one available in a fresh project in Claude Code.
- The 32 pstack skills already in Cross_Skills (`why`, `architect`, `interrogate`, `arena`, `tdd`, `in-your-own-words`, `create-verification-skill`, `maintain-verification-skill` and the `principle-*` skills from pstack) do everything their pstack original does. No behavior of the original is missing (failure F1).
- No adapted skill or agent mentions anything Cursor-only: no `.mdc` rules, no `generalPurpose` or `readonly` agent settings, no `mcps/` folder, no Cursor tools. This covers instructions to the agent (the Markdown files) and any Cursor path or command in a script, not ordinary code such as TypeScript's `readonly`.
- Every skill, agent, principle or tool an adapted skill names exists in Cross_Skills or is built into Claude Code (such as `skill-creator`, `/code-review`, `/simplify`, `/run`, the Agent tool, AskUserQuestion and Claude Code's chat transcripts), so a run never stalls or guesses at a missing one (failure F2).
- `poteto-mode` sends a standing multi-day program to its own Orchestrate playbook, whose workers run locally in separate worktrees.
- Where a pstack playbook sends work to a Cursor cloud machine (`poteto-mode`'s Orchestrate, Autopilot-full, Multi-phase plan and Shipping playbooks, and `swarm`), the adapted version runs that work locally in Claude Code and says it ran locally instead of on a cloud machine.
- Adapted skills use the words in `GLOSSARY.md`, not the words it lists to avoid.
- The pstack plugin is uninstalled, and no skill name appears twice in Claude Code's skill list (failure F3).
- When a skill needs a tool that is not installed (TLA+ for `statechart`, a video renderer for `ketchup-video`, a prover for the formal-verification skills, a browser driver for `control-ui`, a terminal driver for `control-cli`), it stops, gives the exact install command, and changes nothing.
- Every skill and agent adapted from pstack is credited, with pstack's license, in the repo's third-party credits. `control-cli`, `control-ui` and `deslop` are credited the same way, with `cursor-team-kit`'s license.
- Every adapted skill and agent records the version or commit of its source (pstack or `cursor-team-kit`) that it was adapted from.
- Claude can start every adapted skill on its own, except `poteto-mode` and the principles. `poteto-mode` has `disable-model-invocation: true`, so it runs only when the user types it. The 23 pstack principles that have the flag today keep it, and `principle-separate-before-serializing-shared-state` stays without it. No other adapted skill has it.
- No adapted skill tells the agent to read `skills/third-party/pstack/claude-code.md`; the line in `arena` and `create-verification-skill` is removed.
- `poteto-mode` and `cross-mode` both exist, and this plan does not change `cross-mode`.
- No adapted skill is wired into any cross skill, and every cross skill that works today still works (failure F4).
- Scenario S1: in a test project, `/why` "why did the verification hook start blocking Verification Handlers?" cites the commits and PRs behind the change, marks its guesses as inferences, and says what the record does not answer.
- Scenario S2: `/how` "how does `/cross-execute` hand a Task to a sub-agent?" walks the runtime flow step by step, with `file:line` references that exist.
- Scenario S3: `/correct` "the verification hook keeps refusing writes that are allowed" cites both past cases (`e66bbbb` and `bfce77c`), adds a guard, and shows that guard failing on the code from before one of those fixes.
- The test project for S1–S3 is a clone of this repo.

**Non-negotiables (what)**
- **NN1 · Every behavior kept.** Each adapted skill and agent does everything its original does, apart from the changes the user approved in this plan (Cursor replacements, left-out skills, local runs, model defaults, `arena`'s families, missing tools, auto-start and ask-first). **Verify by:** a Judge lists each original's behaviors and finds 0 missing and 0 partial across all 56 skills and both agents.
- **NN2 · No Cursor-only instruction is left.** **Verify by:** a text Check over the adapted skills' and agents' Markdown, and over Cursor paths and commands in their scripts, with 0 hits.
- **NN3 · Every skill, agent or file an adapted skill names exists**, in Cross_Skills or in Claude Code. **Verify by:** a link Check with 0 unresolved names.
- **NN4 · Cross skills are safe.** No `skills/cross-*` file is edited, and every test that passes before the plan still passes. **Verify by:** the git diff of the plan's work, and `python3 -m unittest discover -s test -t .` before and after.
- **NN5 · A missing tool stops the skill.** It gives the install command, changes nothing, and never installs the tool unasked. **Verify by:** a live run without the tool, after which `git status` is clean (Demo D).
- **NN6 · Credit.** pstack's and `cursor-team-kit`'s MIT licenses are in the repo, and every adapted skill and agent has a credit row. **Verify by:** a text Check.
- **NN7 · No made-up citation.** Every commit, PR, file and line cited in S1–S3 exists and says what the answer claims. **Verify by:** looking up every citation in the stored transcripts.
- **NN8 · Works from the README alone**, without the pstack plugin or the user's personal files. **Verify by:** following the Install steps into an empty home folder, then finding every in-scope skill and agent there.
- **NN9 · Ask first.** When Claude started an adapted skill on its own, the skill asks before it commits, pushes, merges, deletes or posts anything. `poteto-mode` runs only when the user types it. **Verify by:** a live run where Claude starts `correct` on its own and asks before its first commit, a text Check for the ask-first rule in every auto-started skill that can do one of these things, and the flag in `poteto-mode`.
- **NN10 · Private chats.** `recall` and `reflect` read only the current project's chats unless the user names another project. **Verify by:** a text Check for the rule in both, and a live `/recall` whose transcript opens no other project's folder under `~/.claude/projects/`.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
Measured on 2026-12-03 against pstack 0.15.36 (`~/.claude/plugins/marketplaces/cursor-plugins`, commit `05b4917`).

**Skills and agents to add (not in Cross_Skills, or only as unchanged copies)**
- 19 pstack skills are not in Cross_Skills at all: how, figure-it-out, correct, swarm, reflect, recall, benchmark-checklist, statechart, create-formal-verification-skill, maintain-formal-verification-skill, show-me-your-work, teach, bro, ketchup, ketchup-video, unslop, technical-writing, no-comments, poteto-mode. They were reachable only through the now-deleted factory links or the plugin, so `/how`, `/reflect`, `/swarm` and the rest are "Unknown skill" today.
- `blast-radius` and `sharpen` sit unchanged in `skills/third-party/pstack/` (pstack wording, not adapted).
- `control-cli`, `control-ui`, `deslop` (`cursor-team-kit`, 109, 109 and 22 lines) are not in Cross_Skills.
- Agents `poteto-agent` and `comment-sicko` are not in Cross_Skills, and the README's Install section links only the cross agents.
- Size of the work: most new skills are one file of 7–126 lines. The exceptions are `reflect` (5 files, 248 lines), `statechart` (407 files, ~20k lines, mostly `scripts/test`, a TypeScript tool runner) and `poteto-mode` (43 files, 5,232 lines: 23 playbooks, `references/bugbot-triage.md`, `scripts/`).

**Cursor-only text to replace** (count of lines naming Cursor, `.mdc`, `generalPurpose`, `readonly`, `mcps/`, AskQuestion, grok models, Bugbot or `create-skill`)
- `poteto-mode` 114, `reflect` 15, `swarm` 2, `poteto-agent` 2, and 1 each in `how`, `recall`, `show-me-your-work`, `statechart`. The rest have none.
- `poteto-mode` runs Orchestrate, Autopilot-full, Multi-phase plan and Shipping work on Cursor cloud machines, and `swarm` does too (`playbooks/multi-phase-plan.md:71`, `playbooks/shipping.md:5`, `playbooks/orchestrate.md:10`).
- `poteto-mode`, `reflect` and `automate-me` name Cursor's built-in `create-skill`; `poteto-mode` and `reflect` name Bugbot; `recall`, `reflect`, `show-me-your-work` and `poteto-mode` read Cursor chat transcripts under `~/.cursor/projects/`.
- `skills/third-party/pstack/claude-code.md` already maps Cursor names to Claude Code (Task → Agent, `generalPurpose` → `general-purpose`, `readonly: true` → `Explore`, model slugs, `pstack-models.mdc` → `~/.claude/rules/pstack-models.md`), but only `arena` and `create-verification-skill` point to it, and it tells agents to call pstack skills as `/pstack:<name>` (which stops working once the plugin is uninstalled).

**Behaviors to restore in the 32 copied skills** (Demo F, `plan/plan-17/demos/06-behavior-audit.html`)
- 208 behaviors: 148 kept, 17 partial, 32 missing, 3 Cursor-only, 8 added.
- `why` (808 → 7 lines): 9 missing, 4 partial, among them the parallel investigators per evidence source, the confidence tiers, the synthesizer's citation spot-checks, and the Preserve / Change / Avoid / Risk list; its `references/` folder is gone.
- `architect` (191 → 9 lines): 8 missing, 5 partial, among them the usage-first sketch, multi-model design by default, 5 of the 8 red-flag checks, the rationale, and the implement-and-scrap loop.
- `arena`: 2 partial.
- Principles: 15 missing and 6 partial across attack-the-premise, boundary-discipline, explain-the-number, fix-root-causes, foundational-thinking, minimize-reader-load, model-the-domain, sequence-verifiable-units, test-behavior-not-implementation, type-system-discipline, build-the-lever, make-operations-idempotent, prove-it-works.
- `principle-explain-the-number` names `benchmark-checklist`, which does not exist in Cross_Skills yet.

**Records and credit**
- No adapted skill records the pstack commit it came from.
- `skills/third-party/pstack/THIRD_PARTY_LICENSE.md` holds pstack's MIT license but lists no skills; there is no credit for `cursor-team-kit` (MIT, © 2026 Cursor).
- 6 copied skills (`why`, `architect`, `tdd`, `interrogate`, `in-your-own-words`, `principle-separate-before-serializing-shared-state`) dropped `disable-model-invocation: true`; the other 26 copies still have it: 23 principles, which keep it, and `arena`, `create-verification-skill` and `maintain-verification-skill`, which lose it. New skills whose pstack text has it lose it too.
- ADR 0011 says an agent cannot call `/arena` because of that flag, which stops being true.

**Words**
- pstack text uses words `GLOSSARY.md` says to avoid, for example "artifact" (→ Evidence) in `figure-it-out` and `swarm`.

**Installation state**
- The pstack plugin is enabled (`"pstack@cursor-plugins": true` in `~/.claude/settings.json`), so `pstack:<name>` entries appear next to Cross_Skills skills with the same names (`why`, `architect`, `interrogate`, `arena`, `tdd`, the principles).
- `~/.claude/rules/pstack-models.md` already exists with the role lines the adapted skills read.

**Missing-tool behavior**
- `statechart`, `ketchup-video`, the two formal-verification skills, and (once adapted) `control-ui` and `control-cli` need outside tools; none of the pstack texts says to stop with an install command when the tool is missing, as Demo D requires. Whether each one already does is checked per skill.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How
- **In-place, minimal adaptation.** Keep pstack's text line for line and change only the lines that break an adaptation rule: Cursor names, words `GLOSSARY.md` says to avoid, and names of skills that will not exist. No full rewrites, and no leaving Cursor names for a runtime adapter to translate.
- **Plan 17 owns `architect`, `arena`, `interrogate`, `why` and `correct`.** Task 7.1 was taken out of plan 7 when plan 17 was approved (2026-12-06), and plan 7 now depends on plan 17.
- **Folders.** Every adapted skill goes in `skills/<name>/`, the `cursor-team-kit` ones included. `blast-radius` and `sharpen` move there from `skills/third-party/pstack/`.
- **Source records.** One credits table per source, `skills/third-party/pstack/ADAPTED.md` and `skills/third-party/cursor-team-kit/ADAPTED.md`, each next to that source's `THIRD_PARTY_LICENSE.md`. One row per adapted skill or agent: name, source path, version, commit.
- **Upstream.** The credits record the source's GitHub URL, so a later "which skills are behind?" check clones it instead of relying on the plugin cache.
- **`claude-code.md` stays** as the conversion table to follow when adapting or re-adapting a skill. Its `/pstack:<name>` rows change to the plain Cross_Skills names.
- **`statechart` is copied whole**, its `scripts/test` folder included. One code change: where `scripts/run.ts` runs `mise install` by itself, it stops and prints the install command instead, and the command covers `mise` too when `mise` is missing.
- **Bugbot** guidance becomes guidance for any automated PR reviewer, `poteto-mode/references/bugbot-triage.md` included.
- **Clauses naming a skill that is left out are removed**, not reworded around.
- **Restoring the 32 copies.** `why`, `architect` and the 13 principles with gaps in Demo F start again from pstack's text, with the minimal edits. `arena` and the 16 copies without gaps change only on lines that break a rule.
- **Model defaults.** Each skill names a Claude default for each role, used when `~/.claude/rules/pstack-models.md` or the role's line is missing: `opus` where pstack defaults to Opus, `sonnet` where it defaults to Grok. The file overrides them.
- **`control-ui`** uses the project's own harness first, then Chrome DevTools MCP, with Playwright MCP for accessibility snapshots.
- **`control-cli`** uses the project's own harness first, then tmux, then Python's built-in `pty`. When a task needs a rendered screen and tmux is missing, it stops and gives the tmux install command.
- **The plugin is uninstalled last**, after every other Check passes. Before that, the plugin paths in plan 16 and in `plan/plan-7/task-6.md` change to `skills/poteto-mode/playbooks/`.
- **Agent names.** `poteto-agent` and `comment-sicko` keep pstack's names, live in `agents/<name>/AGENT.md`, and are added to the README's Install steps.
- **ADR 0011** gets a note that `/arena` can now be started by an agent.
- **Model families.** Wherever an adapted skill asks for a model from another family (`arena`'s judge, Orchestrate's verifier), Opus, Sonnet and Haiku count as different families.
- **`arena`** gets back its pointer to `poteto-mode`'s Subagents section.
- **Docs.** Change only what this plan makes wrong: the README's folder list, Install steps and Status lines, and the pstack rows in `docs/skill-catalogue.md`. No new guide pages.
- **Method recorded** in ADR 0021 (`docs/adr/0021-pstack-skills-are-edited-in-place-not-translated-at-run-time.md`) and the glossary term `Adapted Skill`, both written during planning.
- **Non-negotiable · Pinned source.** Every pstack skill and agent is adapted from 0.15.36 (commit `05b4917`), even if a newer version is out. **Verify by:** the version and commit in every row of pstack's `ADAPTED.md`, and a diff against that commit.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [scope] The source to integrate is the pstack plugin (`~/.claude/plugins/marketplaces/cursor-plugins/pstack`), not `Pstack_Based_Software_Factory`.
- [scope] `Pstack_Based_Software_Factory` was moved to the Trash on 2026-12-03 at the user's request, and its 29 skill links in `~/.claude/skills` were removed.
- [scope] The user is planning many changes to the existing workflows and cross skills.
- [scope] pstack relies on Cursor things outside itself: the `cursor-team-kit` skills `control-cli`, `control-ui` and `deslop`, Cursor's built-in `create-skill`, Bugbot, Cursor chat transcripts, the Task tool, AskQuestion, `.mdc` rules and grok model defaults. The user asked that these not be ignored.
- [users] "Anyone" means anyone who clones Cross_Skills and runs the README's Install steps, in any project, with Claude Code and without pstack installed.
- [scope] When asked about the problem-solving moments that failed, the user had no real example. Scenarios S1–S3 (in `final verification`) were suggested by the agent and accepted by the user.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 17.1 | Credits and conversion table | `plan/plan-17/task-1.md` | `skills/third-party/pstack/ADAPTED.md`<br>`skills/third-party/pstack/claude-code.md`<br>`skills/third-party/cursor-team-kit/ADAPTED.md`<br>`skills/third-party/cursor-team-kit/THIRD_PARTY_LICENSE.md` |  | no |
| 17.2 | Restore the working skills | `plan/plan-17/task-2.md` | `skills/why/`<br>`skills/architect/`<br>`skills/arena/`<br>`skills/interrogate/`<br>`skills/tdd/`<br>`skills/in-your-own-words/`<br>`skills/create-verification-skill/`<br>`skills/maintain-verification-skill/` | 17.1 | yes |
| 17.3 | Restore the principles | `plan/plan-17/task-3.md` | `skills/principle-attack-the-premise/`<br>`skills/principle-boundary-discipline/`<br>`skills/principle-build-the-lever/`<br>`skills/principle-encode-lessons-in-structure/`<br>`skills/principle-exhaust-the-design-space/`<br>`skills/principle-experience-first/`<br>`skills/principle-explain-the-number/`<br>`skills/principle-fix-root-causes/`<br>`skills/principle-foundational-thinking/`<br>`skills/principle-guard-the-context-window/`<br>`skills/principle-laziness-protocol/`<br>`skills/principle-make-operations-idempotent/`<br>`skills/principle-migrate-callers-then-delete-legacy-apis/`<br>`skills/principle-minimize-reader-load/`<br>`skills/principle-model-the-domain/`<br>`skills/principle-never-block-on-the-human/`<br>`skills/principle-outcome-oriented-execution/`<br>`skills/principle-prove-it-works/`<br>`skills/principle-redesign-from-first-principles/`<br>`skills/principle-separate-before-serializing-shared-state/`<br>`skills/principle-sequence-verifiable-units/`<br>`skills/principle-subtract-before-you-add/`<br>`skills/principle-test-behavior-not-implementation/`<br>`skills/principle-type-system-discipline/` | 17.1 | yes |
| 17.4 | Understand code | `plan/plan-17/task-4.md` | `skills/how/`<br>`skills/teach/`<br>`skills/recall/`<br>`skills/blast-radius/`<br>`skills/benchmark-checklist/`<br>`skills/third-party/pstack/blast-radius/` | 17.1 | yes |
| 17.5 | Solve and improve | `plan/plan-17/task-5.md` | `skills/correct/`<br>`skills/figure-it-out/`<br>`skills/swarm/`<br>`skills/sharpen/`<br>`skills/reflect/`<br>`skills/show-me-your-work/`<br>`skills/third-party/pstack/sharpen/` | 17.1 | yes |
| 17.6 | Communicate and clean up | `plan/plan-17/task-6.md` | `skills/bro/`<br>`skills/ketchup/`<br>`skills/ketchup-video/`<br>`skills/unslop/`<br>`skills/technical-writing/`<br>`skills/no-comments/`<br>`skills/deslop/`<br>`agents/comment-sicko/` | 17.1 | yes |
| 17.7 | Formal checking | `plan/plan-17/task-7.md` | `skills/statechart/`<br>`skills/create-formal-verification-skill/`<br>`skills/maintain-formal-verification-skill/` | 17.1 | yes |
| 17.8 | Drive the real app | `plan/plan-17/task-8.md` | `skills/control-ui/`<br>`skills/control-cli/` | 17.1 | yes |
| 17.9 | poteto-mode | `plan/plan-17/task-9.md` | `skills/poteto-mode/`<br>`agents/poteto-agent/` | 17.2, 17.3, 17.4, 17.5, 17.6, 17.7, 17.8 | no |
| 17.10 | Switch over | `plan/plan-17/task-10.md` | `README.md`<br>`docs/skill-catalogue.md`<br>`docs/adr/0011-best-options-reads-arena-and-interrogate-and-proves-attacks-with-evidence.md`<br>`plan/plan-16.md`<br>`plan/plan-7/task-6.md` | 17.9 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
