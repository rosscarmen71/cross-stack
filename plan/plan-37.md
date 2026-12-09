# Plan: Testing skills

**id:** 37  ·  **Date:** 2026-12-09  ·  **Status:** approved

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
Skills, whose results are different every time, get tested for real, the way ticket 43 and decision record 0031 say. A skill is run on 3 requests that look real (a normal one, a hard one, and one where it should hold back) in a sealed test home, with a Stand-in User answering its questions. Each run is kept as a Saved Result that every Check of that skill reads, reused until the skill or anything it read changes. A script checks what it can, and two fresh judges on different models answer every line of a Quality List taken only from the approved plan, each with a quote from the result as proof. The user reads all 3 results beside the judges' answers on one Results Page before a build is done, and a disagreement corrects the Quality List first, then the skill. `/cross-plan` counts the runs a plan needs and shows the number before the user approves. No run ever opens `/cross-research` while research is switched off, and no run touches the user's real setup or projects.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** goal 5 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33): the user wants more faith that the Verification Layer is well built. For skills, results "don't have to match some predetermined outcome": it is "a judgment call verifying that a reasonable outcome happened" (ticket 43, in the user's words). Plans 22 and 23 both had to skip their live runs because `claude` was not logged in inside a test home folder, so today nothing that judges a skill's behavior has ever run.
- **Why this result:** from [How does /cross-verification decide on its Checks?](https://github.com/rosscarmen71/cross-stack/issues/43) and decision record 0031: 3 runs per Check would cost 36 runs for 12 Checks, so every Check reads the same 3 saved results; comparing with a demo fails good results that only look different; one judge quizzed with a made-up bad example is too easy to fool. A false pass is worse than a false alarm. The user reads the results too, because the judges never have the last word on their own (ticket 40). The plan says how many runs it needs "so that the user sees the cost first" (ticket 84).
- **Why this approach:** pstack's way of judging (a script first, then judges on different models, line by line with proof), which the user likes (tickets 37, 43). Changing existing skill text as little as possible (the map's Notes). A tool that does the running and judging, so every Check, every judge and every later plan does it the same way, instead of each plan inventing its own live runs as plans 22, 23, 28, 30 and 34 did. The user accepted every recommendation in this plan in advance, without adding reasons ("assume that i say yes to every singele one of your recomendetions").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Switching research on, testing `/cross-research`, `find-best-practice` or `research-options` for real, or offering any of them. Their real runs wait until the user says research is ready.
- How Checks are organised, labelled and moved: [Plan: One set of tests](https://github.com/rosscarmen71/cross-stack/issues/81) (plan 32) and [Plan: Move this project's tests](https://github.com/rosscarmen71/cross-stack/issues/82) (plan 33). This plan's cases go wherever those plans put a Check.
- The rules every Check follows (one like a person per item, strict when in doubt, breaking Non-negotiables on purpose, the review of every changed Check, `needs-human`): [Plan: Tests you can trust](https://github.com/rosscarmen71/cross-stack/issues/83) (plan 34). This plan only applies them to skill runs.
- When each Task's Checks are written, and the builder's own tests: [Plan: Tests one Task at a time](https://github.com/rosscarmen71/cross-stack/issues/85) (plan 35).
- The picture of the whole Verification Layer and how its four signs are drawn: [Plan: The picture of your tests](https://github.com/rosscarmen71/cross-stack/issues/92). The Results Page here shows one skill's results only.
- What goes in a PR: [Plan: PRs you can review](https://github.com/rosscarmen71/cross-stack/issues/86) (plan 36).
- Changing the live runs that plans 22, 23, 28, 30 and 34 describe. They may use this tool once it is in main, but this plan does not edit them.
- Measuring how often a skill fails over many runs. Three runs do not prove a skill always works (decision record 0031), and this plan does not try to.
- Showing minutes or money in the cost. The count is runs and judge answers only.
- The copies of the skills in `.claude/worktrees/`, and the pstack plugin.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Old Checks that freeze the text of a skill, agent, template or guide this plan changes (in `test/plan_1/`, `test/plan_2/`, `test/plan_3/`, `test/plan_32/`, `test/plan_34/` and `test/hooks/`) may be changed to allow this plan's lines. No other old Check may be loosened.
- Live runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.
- The login token for live runs is read from the environment only, and is never written to a file, a log, a Saved Result or a commit.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`/cross-verification` turns every plan item that can only be checked by running a skill into one Quality List and 3 cases for that skill, and Checks that all read the same 3 Saved Results through `skills/cross-verification/tools/skill-runs`. That tool runs a skill in a sealed test home with a Stand-in User, reuses a result until the skill or anything it read changes, runs scripted checks, has two fresh judges on different models answer every line with proof, decides each line as demo 01 shows, and makes the Results Page of demo 02. During a build, the judge's verdict lists every skill with new results under `Needs your eye`, and the plan is not `done` until the user has said yes to them. `/cross-plan` writes a `Skill Runs` part into every plan and says the count again at final approval, as demo 03 shows.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-37/demos/01-what-happens-to-a-result.html` (+ `.spec.md`): every case one result of a skill can be in, from a run that could not finish, to the judges agreeing or disagreeing, to the user disagreeing, each with what happens. Made with the decision-tree playbook.
- `plan/plan-37/demos/02-reading-the-results.html` (+ `.spec.md`): the Results Page the user reads before approving a build: 3 tabs, the whole conversation, every Quality List line with both judges' answers, the proof highlighted, and how to answer. Made with the interactive-prototype playbook.
- `plan/plan-37/demos/03-the-cost-before-you-approve.slides.html` (+ `.spec.md`): the `Skill Runs` part of a plan, how its count is made, and the approval question that repeats it. Made with the slides playbook.
- A skill whose results vary is run on exactly 3 requests: normal, hard and hold back. Every Check of that skill reads the same 3 Saved Results, and none starts a run of its own. (skill run: /cross-verification)
- A Saved Result is reused until the skill's folder, a stack file the run read, the case or the model changes. Then the request runs again.
- After a fix, the request that failed passes only after 3 fresh runs in a row pass; the other two pass once.
- The Quality List holds only what the approved plan asks for. Every line names the plan item, demo or spec line it comes from, and `/cross-verification` may reword it but adds no wish of its own. (skill run: /cross-verification)
- A script checks every line a script can check, before any judge.
- Two fresh judges, on Opus and Sonnet, answer every other line `pass`, `fail` or `can't tell`, each with a quote from the result. A quote that is not in the result word for word does not count. A disagreement that the proof cannot settle, and every `can't tell`, is `needs-human`.
- During a build, the judge's verdict lists every skill with new results under `Needs your eye`, with its Results Page path. The plan is `done` only when the user has said yes to every new result, recorded with its fingerprint in `plan/plan-<id>/verdicts/needs-human.md`. (skill run: /cross-execute)
- When the user disagrees with the judges, the Quality List is corrected first from the user's words, the same Saved Results are judged again without a new run, and only then is the skill fixed. (skill run: /cross-execute)
- Every plan `/cross-plan` writes has a `Skill Runs` part, a table or `none`, and every item checked by running a skill ends with `(skill run: /<name>)`. (skill run: /cross-plan)
- **Non-negotiable 1 · Live runs never touch the user's real setup or projects.** **Verify by:** before and after every live run of this build, a hash of every file in `~/.claude`, this project's checkout and its sibling folders is the same; and with a stub `claude`, the runner starts it with `HOME` set to the test home and the stack installed from a copy, never a link into the project.
- **Non-negotiable 2 · No test opens research while it is switched off.** **Verify by:** the test home's settings deny reading `cross-research`, `find-best-practice` and `research-options` and starting `cross-research-chef`; a stub run that opens one fails with "opened /cross-research while research is switched off"; `skill-runs` refuses a case for any of the three; and a search of every live transcript of this build finds none of them opened or offered.
- **Non-negotiable 3 · A run that did not really happen never passes.** **Verify by:** with a stub `claude`, each of not logged in, a crash, the turn limit, a timeout and a missing sandbox makes `skill-runs check` exit 1 with the reason in plain words, never 0 and never a skip.
- **Non-negotiable 4 · The skill and the Stand-in User never see the Quality List, and the judges never see which model made a result.** **Verify by:** in stub runs, no line of the Quality List appears in anything passed to the skill or the Stand-in User, and no model name from `run.json` appears in anything passed to a judge; the same search over the live runs of this build finds none.
- **Non-negotiable 5 · `/cross-plan` always shows the cost before the user approves a plan with skill runs.** **Verify by:** `/cross-plan`'s three skill runs pass the Quality List line "the final approval question names the runs and judge answers", and the break on purpose (a copy of `/cross-plan` without that sentence) makes it fail. (skill run: /cross-plan)
- **Non-negotiable 6 · Nothing is `done` before the user reads its new results.** **Verify by:** in `/cross-execute`'s normal skill run (Task 37.3), the final verification lists the sample skill under `Needs your eye`, and the plan stays `in progress` until the Stand-in User's yes is recorded with the 3 fingerprints; in its hold-back run, results already said yes to need no new yes; a result changed after a yes needs a new one. (skill run: /cross-execute)

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.

## Skill Runs
This plan follows its own rule. Three skills change how they behave, and all three exist today.

| Skill | Requests | Before the build | After the build | Breaking a Non-negotiable | Runs | Judge answers |
|---|---|---|---|---|---|---|
| `/cross-verification` | normal, hard, hold back | 3 | 3 | 0 | 6 | 12 |
| `/cross-execute` | normal, hard, hold back | 3 | 3 | 0 | 6 | 12 |
| `/cross-plan` | normal, hard, hold back | 3 | 3 | 1 | 7 | 14 |
| the sample skill `/tidy-notes`, run by the Checks inside `/cross-execute`'s normal and hard runs | normal, hard, hold back | 0 | 6 | 0 | 6 | 12 |
| Task 37.1's live smoke runs of a sample skill (not judged) | | | | | 2 | 0 |
| Task 37.2's judges on 4 hand-made results (no runs) | | | | | 0 | 8 |
| **Total** | | | | | **27** | **58** |

Each request that fails adds 5 runs once the skill is fixed. The `/cross-plan` and `/cross-execute` runs go to the end with a Stand-in User, so they are the longest. `/tidy-notes` does not exist before the build, so its Checks fail without a run then, and `/cross-execute`'s hold-back run reuses its results.

## Current Delta
Line numbers are from today's text. Plans 28, 31, 32, 34 and 35 change some of the same files first, and this plan is written to apply after them.
- **Nothing runs a skill for real.** There is no tool that installs the stack in a test home, runs a skill headless, answers its questions or saves the result. Plans 22 and 23 (`plan/plan-22.md` L191, `plan/plan-23.md` L148) skipped their live runs because `claude` was not logged in inside a test home folder; `plan/plan-22/run/install_test.py` only installs from the README and lists what it got.
- **Nothing judges a result on qualities.** `GLOSSARY.md` L68 defines the Quality List and `docs/adr/0031-varying-results-are-judged-on-qualities-by-two-judges.md` says how judging works, but no skill, agent, template or tool does it. `/cross-verification` (`skills/cross-verification/SKILL.md` step 3, L95–105, and `playbooks/from-scratch.md` step 3, L27–40) turns spec lines and visual demos into Checks, with no kind for a skill whose results vary.
- **Nothing reads the results to the user.** `cross-judge-chef` (`agents/cross-judge-chef/AGENT.md` L23–35) compares pass and fail only. The Verdict Format (`skills/cross-execute/playbooks/handle-verification.md` L28–39) has no place for skill results; plan 34 adds `Needs your eye`, with nothing for a set of results. `/cross-execute` step 4 (L186–212) asks for approval with no results to read.
- **No cost in the plan.** `skills/cross-plan/SKILL.md` step 1.4 (L167–186) and step 6.5 (L448–458) never count runs, and `skills/cross-plan/templates/plan.md` (L48–55) has no `Skill Runs` part. `docs/plan-files.md` L64 lists the plan's parts without it.
- **No research guard for tests.** Nothing stops a skill under test from opening `/cross-research`; the rule lives only in `rules/cross-doors.md` L33 and the skills' own text.
- **Guides.** `README.md` (Install, L133–172) says nothing about a login for test runs.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **Plans that change how a skill behaves now cost real runs, and builds take longer.** Every such skill runs 3 requests after the build, 3 more before it if it exists today, and 1 per Non-negotiable broken on purpose, each judged twice. You asked for the count to be shown; the extra time is what that count is.
- ⚠ **A build is not `done` until you have read every new skill result** and said yes. The work that does not depend on it carries on.
- ⚠ **Live runs need a login token, once.** Run `claude setup-token` and export `CLAUDE_CODE_OAUTH_TOKEN` in the shell that starts a build. Without it, every skill Check fails with that instruction; it is never skipped, as it was in plans 22 and 23.
- ⚠ **A skill run that opens `/cross-research` fails** while research is switched off, even if the skill's own text allowed it.
- **`/cross-plan` adds a `Skill Runs` part** to every plan (a table or `none`), marks the items it covers, and repeats the count at final approval.
- **`/cross-verification` writes a Quality List and 3 cases** for every skill an item checks by running it, and Checks that read the same 3 Saved Results.
- **The judge's verdict gains the skills with new results** under `Needs your eye`, each with its Results Page.
- **Older guards that freeze the text** of `/cross-verification`, `/cross-execute`, `/cross-plan`, the judge agent and the plan template allow this plan's lines.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Change as little as possible.** Only the lines named in the Current Delta change. Each changed step gets the principle it now follows on its `Principles:` line or in brackets at the end of its sentence: `principle-maker-never-has-the-last-word` where the user reads results and where two judges decide, and `principle-shaping-or-settled-work` where cases use only the pieces the plan names.
- **One tool, `skills/cross-verification/tools/skill-runs`** (Python 3, standard library only, like plan 32's `check-coverage-maps`), with `run`, `judge`, `check`, `page` and `lint`. Every Check, judge and later plan uses it, so skill runs are done one way.
- **Where things live.** For each skill, a folder `skill-runs/<skill>/` sits wherever plans 32 and 33 put that item's Checks (an Area folder, or `test/plan_<id>/` in a project still filed by plan). It holds `quality-list.md` and one folder per request kind (`normal/`, `hard/`, `hold-back/`), each with `case.md`: the request word for word as the user would type it, the Stand-in User's script, and the sample project. These are part of the Verification Layer, so the builder never sees them (plan 35). Saved Results and verdicts are Evidence: they live in `<evidence folder>/skill-runs/<skill>/<kind>/` of the project's main checkout (found with `git rev-parse --git-common-dir`), so every worktree of a build shares them, and they are never committed. The Results Page is `<evidence folder>/skill-runs/<skill>/results.html`.
- **A sealed test home.** `skill-runs run` copies the stack at the commit being tested (`git archive`) into a temporary folder, follows the README's install steps from that copy with `HOME` set to a new test home, and copies the case's sample project into another temporary folder. It runs `claude -p` there with `--output-format stream-json`, `--session-id` and `--resume` for later turns, `--permission-mode bypassPermissions`, and settings that turn on Claude Code's command sandbox, deny `Edit` and `Write` outside the two temporary folders, and deny reading the three research skills and starting `cross-research-chef`. Only `PATH`, `HOME`, `LANG`, `TERM` and one of `CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY` are passed in. It deletes both temporary folders when it ends.
- **Doctor first.** Before a run, `skill-runs` asks the test home's `claude` for one word. If it does not answer, the run fails with "not logged in: run `claude setup-token` once and export `CLAUDE_CODE_OAUTH_TOKEN` in the shell that starts the build". If the installed Claude Code has no command sandbox, the run fails and says so; it never runs without one.
- **The request looks real.** The first turn is the case's request, starting with `/<skill>` when the user would type it. Nothing in the test home, the sample project or the request says it is a test.
- **The Stand-in User** answers whenever the skill's turn ends with a question. It is a fresh `claude -p --model sonnet` with no tools, given `skills/cross-verification/templates/stand-in-user.md`, the case's script and the conversation so far, never the Quality List. It answers as the script says, and otherwise accepts the skill's recommendation. A run that reaches 25 Stand-in turns, or 60 minutes, stops and fails as "did not finish".
- **The Saved Result** is `conversation.md` (every turn, in order, with tool calls in one line each), `changed-files.diff` (what the run changed in the sample project) and `run.json` (fingerprint, model, Claude Code version, start, duration, token usage, turns, and the stack files the run read). The raw transcript goes beside it as `transcript.jsonl`. The token never appears in any of them.
- **The fingerprint** is a hash of the case, the skill's whole folder, every stack file the last run read (taken from its transcript), the model and `skill-runs`'s own version. `skill-runs check` reuses a Saved Result whose fingerprint still matches, and runs the request again otherwise. A lock file per skill makes Checks that start together share one run.
- **Script checks.** A Quality List line can name a check in the skill folder's `script-checks.py` (a function that takes the Saved Result and returns pass or fail with what it found). Those run first, and no judge is asked about them.
- **The two judges** are fresh `claude -p` calls, one `--model opus` and one `--model sonnet`, in an empty folder, with only `Read` allowed and `skills/cross-verification/templates/quality-judge.md` as their brief. They get the request, the Saved Result with every model name removed, and the Quality List, and answer every line `pass`, `fail` or `can't tell`, each with a quote from the result and one sentence on why. A line that does not apply to this request is `n/a` with a reason.
- **Deciding a line.** A script result stands. Otherwise `skill-runs` drops every answer whose quote is not found word for word in the result. Two remaining answers that agree decide the line. If they disagree, or one judge said `can't tell`, or both answers were dropped, the line is `needs-human`. A request passes only if every line is `pass` or `n/a`. Verdicts are reused while the Saved Result and the Quality List are unchanged.
- **3 in a row.** When a request fails, `run.json` records it. The next fingerprint of that skill must give 3 fresh passing runs of that request in a row before it counts as passed. The other two requests run once.
- **`skill-runs check <skill folder> --lines <n,…>`** is what each Check calls: run or reuse, script checks, judge or reuse, decide. It exits 0 when every named line passes on all 3 requests, 1 on any failure or a run that did not finish, with "expected …, found …" for each, and 3 with `needs-human: <request> line <n>` otherwise. One Check per plan item, each naming its lines.
- **`skill-runs page <skill folder>`** writes the Results Page from demo 02: one self-contained HTML file, no network, every turn shown, every line with both judges, the proof highlighted, and the footer with how to answer and how many runs were new or reused.
- **`skill-runs lint <skill folder>`** fails when a Quality List line has no source, or its source is not found in the plan, its Sub-plans or their demos and specs, or when a case is missing one of the three kinds.
- **`/cross-verification`** gains one playbook, `playbooks/skill-runs.md`, which `from-scratch.md` step 3 and `from-existing.md` point to for every item that can only be checked by running a skill or agent. It groups those items by skill, writes the Quality List from the plan only (worded more clearly, no new wishes, each line with its source), writes the 3 cases, writes `script-checks.py` for lines a script can check, writes one Check per item, and runs `skill-runs lint`. A Check of a skill that does not exist yet is red for the right reason without a run. For a research skill while research is off, the item is reported `uncovered: waits until research is ready`.
- **Breaking a skill Non-negotiable on purpose** (plan 34) breaks the skill's text in the throwaway copy and reruns only the one request the judge says shows it best: 1 run.
- **The judge's verdict** gains, under plan 34's `Needs your eye`, one line per skill with new results since the user's last yes: the skill, how many pass, fail and need the user's eye, and the Results Page path. A Task with only that open still passes. At the final verification, the Execution Agent shows the user each Results Page and records each answer, with the commit and the 3 fingerprints, in `plan/plan-<id>/verdicts/needs-human.md`.
- **When the user disagrees,** the Execution Agent starts a fresh Verification Handler with the user's words to correct the Quality List line. That change is reviewed as plan 34 says, the same Saved Results are judged again, and only a request that now fails goes back to the builder as a `problem`.
- **`/cross-plan`** marks every Final Verification item that can only be checked by running a skill or agent `(skill run: /<name>)` in step 1.4, fills a new `## Skill Runs` part after `Final Verification` in the plan template, keeps it in step with every later change to the Final Verification, and names the totals in step 6.5's approval question when it is not `none`. The count follows demo 03's rules.
- **Guides.** `docs/plan-files.md` gains the `Skill Runs` part in its table and one short paragraph, and the verdict's new `Needs your eye` line for a skill in its "Reading a verdict" sample. `README.md`'s Install gains three lines on the login token for test runs. Nothing else in the guides changes.
- **Proof.** Ordinary Checks of `skill-runs` with a stub `claude` on `PATH` that plays back recorded stream-json, for every rule above and Non-negotiables 1 to 4; 2 live smoke runs of a sample skill; the two judges on 4 hand-made Saved Results (a clear pass, a clear fail, a quote that is not in the result, and a real disagreement); and this plan's own `Skill Runs` of `/cross-verification`, `/cross-execute` and `/cross-plan`, with Stand-in Users, read by the user on their Results Pages. `/cross-execute`'s runs are hands-off builds of a tiny sample plan in a sealed test home, so the Checks inside them run `/tidy-notes` in test homes of their own.
- **New words, waiting in this plan until it is merged:** **Saved Result** (one run of a skill on one request, kept with its fingerprint and reused by every `Check` of that skill until the skill or anything it read changes). **Stand-in User** (a fresh agent that answers a skill's questions during a run from a script, and never sees the `Quality List`). **Results Page** (the page where the user reads a skill's 3 results beside both judges' answers before a build is done). **Quality List** gains "Every line names the part of the plan it comes from".
- **Non-negotiable 7 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Non-negotiable 8 · The login token is never written down.** **Verify by:** after the stub runs and the live runs, a search of the test homes before deletion, every Saved Result, transcript, log and commit for the token's value finds nothing.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Testing skills: https://github.com/rosscarmen71/cross-stack/issues/84
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Which pstack skills come in?: https://github.com/rosscarmen71/cross-stack/issues/37
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [map] Plan: Tests you can trust: https://github.com/rosscarmen71/cross-stack/issues/83
- [map] Plan: One set of tests: https://github.com/rosscarmen71/cross-stack/issues/81
- [map] Plan: Tests one Task at a time: https://github.com/rosscarmen71/cross-stack/issues/85
- [map] Plan: /cross-plan: https://github.com/rosscarmen71/cross-stack/issues/79
- [process] The user asked for this plan to be written with every recommendation accepted, in their words: "do the folowing run tikets and assume that i say yes to every singele one of your recomendetions (run in parrallel)". No demo, Task or choice was shown to them before approval. Every choice made for them is listed below as `[auto-yes]`.
- [order] Built once plan 34 (Tests you can trust) is in main, and through it plans 32, 28 and 24. It also changes `skills/cross-plan/SKILL.md` and `templates/plan.md`, which plans 28 and 31 change, and `/cross-verification`, the judge and `handle-verification.md`, which plans 32, 34, 35 and 36 change. Whichever plan is built second fits its lines around the other's and keeps both.
- [order] If plan 33 has moved this project's Checks into Areas before this build, the Checks named `test/plan_37/` here go into their Area folders instead, and `skill-runs/` folders follow them.
- [order] [Plan: The picture of your tests](https://github.com/rosscarmen71/cross-stack/issues/92) is being written at the same time. It may link a skill's Results Page from its picture; this plan does not draw the layer.
- [research] Research is switched off for this map. Every 🟡 "guess, no research" below is the agent's best judgment from what it already knew and the project's files, not a checked source.
- [auto-yes] Title? → "Testing skills" (the ticket's own name).
- [auto-yes] Which demos? → 01 decision tree of one result, 02 Results Page prototype, 03 slides of the cost in the plan; "enough" after those three (they cover every part of the ticket; a fourth on the sealed run became Task 37.1's demo).
- [auto-yes] Who writes the 3 requests? → `/cross-verification`, hidden in the Verification Layer, unless the plan names them (so the builder can't tune the skill to them, as with hidden Checks in plan 35). 🟡
- [auto-yes] Where do Saved Results live? → Evidence of the main checkout, shared by every worktree and never committed; the cases and Quality List are committed in the layer (keeps the judge's "changes no tracked file" rule and avoids large transcripts in PRs, at the cost of rerunning on another computer). 🟡
- [auto-yes] What does "something it uses changes" mean? → the skill's folder, every stack file the last run read, the case, the model or the tool's version; not the Claude Code version (it changes almost daily and would rerun everything). 🟡 guess, no research
- [auto-yes] How do live runs get logged in inside a test home? → a long-lived token from `claude setup-token`, read from the environment only; a doctor step fails loudly instead of skipping (the reason plans 22 and 23 skipped their live runs). 🟡 guess, no research
- [auto-yes] How is a run kept away from the user's files? → a copy of the stack (not links into the project), a new `HOME`, a copy of the sample project, Claude Code's command sandbox and deny rules; refuse to run without the sandbox. 🟡 guess, no research (that the sandbox setting can be turned on from the test home's settings)
- [auto-yes] How does a skill that asks questions run headless? → a Stand-in User on Sonnet with a script per case, accepting recommendations otherwise, capped at 25 turns or 60 minutes. 🟡 (the caps are a guess)
- [auto-yes] Which two judge models? → Opus and Sonnet (Opus, Sonnet and Haiku count as different models, ticket 37; the two strongest judge best). 🟡
- [auto-yes] What does "the proof decides" mean? → a quote that is not in the result word for word is dropped; if two valid answers still disagree, the line is `needs-human`, with no third judge (strict when in doubt, and no extra agent). 🟡
- [auto-yes] Do skill Checks also fail first, before the build? → yes: a skill that exists runs its 3 requests before the build, and the plan counts those runs; a skill that does not exist fails for free. 🟡 (doubles the cost for existing skills)
- [auto-yes] How is a skill Non-negotiable broken on purpose? → break the skill's text in the throwaway copy and rerun only the one request that shows it best, 1 run. 🟡
- [auto-yes] What does the user say on the Results Page? → nothing on the page itself: they answer in the chat, `agree`, or the request and line they disagree with, and `pass` or `fail` for each `needs your eye` line (the page stays a plain file that needs no server).
- [auto-yes] Where does the cost appear? → a `Skill Runs` part after Final Verification in every plan (a table, or `none`) and again in the final approval question; runs and judge answers only, no minutes or money. 🟡 (no measured times exist yet)
- [auto-yes] Can research skills be tested? → not while research is off: `skill-runs` refuses them and `/cross-plan` counts them as 0, waiting until research is ready (the ticket's "No test may run /cross-research").
- [auto-yes] How is this plan itself proven? → by its own method: 3 requests each for `/cross-verification`, `/cross-execute` and `/cross-plan`, before and after the build, plus stub-`claude` Checks for the tool and 4 hand-made results for the judges; 27 runs and 58 judge answers. 🟡 (the `/cross-plan` and `/cross-execute` runs are long; the before-the-build runs of an existing skill are the costliest part of the rule)
- [auto-yes] Task breakdown → 37.1 the sealed run, 37.2 judging and the Results Page, 37.3 `/cross-verification` and builds use it, 37.4 `/cross-plan` shows the cost; one after another, because each Task's live runs use the Tasks before it and 37.4 also writes the verdict's new line into `docs/plan-files.md`.
- [auto-yes] Every Task, every demo and the whole plan → approved as written.
- [words] The glossary says Non-negotiable, not "must-have", so this plan does too.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 37.1 | Run a skill in a sealed test home | run `skill-runs run` on a sample case and read its Saved Result, run it again and see it reused, change the skill and see it run again, and unset the token and see the run fail with the fix | `plan/plan-37/task-1.md` | `skills/cross-verification/tools/skill-runs`<br>`skills/cross-verification/templates/skill-case.md`<br>`skills/cross-verification/templates/stand-in-user.md`<br>`test/plan_37/__init__.py`<br>`test/plan_37/test_task_1_run.py`<br>`test/plan_37/stub_claude.py`<br>`test/fixtures/plan-37/` |  | no |
| 37.2 | Two judges, and the Results Page | judge 4 hand-made Saved Results and see a pass, a fail, a dropped quote and a `needs-human`, and open the Results Page and click a line to see both proofs | `plan/plan-37/task-2.md` | `skills/cross-verification/tools/skill-runs`<br>`skills/cross-verification/templates/quality-judge.md`<br>`test/plan_37/test_task_2_judge.py`<br>`test/fixtures/plan-37/` | 37.1 | no |
| 37.3 | `/cross-verification` tests skills, and you read the results | run `/cross-verification` on a sample plan and find a Quality List with sources and 3 cases, build it and get the Results Page under `Needs your eye`, and disagree and see the list corrected first | `plan/plan-37/task-3.md` | `skills/cross-verification/SKILL.md`<br>`skills/cross-verification/playbooks/skill-runs.md`<br>`skills/cross-verification/playbooks/from-scratch.md`<br>`skills/cross-verification/playbooks/from-existing.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`agents/cross-verification-chef/AGENT.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`README.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_32/`<br>`test/plan_34/`<br>`test/hooks/`<br>`test/plan_37/test_task_3_layer.py`<br>`test/fixtures/plan-37/` | 37.2 | no |
| 37.4 | `/cross-plan` shows the cost before you approve | run `/cross-plan` on a small request about a skill and see the `Skill Runs` part and the count in the approval question, and on one with no skill item see `none` | `plan/plan-37/task-4.md` | `skills/cross-plan/SKILL.md`<br>`skills/cross-plan/templates/plan.md`<br>`docs/plan-files.md`<br>`test/plan_2/test_task_4_cross_plan.py`<br>`test/plan_1/test_plan_level.py`<br>`test/plan_2/test_plan_level.py`<br>`test/plan_37/test_task_4_cross_plan.py` | 37.3 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
