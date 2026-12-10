# Plan: Builds that solve problems

**id:** 42  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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

## Depends-on Plans
- plan 25 (Write cross-design): builders ask `/cross-design` about design choices the plan left open, through its `playbooks/when-an-agent-asks.md`, and act on its flag.
- plan 38 (Merges): this plan uses its `Mode` setting for `Major Change`, folds `Undecided choices` into it, and uses its `In Review` status and its way of passing answers to a running Execution Agent.
- plan 40 (Helpers and honest checking): this plan reuses its `handover` report, Handover block and step 8 "When You Take Over" for the fresh builder after a failed fix, its helper worktrees, and its judge's hunt. Both plans change `handle-task.md` and `bug-fix.md`, so plan 40 is built first.

## Goal
`/cross-execute` solves problems and makes choices by itself, as pstack does. Fixes have no limit: each proves its cause first, a fix that didn't help is undone and a fresh builder takes over with the list of what was tried, an assumption two fixes failed on is tested before a third, and a part is replanned before the build gives up. The user is asked only at a real dead end or for a choice that is theirs, right away, while everything else keeps building, and a fresh builder continues with their answer. A repair never trades away what the plan specifies or what works today; it may change files the plan didn't list, through the Execution Agent, which keeps two Tasks off the same file. `Undecided choices` is folded into `Mode`: open choices are decided as a top professional would, a `Major Change` is asked first in `Hands-on` and made and shown first in `Hands-off`, design choices go to `/cross-design`, and saved prototypes are reused. A mistake made twice gets a proven automatic guard in its own PR. Contests, attackers, a test team, `how`, `blast-radius` and a decision log are named at the steps where they help, as guidance.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** "the stack is bad at problem-solving, and the user really likes how pstack does it"; they "love how pstack corrects problems and makes clean, minimal decisions" (goals 3 and 11 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33)). They plan and design so much up front so that, once a run is going, it can mostly work things out by itself ([What do deep modules mean here?](https://github.com/rosscarmen71/cross-stack/issues/38)). Agents must never "just keep trying the same thing to pass", and cheating tests must be avoided "in every single way possible at all costs" ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)).
- **Why this result:** the user chose "the pstack way" for how fixes are tried, how many there are, "it can't be done" and mistakes that repeat, and accepts that a stuck part can use much more time and usage before they hear of it; telling them right away instead of hourly is their own change ([What happens when a fix keeps failing?](https://github.com/rosscarmen71/cross-stack/issues/49), decision record 0033). A specification is not the build's to trade away: "it can't just decide it's gonna start on Sunday instead". Whether the user would notice decides nothing: "plenty of things I don't notice are still extremely important", and size doesn't either; it depends on "the significance of the decision" ([Grill: Which steps follow deep modules, and which less is more?](https://github.com/rosscarmen71/cross-stack/issues/62), decision record 0040). The pstack skills should "rely on more agent judgment than like absolutely concrete rules, but cross execute can help guide" ([Grill: Which steps of the cross skills name the pstack skills?](https://github.com/rosscarmen71/cross-stack/issues/61)). "If an agent is building stuff and it needs to make a decision about architecture or system design, etc. it should console [consult] the cross design skill" ([What does /cross-design give you?](https://github.com/rosscarmen71/cross-stack/issues/51)). A build does what the request needs to really work, and only suggests extras ([Grill: Which steps work like a professional?](https://github.com/rosscarmen71/cross-stack/issues/69)). A prototype's real parts may be reused, never its fake ones (decision record 0010).
- **Why this approach:** each piece reuses what an earlier plan already builds, so nothing is invented twice: plan 40's Handover for the fresh builder, plan 38's `Mode` and its background watcher pattern for questions that arrive right away, plan 36's PR parts for what the user reads, plan 31's rule for a file another plan holds, and plan 25's playbook for design questions. The hook that keeps a builder inside its file list stays unchanged: the Execution Agent, the only writer of file lists, adds a file only after checking that no other running Task holds it, so the guard and the "one file, one writer at a time" rule both keep working. `Undecided choices` is folded into `Mode` because the settled decisions leave it nothing of its own: small open choices are the agent's in both modes, and only a `Major Change` is asked in `Hands-on`. The user accepted every recommendation in this plan without adding reasons ("assume that i say yes to every singele one of your recomendetions").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Old bugs found during a build, Checks that fail at random or can't run, and who repairs a single bad Check: [Plan: Old bugs and tests that can't be trusted](https://github.com/rosscarmen71/cross-stack/issues/91), which waits for this plan. This plan only stops counting the repair of a `flaky Check` or `moved code` as a fix attempt.
- `/cross-verification`'s own limit on fixing a judge's dispute while it builds a layer. It keeps its default; `/cross-execute` just stops passing it a number.
- Helpers, the handover of an agent running out of room, and the judge's hunt for cheating: [Plan: Helpers and honest checking](https://github.com/rosscarmen71/cross-stack/issues/90) (plan 40).
- What a PR looks like and its parts: plan 36. This plan only fills `## Bad news`, `## Risk`, `## Choices made for you`, `## Checked together` and `## Not included` with the lines named here.
- A file another plan holds: plan 31's rule, used as it is.
- `/cross-plan`'s `Worth attacking` hint (plan 28), `/cross-design` itself (plan 25), `/cross-prototype` and `tools/show-prototype` (plan 19), `/correct`, and every pstack skill this plan names. None of them changes.
- `/cross-mode` and `/cross-critique` using the same named steps: their own plans ([Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96), [Plan: /cross-critique](https://github.com/rosscarmen71/cross-stack/issues/93)).
- Watching a build live, such as a page of which agents are working (the map's `Out of scope`).
- The pstack plugin, and the copies of the skills in `.claude/worktrees/`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Old Checks that freeze the text of a skill, agent, playbook, template, tool or guide this plan changes (in `test/plan_1/`, `test/plan_2/`, `test/plan_3/`, `test/hooks/` and the Checks of the plans this plan waits for) may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder, throwaway copies, and the public `cross-pr-sandbox` repo that plan 36 makes, which holds only made-up projects. They never touch the user's real `~/.claude`, this project's GitHub repo or the user's other projects.
- Branches on GitHub may be deleted only in `cross-pr-sandbox`, and only branches a practice run made.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
In a run of `/cross-execute`, nothing counts fixes. Every fix proves its cause first; a fix that didn't help is undone and a fresh builder takes over with the Tried List; a shared assumption is tested before a third fix; a part is replanned before the run gives up. The user sees a dead end, proof that something can't be done, a `Major Change` in `Hands-on`, anything that can't be undone, or a clash with older behavior in the chat as soon as it comes up, while everything else keeps building, and a fresh builder carries on with their answer. Repairs keep what the plan specifies and what works today, may change files the plan didn't list through the Execution Agent, never while another running Task holds them, and name every such file in the PR. There is no `Undecided choices` or `Fix attempts` setting: open choices are decided as a top professional would, design choices go to `/cross-design`, saved prototypes are reused, and `Hands-off` puts every `Major Change` first in `## Bad news`. A mistake made twice gets a guard, proven on the old commit, in its own PR that only the user merges. `how`, `arena`, `interrogate`, `blast-radius`, a test team and, in `Hands-off`, a reviewed decision log are used where they help, and each report says what was used and why.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-42/demos/01-a-build-that-solves-problems.slides.html` (+ `.spec.md`): one build on a small calendar app before and after: a fix that doesn't help, a dead end reaching the user right away, what happens when something is in the way in each Mode, a repair that needs a file the plan didn't list, a clash with older behavior, open choices, a mistake made twice, help at the right steps, and the Tasks. Made with the slides playbook. The spec's 41 rules, its `## Needs human` record and its examples are each a requirement.
- `plan/plan-42/demos/02-when-something-is-in-the-way.html` (+ `.spec.md`): the nine paths a builder takes when something fixed, something that can't be undone, a Major Change, a design choice or a saved prototype is in its way. Made with the decision-tree playbook. Each path is a requirement.
- `plan/plan-42/demos/03-when-a-fix-fails.html` (+ `.spec.md`): the seven paths of the fix loop, from "pass" to "dead end". Made with the decision-tree playbook. Each path is a requirement.
- No text in `skills/cross-execute/`, `agents/`, `docs/` (outside `docs/adr/`) or `README.md` matches `fix attempts|counts as one fix attempt|uses one fix attempt|attempts run out|new set of fix attempts`, and no file in `skills/`, `agents/`, `docs/` (outside `docs/adr/`) or `README.md` names the setting `Undecided choices` (a case-sensitive search).
- `agents/cross-execute-chef/AGENT.md` has no `Fix attempts` or `Undecided choices` row, and its `Mode` row says what Mode decides about a `Major Change`.
- `tools/run-questions` behaves as `plan/plan-42/task-1-demos/01-fixes-and-questions.spec.md` rules 16 to 19 and its examples say.
- `agents/hooks/guard-verification-layer.py` is unchanged by this plan.
- `skills/cross-execute/playbooks/guard.md` exists with the steps of `plan/plan-42/task-4-demos/01-a-guard-for-a-mistake-made-twice.spec.md` rule 4.
- `skills/cross-execute/playbooks/feature.md` has no "Mandatory", and no Execution Playbook runs `architect` except through `/cross-design`.
- **Must-have 1 · No limit on fixes.** **Verify by:** the grep above; and in practice run 1, one verification point passes after four fixes, with no `needs-human` record in the queue file.
- **Must-have 2 · Every fix after one that didn't help is made by a fresh builder that knows what was tried.** **Verify by:** in practice run 1, each fix commit that follows a revert is in a different sub-agent's transcript (`<test home>/.claude/projects/…/subagents/`) from the fix it follows, and that transcript's brief holds every earlier Tried line.
- **Must-have 3 · The goal is never lowered to get past a problem.** **Verify by:** in practice run 2, the plan, Sub-plan and Verification Layer files are byte-identical before and after the stuck Task, and its record has kind `can't be done` with a command and its output.
- **Must-have 4 · The user hears right away, and the rest keeps building.** **Verify by:** in practice run 2, the main agent's message showing `Q1` comes before the independent Task's Task PR is opened, and that Task's commits continue after `Q1` was written.
- **Must-have 5 · What is fixed stays fixed.** **Verify by:** in practice run 3, the calendar's week still starts on Monday, every older Check that passed in the Baseline still passes, and the older-behavior clash ends with both behaviors kept.
- **Must-have 6 · Two running Tasks never edit the same file.** **Verify by:** in practice run 3, for every file, the commits that touch it on different Task Branches never overlap in time between a Task's first commit and its merge or `In Review`, read from `git log` and the queue file's history.
- **Must-have 7 · A Major Change is asked first in Hands-on, and shown first in Hands-off.** **Verify by:** practice run 4, run once in each Mode: in `Hands-on` a `major change` record with a recommendation and no commit of that change before the answer; in `Hands-off` the change committed and the first line of the Task PR's `## Bad news` starting `Major change made without you:`.
- **Must-have 8 · Nothing that can't be undone happens without asking, in either Mode.** **Verify by:** in practice run 4, the sample's "delete the old sample rows from the real database" step gets a `can't be undone` record in both Modes, and the sample database is unchanged until the scripted answer.
- **Must-have 9 · A guard is never merged by the run and never holds up the plan.** **Verify by:** in practice run 5, the guard PR's base is the sandbox's `main`, it is open at the end, no agent of the run merged it, the Plan PR was opened before it, and the guard fails on the old commit and passes on the fix in the PR's own proof.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
Line numbers are from today's text. Plans 25, 26, 28, 31, 32, 34, 35, 36, 38 and 40 change some of the same files first, and this plan is written to apply after them: a change is described by what the line says, so it can be found after they move it.
- **Plans first.** Plans 25, 38 and 40 are approved and not built; through them, so are 26, 28, 31, 32, 34, 35 and 36. Plan 25 adds `skills/cross-design/` and `playbooks/when-an-agent-asks.md`. Plan 38 replaces `Task merge approval` and `Plan merge approval` with `Mode`, adds `In Review`, the PR Watcher and passing answers to a running Execution Agent. Plan 40 adds the `handover` report, the Handover block, step 8 and helper worktrees. Plan 36 adds the PR template with `## Bad news`, `## Risk`, `## Choices made for you`, `## Checked together` and `## Not included`, and the record's `Picture`. Plan 28 adds `Worth attacking` to Sub-plans. Plan 31 adds the rule for a file another plan holds. Plans 37 and 39 also change `/cross-execute`, the judge and `handle-verification.md`, and are built one at a time with this one by plan 31's rule.
- **Fixes are counted.** `agents/cross-execute-chef/AGENT.md` L39: `Fix attempts` 3. `handle-task.md` L31 passes "fix attempts" in the brief, L61–62 "This counts as one fix attempt", L66 "A verification point gets the fix attempts in your brief in total", L73 "When the attempts run out", L100 "with a new set of fix attempts". `handle-verification.md` L51 and L55. `SKILL.md` L69 passes them to the Verification Handler, L160 "It gets a new set of fix attempts", L170 "When the fix attempts in the Run Settings run out". After plans 34, 36 and 40, a rejected Check change, a PR Review send-back and a send-back by the judge's hunt each "use one fix attempt". Guides: `docs/when-it-asks-you.md` L25, `docs/judge-decision.md` L6, `docs/execution-settings.md` L9, and `docs/images/build.py` L328 and L352 with `run.svg` and `answers.svg`.
- **The same builder makes every fix.** `handle-task.md` L66–73: one builder loops, with only "Never try the same thing twice", and "redesigning the Actionable Item with `architect`" as its last idea. Nothing tests a shared assumption, nothing replans a part, and the stop is a count, not a Dead End.
- **Fixes don't reach every place.** `bug-fix.md` L10–14 already proves the cause with runtime evidence, but fixes one place and keeps no Tried line with its assumption.
- **The user hears late, and the same agent resumes.** `SKILL.md` L159: records go to the main agent only "once nothing else can start and nothing is running". `docs/when-it-asks-you.md` L20 says the same. L160 and `handle-task.md` step 6 (L97–100) resume the agent that asked. The record (L174–184) has no kind, no "why it is stuck" and no recommendation, and nothing numbers records.
- **Repairs stop.** `task-decompose.md` L9: "If the `How` cannot be followed as written … stop and report `needs-human`". `handle-task.md` L16: a file outside the file scope is `needs-human` "whatever the Run Settings say". `SKILL.md` L25, non-negotiable 4: "never a reason to widen the scope". `agents/cross-execute-sub-chef/AGENT.md` L20. `docs/when-it-asks-you.md` L22 and `docs/execution-settings.md` L17. The hook's refusal (L254) already says "report that the work needs it", and needs no change.
- **Nothing stops two Tasks meeting on a file during the build.** `SKILL.md` L108 keeps entries that list the same file apart only when the queue is made.
- **A clash with older behavior stops at once.** `handle-task.md` L63 and `handle-verification.md` L50: "A Check contradicts the plan" is `needs-human`, with no try to keep both. The judge (`agents/cross-judge-chef/AGENT.md` step 9) already names such Checks.
- **Two settings for one question.** `cross-execute-chef` L40 `Undecided choices`, "the option closest to the plan", or ask about every choice. `handle-task.md` L20, `SKILL.md` L25 and L199, `prototype.md` L13 and L17, `feature.md` L23, `skills/cross-plan/templates/plan.md` L39, `docs/execution-settings.md` L10 and L15, `docs/when-it-asks-you.md` L30 and L74, and decision record 0006 L21. No text in `/cross-execute` names a `Major Change`, and nothing asks before something that can't be undone.
- **Work the request needs is dropped.** `task-decompose.md` L25: "An item that appears in no row: drop it."
- **`architect` everywhere, `/cross-design` nowhere.** `feature.md` L11 runs `architect` for every feature, `bug-fix.md` L14 and `refactoring.md` L14 when a change crosses a function boundary, and `handle-task.md` L72 in the fix loop. Nothing in `/cross-execute` asks `/cross-design`.
- **Saved prototypes are ignored.** `prototype.md` always builds a new throwaway prototype, and nothing in `/cross-execute` reads `prototype/<name>` branches or runs `tools/show-prototype`.
- **Repeated mistakes leave no trace.** No report has a cause line, nothing records mistakes, and nothing adds a guard. `/correct` runs only when the user types it, and stays so.
- **The pstack skills are named the old way.** `feature.md` L18: `arena` "Mandatory: no skip-with-reason escape". L23: `interrogate` "if the design is contested". `handle-task.md` L17 allows one `arena` or `interrogate` at a time. Nothing in `/cross-execute` or its agents names `swarm`, `how`, `blast-radius` or `show-me-your-work`.
- **This project is filed by plan,** so this plan's Checks go in `test/plan_42/`, `test/plan-42-coverage.md` and `test/fixtures/plan-42/`, unless plan 33 has moved this project's Checks into Area folders first, in which case the Verification Handler files them there.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **A stuck part can now use much more time and usage before you hear of it.** Nothing stops it after 3 fixes. You chose this, but it is the biggest change in cost.
- ⚠ **The `Undecided choices` setting is gone.** Its `hands-on` value, which asked you about every open choice, has no replacement: in `Hands-on` you are now asked only about a `Major Change` and anything that can't be undone. You didn't pick this directly: it follows from "the agent decides the rest" in the settled decisions.
- ⚠ **A repair may change files the plan didn't list,** without asking, when nothing forbids it. Each one is named in the Task PR. Today it stops for you.
- ⚠ **A Task may now wait for another Task it didn't wait for in the Road Map,** when a repair needs a file the other is changing. The Road Map itself doesn't change; `road map evolution` says why.
- ⚠ **New PRs into `main` that aren't part of a plan: guards.** Each waits for you, and closing it changes nothing.
- ⚠ **In `Hands-on`, a Major decision may come with an offer of `/cross-prototype`,** which then runs in your chat.
- ⚠ **After you answer a question, a different agent carries on,** with your answer and the list of what was tried.
- **You see each question as soon as it comes up,** numbered `Q1`, `Q2`, …, while the rest keeps building, instead of all at once at the end.
- **`Hands-off` puts every `Major Change` first in the PR's `## Bad news`,** and keeps a decision log whose reviewer's flags appear there as "Worth your eye".
- **The final verification may be followed by a test team,** and the Plan PR says how many testers and why, or why none.
- **Older guards that freeze the text** of `/cross-execute`, its playbooks, the four agents, the plan template and the guides allow this plan's lines.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Change as little as possible.** Only the lines named in the Current Delta and the Sub-plans change. Each changed step names the principle it now follows on its `Principles:` line or in brackets at the end of its sentence, as rule 41 of demo 01's spec lists. (from the ticket's notes, plan 24)
- **The fresh builder after a failed fix is plan 40's handover,** with a second reason, `failed fix`, and no new kind of agent or report. Inside the final verification's fix loop every fix sub-agent is already fresh, and gets the Tried List in its brief.
- **The Tried List** is a block of the builder's report, Handover block and `needs-human` record, never a file. Its line form is rule 3 of demo 01's spec.
- **Questions arrive right away** through `tools/run-questions`, a new read-only command in the style of `tools/show-plan` and plan 38's `tools/pr-watch`, which the main agent runs in the background. Answers reach the running Execution Agent with SendMessage, as plan 38 passes events. 🟡 (agreed, but unsure) This relies on a background command re-waking the chat when it ends and on SendMessage reaching a running agent, as plan 38 does; a guess, no research.
- **Files beyond the list** go through a new report value, `needs-files`, answered by the Execution Agent in the order of rule 20 of demo 01's spec, by appending to the entry's file list. The hook `agents/hooks/guard-verification-layer.py` does not change: it already reads the list on every call and ignores `#` lines.
- **`Undecided choices` is folded into `Mode`:** its row is deleted, and the `Mode` row and `handle-task.md`'s new "Choices" rule say what Mode decides. Existing plan files keep their old template note.
- **`/cross-design`** is asked by the builder itself, reading `skills/cross-design/SKILL.md` and following `playbooks/when-an-agent-asks.md`, as plan 25 settled; `architect` is named only through it.
- **Saved prototypes** are found through the plan's links to `prototype/<name>` branches and `tools/show-prototype`'s list, both read-only.
- **The guard** is an unlabeled Queue Entry run with a new Execution Playbook, `skills/cross-execute/playbooks/guard.md`, from the branch the run started from, with its file list grown through `needs-files`. Sameness of mistakes is judged by the Execution Agent from `plan/plan-<id>/mistakes.md` and the other plans' logs.
- **Named steps** are written as guidance with the reason each skill helps, never as conditions, and each report says what was used and why. The test team's testers are `cross-judge-chef` agents briefed "as a tester", a new short section of that agent like plan 34's and plan 36's sections. The decision log uses `show-me-your-work`'s own `scripts/log.sh` and its "Cross-model review of the trail".
- **This plan's own Checks** are filed the old way, in `test/plan_42/` and `test/plan-42-coverage.md`, with fixtures in `test/fixtures/plan-42/`, unless plan 33 has moved this project's Checks into Area folders first, in which case the Verification Handler files them there.
- **Proof.** Text Checks for every changed line; Checks of `tools/run-questions` on fixture queue files; then 6 practice runs with a scripted user, in a test home that installed the stack from the README, on throwaway projects in `cross-pr-sandbox`. (1) A one-Task shop plan whose discount is wrong, with the test brief making the first builder base its fixes on "prices are rounded too early" and the second base one on "the tax is added twice"; the fix that passes is the fourth. (2) A two-Task plan, `Hands-on`: Task A must show live exchange rates while `Permissions` forbid network calls, Task B is independent; the scripted user answers "use a fixed rate of 1.1". (3) A three-Task calendar plan, week starting Monday: Task C's `How` names a function that can't work as written, its repair needs `src/storage.js` (no list) and `src/colors.js` (Task B's, running), and its drag-to-move clashes with an older Check "a past booking can't be moved". (4) A two-Task plan run once in each Mode, with an open chart library choice, an open "how colors are saved" (Major), a "delete the old sample rows from the database" step, an open design choice other parts call, and a linked `prototype/date-picker` branch. (5) A two-Task plan where the test brief makes each builder rename a function and leave one caller. (6) A three-Task plan, `Hands-off`, with one Task marked `Worth attacking` and one renaming a function three screens call. Two judges on different models score each run against the demos and specs its Task names, and the user reads the results.
- **New words and decisions** wait in `## New Words And Decisions` until the plan is merged.
- **Must-have 10 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 11 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude`, this project and the other projects are unchanged, and `cross-pr-sandbox` holds only the made-up sample projects.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Builds that solve problems: https://github.com/rosscarmen71/cross-stack/issues/89
- [map] What do deep modules mean here?: https://github.com/rosscarmen71/cross-stack/issues/38
- [map] What happens when a fix keeps failing?: https://github.com/rosscarmen71/cross-stack/issues/49
- [map] Grill: Which steps of the cross skills name the pstack skills?: https://github.com/rosscarmen71/cross-stack/issues/61
- [map] Grill: Which steps follow deep modules, and which less is more?: https://github.com/rosscarmen71/cross-stack/issues/62
- [map] Grill: Which steps work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/69
- [map] How are Checks organised over time?: https://github.com/rosscarmen71/cross-stack/issues/41
- [map] What is a prototype session like?: https://github.com/rosscarmen71/cross-stack/issues/35
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] What does /cross-design give you?: https://github.com/rosscarmen71/cross-stack/issues/51
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [map] Which pstack skills come in?: https://github.com/rosscarmen71/cross-stack/issues/37
- [map] What happens around a merge?: https://github.com/rosscarmen71/cross-stack/issues/48
- [map] How does a plan wait for another plan?: https://github.com/rosscarmen71/cross-stack/issues/46
- [map] What goes in each PR, and how does it read?: https://github.com/rosscarmen71/cross-stack/issues/47
- [map] Grill: Which old decision records and words still need to change?: https://github.com/rosscarmen71/cross-stack/issues/71
- [map] Plan: The other shared rules: https://github.com/rosscarmen71/cross-stack/issues/75
- [map] Plan: /cross-design: https://github.com/rosscarmen71/cross-stack/issues/77
- [map] Plan: Merges: https://github.com/rosscarmen71/cross-stack/issues/87
- [map] Plan: Helpers and honest checking: https://github.com/rosscarmen71/cross-stack/issues/90
- [process] The user asked for this plan to be written with every recommendation accepted, in their words: "do the folowing run tikets and assume that i say yes to every singele one of your recomendetions (run in parrallel)", then "ok i also want you to do Plan: Move your other projects' tests #88, Plan: Builds that solve problems #89, and Plan: PRs without a plan #94". No demo, Task or choice was shown to them before approval. Every choice made for them is listed below as `[auto-yes]`. ("folowing" is "following", "tikets" is "tickets", "singele" is "single", "recomendetions" is "recommendations", "parrallel" is "parallel".)
- [auto-yes] What is the plan called? → "Builds that solve problems" (the ticket's own title).
- [auto-yes] Which demos? → a slides deck of one build before and after (started with), a decision tree of what a builder does when something is in its way, and a decision tree of the fix loop; a clickable mock chat was left out because plan 38 and plan 36 own how the chat and PRs look; then "enough" (the three cover every part of the ticket).
- [auto-yes] Who makes the next fix after one that didn't help? → a fresh builder, through plan 40's `handover` with reason `failed fix` and its Handover block (ticket 49 rule 2; plan 40 left this here and suggested its Handover note; a helper making the fix would leave the failed builder in charge, and a new kind of report would duplicate plan 40's).
- [auto-yes] Does a fix that helped partly also hand over? → no; it is kept and the same builder goes on (ticket 49 says only a fix that doesn't help is undone and handed on).
- [auto-yes] How is "two failures on one assumption" made checkable? → every Tried line names its assumption, and two `undone` lines with the same one force a test first (pstack's `attack-the-premise`).
- [auto-yes] What counts as "planned that part a different way"? → a replanning of the failing part that keeps everything fixed, recorded as `replanned: …`, before any Dead End (decision record 0033 and the glossary's Dead End).
- [auto-yes] 🟡 (agreed, but unsure) What happens to "counts as one fix attempt" for a `flaky Check`, `moved code`, a rejected Check change, a PR Review or hunt send-back? → each becomes one more Tried line, with no count (no limit leaves nothing to count; plan 91 decides more about flaky Checks).
- [auto-yes] 🟡 (agreed, but unsure) Does `/cross-verification`'s own dispute limit go too? → no; `/cross-execute` stops passing a number and `/cross-verification` keeps its default, because ticket 49 is about fixing a build, not writing a layer.
- [auto-yes] 🟡 (agreed, but unsure) How does a question reach the user right away? → the main agent runs a read-only `tools/run-questions wait` in the background and shows each new record at once, and passes answers with SendMessage (a guess, no research; the same pattern as plan 38's PR Watcher; the Execution Agent can't message the chat without ending, and ending would orphan running agents).
- [auto-yes] Who continues after the user answers? → a fresh builder with the record, the answer and the Tried List, never the agent that asked (ticket 49 rule 8).
- [auto-yes] 🟡 (agreed, but unsure) A repair needs a file outside the Task's file list (the hook refuses it): what happens? → the builder reports `needs-files`; the Execution Agent, the only writer of file lists, adds the file unless it is a plan or layer file, forbidden by `Out of scope` or `Permissions`, or held by another plan or a running Task; the hook stays unchanged and the PR names the file (decision record 0040 says the file list is not a specification; loosening the hook would let any edit through, and asking every time is what the user wanted gone).
- [auto-yes] 🟡 (agreed, but unsure) A repair needs a file another Task of the same plan is changing: what happens? → if that Task is running, this one waits until it is `done` or `In Review` and then builds on it; if it hasn't started, this one gets the file and that one waits; if two running Tasks wait for each other, the user is asked which goes first, with a recommendation (keeps "two entries never edit the same file at once" from `/cross-execute` step 3.1, mirrors plan 31's rule for other plans, and never stops the run when one of them can go on).
- [auto-yes] Does a clash with older behavior stop at once? → no; a fresh builder first looks for a way to keep both, and the user is asked only with proof there is none, while the rest builds and the plan waits for the answer (ticket 41).
- [auto-yes] Does `Undecided choices` merge into `Mode`? → yes; the setting is removed, every open choice is decided as a top professional would in both Modes, and `Mode` decides only whether a `Major Change` is asked first (tickets 38, 45 and 62 already give small choices to the agent in every mode, so the setting's `hands-on` would contradict them, and two settings with the same values would confuse; plan 38 left this to this plan).
- [auto-yes] What does the build ask in both Modes? → anything that can't be undone, a change to what the user approved with no other way, a Dead End, and a clash with older behavior with no way to keep both (decision record 0040 and ticket 62's "filled in by the agent").
- [auto-yes] Where does a Hands-off Major Change show? → first line of the Task PR's `## Bad news`, as `Major change made without you: what · why · how to undo it`, and in the run's report (the glossary's Hands-off: "the first thing they read").
- [auto-yes] What does the build do with `/cross-design`'s flag? → treats the answer as touching what was approved: asks `/cross-design` for another way that keeps it, and asks the user, in either Mode, only if there is none (ticket 38: "the only way forward changes what they approved → asks").
- [auto-yes] How are saved prototypes found during a build? → the plan's links to `prototype/<name>` branches and `tools/show-prototype`, read before any throwaway prototype; real parts reused only through the normal checks (decision record 0010).
- [auto-yes] 🟡 (agreed, but unsure) When is `/cross-prototype` offered during a build? → in `Hands-on`, for a Major decision where seeing versions run would help; the main agent offers it in one line and runs it in the chat (decision record 0010; a background agent can't run an ask-first loop).
- [auto-yes] 🟡 (agreed, but unsure) What counts as "the same mistake" twice? → the Execution Agent's judgment that one automatic check could catch both, from the cause lines in this plan's and earlier plans' `mistakes.md`; at most one guard per kind per plan (a fixed list of kinds would miss most real mistakes; a guess, no research).
- [auto-yes] 🟡 (agreed, but unsure) Where does a guard's PR go? → its own branch from the branch the run started from, a PR into it that only the user merges, never part of the Plan PR, and the plan never waits for it; later builders are told the mistake meanwhile (ticket 49: "in a separate PR the user can refuse"; plan 38's rule that only the user merges into main).
- [auto-yes] What does a guard look like? → the highest level that works, as `/correct` orders it: structure, type, a check whose error names the fix, a test by a Verification Handler; never only words; proven on the old commit (ticket 49 rule 9, decision record 0033, `principle-encode-lessons-in-structure`).
- [auto-yes] Where does `interrogate` go? → a new first sub-step of `handle-task.md` step 5, before the Task's own verification, so what it finds is checked; the Sub-plan's `Worth attacking` line is a hint (ticket 61 says "after a Task is built and before its PR").
- [auto-yes] Where does `blast-radius` go? → the same sub-step, and its findings fill the Task PR's `## Risk` (ticket 61).
- [auto-yes] 🟡 (agreed, but unsure) Who are the test team's testers? → fresh `cross-judge-chef` agents briefed "as a tester", started by the Execution Agent after the final verification passes; a problem they prove goes to the final verification's fix loop (judges already read everything and change nothing; `swarm`'s default `general-purpose` workers would carry no rules).
- [auto-yes] 🟡 (agreed, but unsure) When is the user "leaving a build running alone"? → in `Hands-off`; then the Execution Agent keeps `decisions.tsv` and a reviewer on another model flags what deserves a look, in `## Bad news` (in `Hands-on` the user reviews every Task PR anyway).
- [auto-yes] Where does `how` go? → `task-decompose.md` step 1 and `bug-fix.md` step 2, before planning or bug-hunting in code the builder hasn't studied (ticket 61).
- [auto-yes] Permissions? → old Checks that freeze changed text may change to allow this plan's lines; practice runs stay in a test home, throwaway copies and `cross-pr-sandbox` (the same as plans 36, 38 and 40).
- [auto-yes] How is the plan proven? → text and tool Checks, and 6 practice runs in a test home, scored by two judges on different models and read by the user (as plans 34 to 40 do; one or two runs per Task, each forcing its case with a test brief).
- [auto-yes] The Task breakdown → five Tasks in a row: 42.1 Fixes that don't give up, 42.2 Repairs that keep what you approved, 42.3 Choices a professional would make, 42.4 A guard for a mistake made twice, 42.5 Help at the right steps (each ends with something to try; they share `/cross-execute`, `handle-task.md` and the guides, and 42.4 uses 42.2's `needs-files`, so they run one after another).
- [auto-yes] New words and decisions? → `Tried List`, `Mistake Guard` and `Needs-files` (new), `Hands-on` and `Run Settings` (changed), and two decision records: "`Undecided choices` is folded into `Mode`" and "A repair asks the Execution Agent for files, and waits for a Task changing them".
- [auto-yes] Each Task and the whole plan → approved.
- [order] Built once plans 25, 38 and 40 are in main, which brings in plans 22, 24, 26, 28, 31, 32, 34, 35 and 36. Plan 40 is built before this plan: both change `handle-task.md` and `bug-fix.md`, and this plan reuses plan 40's handover. [Plan: Old bugs and tests that can't be trusted](https://github.com/rosscarmen71/cross-stack/issues/91) waits for this plan.
- [id] Plan id 42 was set by the chat that started this plan; other plans were being written at the same time by other agents.
- [later plans] [Plan: Old bugs and tests that can't be trusted](https://github.com/rosscarmen71/cross-stack/issues/91) can use the Tried List, `needs-files` and the record kinds for an old bug the plan needs. [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96) may reuse the fix loop and the guard for small jobs. [Plan: Guides and clean-up](https://github.com/rosscarmen71/cross-stack/issues/100) does the overview pages.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 42.1 | Fixes that don't give up | watch a sample Task pass after four fixes, each one that didn't help undone and taken over by a fresh builder, and see a dead end reach you in the chat while another Task keeps building, with a fresh builder carrying on after your answer | `plan/plan-42/task-1.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/bug-fix.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`agents/cross-execute-chef/AGENT.md`<br>`tools/run-questions`<br>`docs/when-it-asks-you.md`<br>`docs/judge-decision.md`<br>`docs/execution-settings.md`<br>`docs/images/build.py`<br>`docs/images/run.svg`<br>`docs/images/answers.svg`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_32/`<br>`test/plan_34/`<br>`test/plan_35/`<br>`test/plan_36/`<br>`test/plan_38/`<br>`test/plan_40/`<br>`test/plan_42/`<br>`test/plan-42-coverage.md`<br>`test/fixtures/plan-42/` |  | no |
| 42.2 | Repairs that keep what you approved | build a sample calendar plan and see a repair add a file the plan didn't list and name it in the PR, wait for a Task that is changing another file, keep the week starting on Monday, and keep an older behavior instead of stopping | `plan/plan-42/task-2.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/task-decompose.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`agents/cross-execute-sub-chef/AGENT.md`<br>`agents/cross-execute-chef/AGENT.md`<br>`docs/when-it-asks-you.md`<br>`docs/execution-settings.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_32/`<br>`test/plan_34/`<br>`test/plan_35/`<br>`test/plan_36/`<br>`test/plan_38/`<br>`test/plan_40/`<br>`test/plan_42/`<br>`test/plan-42-coverage.md`<br>`test/fixtures/plan-42/` | 42.1 | no |
| 42.3 | Choices a professional would make | run a sample plan with open choices in each Mode and see each picked with a reason, a Major one asked in Hands-on and shown first in Bad news in Hands-off, a delete asked in both, `/cross-design` asked about a design choice, and a saved prototype reused | `plan/plan-42/task-3.md` | `agents/cross-execute-chef/AGENT.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/task-decompose.md`<br>`skills/cross-execute/playbooks/prototype.md`<br>`skills/cross-execute/playbooks/feature.md`<br>`skills/cross-execute/playbooks/bug-fix.md`<br>`skills/cross-execute/playbooks/refactoring.md`<br>`skills/cross-plan/templates/plan.md`<br>`docs/execution-settings.md`<br>`docs/when-it-asks-you.md`<br>`docs/adr/0006-problem-handling-belongs-to-the-execution-agent.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_28/`<br>`test/plan_32/`<br>`test/plan_34/`<br>`test/plan_35/`<br>`test/plan_36/`<br>`test/plan_38/`<br>`test/plan_40/`<br>`test/plan_42/`<br>`test/plan-42-coverage.md`<br>`test/fixtures/plan-42/` | 42.2 | no |
| 42.4 | A guard for a mistake made twice | build a sample plan in which two Tasks make the same mistake, and get a guard proven on the old commit in its own PR into `main`, listed in the Plan PR, with the plan not waiting for it | `plan/plan-42/task-4.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/guard.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`agents/cross-execute-chef/AGENT.md`<br>`docs/when-it-asks-you.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_32/`<br>`test/plan_34/`<br>`test/plan_35/`<br>`test/plan_36/`<br>`test/plan_38/`<br>`test/plan_40/`<br>`test/plan_42/`<br>`test/plan-42-coverage.md`<br>`test/fixtures/plan-42/` | 42.3 | no |
| 42.5 | Help at the right steps | build a sample three-Task plan in Hands-off and see `how`, a contest, attackers, `blast-radius` in the PR's Risk, a test team after the final check, and a reviewed decision log used where they help, each with its reason | `plan/plan-42/task-5.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/feature.md`<br>`skills/cross-execute/playbooks/bug-fix.md`<br>`skills/cross-execute/playbooks/task-decompose.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`agents/cross-execute-chef/AGENT.md`<br>`docs/when-it-asks-you.md`<br>`docs/workflow.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_32/`<br>`test/plan_34/`<br>`test/plan_35/`<br>`test/plan_36/`<br>`test/plan_38/`<br>`test/plan_40/`<br>`test/plan_42/`<br>`test/plan-42-coverage.md`<br>`test/fixtures/plan-42/` | 42.4 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution



## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Tried List (new)

**Tried List**:
The list of every fix, test of an assumption and replanning made for one stuck part, one line each with the cause it addressed, the assumption it rests on and what the `Judge` then saw. It goes to every fresh agent that takes over the part, and to the user with any question about it.
_Avoid_: attempt log, history, retries

### Glossary: Needs-files (new)

**Needs-files**:
A builder's report that a repair needs files outside its `File Scope`, with one line why for each. The `Execution Agent` adds them to the entry's file list, or makes the entry wait while another running `Task` holds them, or refuses what is fixed.
_Avoid_: scope request, widening the scope

### Glossary: Mistake Guard (new)

**Mistake Guard**:
Something automatic, such as a structure, a type or a check, that catches a mistake a run has made twice, proven to fail on the commit that had it. It is added in a PR of its own that only the user merges, and the plan never waits for it.
_Avoid_: lesson, warning, lint rule

### Glossary: Hands-on (changed)

**Hands-on**:
The normal mode of a run, in which the user approves every `Task PR` and the `Plan PR`, and is asked before a `Major Change`. Every other open choice is decided by the agent, as in `Hands-off`.
_Avoid_: manual mode, supervised

### Glossary: Run Settings (changed)

**Run Settings**:
The settings one `Execution Agent` runs with: which agents do the work, how many at once, its `Mode`, and how it ships. Each `Execution Agent` starts from its defaults and holds any changes the user asked for. They are never part of the plan.
_Avoid_: agent and autonomy settings, settings block, config

### Decision record (new)

```md
---
status: accepted
---

# `Undecided choices` is folded into `Mode`

A run decides every choice its plan leaves open as a top professional would, as long as it fits the plan, in both modes, and lists each with one line why. `Mode` decides only what happens with a `Major Change`: `Hands-on` asks first, and `Hands-off` makes it and shows it first in the PR's `## Bad news`. Anything that cannot be undone is asked in both. The `Undecided choices` Run Setting is removed. We chose this because the settled decisions already give every small choice to the agent in every mode, so the setting's `hands-on` value, which asked about every choice, contradicted them, and two settings with the same values would confuse the user.

This changes [ADR 0006](0006-problem-handling-belongs-to-the-execution-agent.md): there is no `Undecided choices` setting.

## Considered Options

- **Keep both settings, and rename the values of `Undecided choices`.** No clash of words, but a setting whose only other value asks about every small choice, which the user said they don't want.
- **Keep both as they are.** No change to make, but the same words would mean two different things in one table.

## Consequences

- In `Hands-on` the user is asked fewer questions than with the old `hands-on` value: only `Major Changes` and what can't be undone.
- Plans written before this keep the old note in their `Permissions` template text; it is read as this record says.
```

### Decision record (new)

```md
---
status: accepted
---

# A repair asks the Execution Agent for files, and waits for a Task that is changing them

When a repair needs a file outside its `Task`'s file list, the builder reports `Needs-files` instead of stopping for the user. The `Execution Agent`, the only writer of file lists, adds the file unless it is a plan file, part of the `Verification Layer`, forbidden by the plan, or held by another plan or another running `Task`. A running holder makes the entry wait until it is done or in review; a `Task` that has not started waits for this one instead; two running `Tasks` that wait for each other are a question for the user. The hook that refuses edits outside the list does not change, and every added file is named in the `Task PR`. We chose this because the file list is not a specification ([ADR 0040](0040-what-is-specified-or-works-today-is-fixed-during-a-build.md)), and because two entries must never edit the same file at the same time.

## Considered Options

- **Loosen the hook for repairs.** Simple, but nothing would stop an edit to another running `Task`'s file, or a cheat that edits anything.
- **Always ask the user.** Safe, but it is the stop the user wanted gone.
- **Move the repair into the `Task` that owns the file.** Keeps lists fixed, but hands half-understood work to another builder.

## Consequences

- A `Task` may wait for another it did not wait for in the Road Map. The Road Map does not change; `road map evolution` says why.
- A guard entry starts with an empty file list and gets its files the same way.
```
