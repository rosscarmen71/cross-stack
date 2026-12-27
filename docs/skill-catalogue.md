
## Skill catalogue

Every skill, once, with its kind from [`rules/cross-doors.md`](../rules/cross-doors.md). A **door** opens only when you type it, name it, or say yes to an offer, or as a step of a door already open. A **part** is used by agents while they work. A **reference only** skill is kept for you to read or type; no skill or agent uses it.

**The cross skills** (mine)

| Skill | Kind | What it does |
|---|---|---|
| [`cross-map`](../skills/cross-map/SKILL.md) | door | Charts an effort with too much undecided for one chat as a map of decision tickets, and settles them with you one per chat. Never writes product code. Its decisions and new words go into one PR for each map, which only you merge. Adapted from [Matt Pocock's Wayfinder](https://github.com/mattpocock/skills). |
| [`cross-plan`](../skills/cross-plan/SKILL.md) | door | Turns a request into an approved, verifiable plan with demos and Tasks. Never executes. |
| [`cross-verification`](../skills/cross-verification/SKILL.md) | door | Creates or extends a project's Verification Layer so it passes only when the plan's final state is reached. It also works without a plan: typed in a project, it writes first tests or brings its tests up to par, each as one PR. It keeps one set of Checks grouped by Area, with a Coverage Map per Area whose history is only added to. |
| [`cross-execute`](../skills/cross-execute/SKILL.md) | door | Executes a plan or selected Tasks with the cross agents. |
| [`cross-research`](../skills/cross-research/SKILL.md) | door | Answers a Research Request with sourced findings of six kinds: answer, options, best-practice, principles, explanation, examples. Runs in a background Research Agent. |
| [`find-best-practice`](../skills/find-best-practice/SKILL.md) | door | Finds how a thing is usually done, with sources: the camps, how common each is, how good its reasons are, and which to follow. Official rules are kept apart. Gives the same report as `cross-research`. |
| [`research-options`](../skills/research-options/SKILL.md) | door | Finds the 2 to 4 strongest, really different ways to do one thing, with sources, and picks one. Gives the same report as `cross-research`. |
| [`cross-prototype`](../skills/cross-prototype/SKILL.md) | door | Shows how something could look or work in small versions that really run. Asks before it builds, and keeps only your pick, packed, and a note, in the project's `prototype/` folder on this computer only. Adapted from Matt Pocock's `prototype`. |
| [`cross-design`](../skills/cross-design/SKILL.md) | door | Helps decide any system or architecture question that other parts depend on: something new, something that exists, or one decision. Ends on a design you agree on, as a picture plus a story. Changes no code and keeps nothing. |
| [`cross-critique`](../skills/cross-critique/SKILL.md) | door | Finds what is broken, badly designed or could be better in code or a skill, and makes a ticket for each. Changes no code. |
| [`cross-survey`](../skills/cross-survey/SKILL.md) | door | Writes a survey you send to people for their views, with checked facts, and opens it in the survey editor. Also changes, adds a question to, combines and saves surveys. Never offered: only you, or a `Survey:` ticket on a map, open it. Never sends the email. |
| [`show-tests`](../skills/show-tests/SKILL.md) | part | Opens the picture of your tests, the Layer View, when you say "show me my tests". |
| [`cross-mode`](../skills/cross-mode/SKILL.md) | door | Does almost any job in your in-depth way: answers questions, fixes, changes, builds, speeds up and tidies, each as one PR you merge, and opens the other cross skills when a request asks for them. Also does long jobs, such as working alone overnight, looking after a PR, improving one number, running a big project or a list of jobs, and cleaning up old worktrees. Never writes plans. Adapted from pstack's poteto-mode. |

Typed by you, the three research skills give the key points in chat and open the whole report as a Report Page, a drawn page with the camps side by side. Another skill gets the text only.

`/cross-execute` writes the Checks Task by Task, each Task's just before it, and its builders write Builder Tests of their own.

To see how all your tests stand, say "show me my tests" in any chat. The `show-tests` part opens the Layer View, one page with what needs you on top, a map of the parts and a table of what is tested in each.

**Interview skills**

| Skill | Kind | What it does | From |
|---|---|---|---|
| `grill-what` | door | Interviews you about what you want and what done means. Never asks how. | mine |
| `grill-how` | door | Interviews you about how an already-defined request should be done. Never asks what. | mine |
| `grill-non-negotiables` | door | Finds every requirement you will not compromise on and makes each measurable. | mine |
| `domain-modeling` | part | A general interview with docs, and glossary and ADR upkeep. | adapted from Matt Pocock |
| `grilling` | door | The base interview skill. | Matt Pocock, edited in place, in [`third-party/matt_pocock`](../skills/third-party/matt_pocock) |

**Principles**

Every principle `/cross-plan` applies has a full entry, with a diagram and a bad and a good example, in [Principles](principles.md).

Principles that every skill reads at its start:

| Principle | Kind | When it applies |
|---|---|---|
| [`principle-work-like-a-professional`](principles.md#principle-work-like-a-professional) | part | Always, from the start of every skill and agent: ask what a top professional would do and ask here. Type it for a list of what you're missing. |

Short rules the other skills cite by name. Fifteen are mine:

| Principle | Kind | Apply when |
|---|---|---|
| [`principle-ask-only-real-choices`](principles.md#principle-ask-only-real-choices) | part | About to give the user multiple choice, or a choice comes up: 2 to 4 good options, the user decides only what they would notice, the rest is listed under "I decided these". |
| [`principle-decompose-tasks`](principles.md#principle-decompose-tasks) | part | Work is too large to verify in one pass: break it into modular pieces and mark what can run in parallel. |
| `principle-extensive-verification` | part | Changing a Verification Layer: every requirement, rule and example gets its own Check. |
| `principle-incremental-verification` | part | Work is built in pieces: every Check runs on its own, and each piece is checked the moment it exists. |
| `principle-maker-never-has-the-last-word` | part | Something you made is about to be called done, or a test is about to change: a fresh agent decides that it works. |
| `principle-never-weaken-a-check` | part | About to edit, delete or skip a Check: it may only change when the plan changes the behavior, and only to become stricter, or in a repair that still demands the same thing. A second fresh agent reviews the change first. |
| [`principle-prefer-visual-verification`](principles.md#principle-prefer-visual-verification) | part | Verifying user-facing behavior: drive the real surface and capture what the user would see. |
| [`principle-shaping-or-settled-work`](principles.md#principle-shaping-or-settled-work) | part | Deciding how to arrange or change something: good organization leads while the shape is open, less is more once it's settled. |
| [`principle-clarify-first`](principles.md#principle-clarify-first) | part | When in doubt, ask; split broad questions, explain with a picture and ask again, and offer research only when outside facts would help. |
| [`principle-demonstrate-understanding`](principles.md#principle-demonstrate-understanding) | part | Show a demo of the result and get feedback before building it. |
| [`principle-get-measurable`](principles.md#principle-get-measurable) | part | Push until every want has a way to check it; back off only when none exists. |
| [`principle-get-sharp`](principles.md#principle-get-sharp) | part | Turn long, jumbled wording into precise one-line rewordings, and cut needless complexity. |
| [`principle-get-specific`](principles.md#principle-get-specific) | part | Push until every want holds a number, an example or a named thing; back off only on "it's fine". |
| [`principle-prefer-visual-explanation`](principles.md#principle-prefer-visual-explanation) | part | Explain with a visual plus text whenever a visual can be made. |
| `principle-use-helpers-on-purpose` | part | About to start a helper or do a big job alone: only when it makes the result clearly better. |

<details>
<summary>Twenty-four are adapted from pstack</summary>

| Principle | Kind |
|---|---|
| `principle-attack-the-premise` | part |
| `principle-boundary-discipline` | part |
| `principle-build-the-lever` | part |
| `principle-encode-lessons-in-structure` | part |
| [`principle-exhaust-the-design-space`](principles.md#principle-exhaust-the-design-space) | part |
| [`principle-experience-first`](principles.md#principle-experience-first) | part |
| `principle-explain-the-number` | part |
| `principle-fix-root-causes` | part |
| `principle-foundational-thinking` | part |
| `principle-guard-the-context-window` | part |
| `principle-laziness-protocol` | part |
| `principle-make-operations-idempotent` | part |
| `principle-migrate-callers-then-delete-legacy-apis` | part |
| `principle-minimize-reader-load` | part |
| `principle-model-the-domain` | part |
| `principle-never-block-on-the-human` | part |
| `principle-outcome-oriented-execution` | part |
| `principle-prove-it-works` | part |
| `principle-redesign-from-first-principles` | part |
| `principle-separate-before-serializing-shared-state` | part |
| `principle-sequence-verifiable-units` | part |
| `principle-subtract-before-you-add` | part |
| [`principle-test-behavior-not-implementation`](principles.md#principle-test-behavior-not-implementation) | part |
| `principle-type-system-discipline` | part |

</details>

**Other skills from pstack**

Each is pstack 0.15.36's text, changed only where it named something Cursor-only or left out. [`ADAPTED.md`](../skills/third-party/pstack/ADAPTED.md) lists every source and every deliberate difference, and [`claude-code.md`](../skills/third-party/pstack/claude-code.md) is the table that turns Cursor names into Claude Code names.

| Skill | Kind | What it does | Who starts it |
|---|---|---|---|
| `how` | part | Explains how code works: the steps, the owners, the layers. | you, or a step that names it |
| `why` | part | A cited read on why code works the way it does, from every source it can reach. | only you |
| `architect` | part | Sketch the shape of a change before writing code, with several designers on different models. | you, or a step that names it |
| `arena` | part | Several agents attempt the same task; the best is picked and the others' strong parts are grafted in. | you, or a step that names it |
| `interrogate` | part | Adversaries try to break a change; only findings proven by a run survive. | you, or a step that names it |
| `swarm` | part | Many agents at once, for coverage, races or gauntlets. It says how many and why first. | you, or a step that names it |
| `figure-it-out` | part | Designs a playbook for a large change no other skill fits, and keeps a decision trail. | you, or a step that names it |
| `show-me-your-work` | part | A decision trail for long or unattended work. | you, or a step that names it |
| `blast-radius` | part | Finds what a change could break somewhere else. | you, or a step that names it |
| `no-comments` | part | Removes comments that don't earn their place, using the `comment-sicko` agent. | you, or a step that names it |
| `correct` | part | Finds the mistakes agents keep repeating here and makes each one impossible, one local commit each. | only you |
| `reflect` | part | Reviews the chat for lessons and routes each to an edit on a skill, made only after your yes. | only you |
| `recall` | part | Loads what you worked on before, from this project's chats and its commits and PRs. | only you |
| `bro` | part | Restates the last message in plain words. | only you |
| `ketchup` | part | Catches you up on what changed and what waits on you. | only you |
| `unslop` | part | Clean prose. | any agent, when it fits |
| `technical-writing` | part | Docs and PR text. | any agent, when it fits |
| `benchmark-checklist` | part | Trustworthy benchmark numbers. | any agent, when it fits |
| `job-pr` | part | The rules a cross skill follows when it finishes a job without a plan and opens one PR for it: how it looks, the checks before you see it, and that only you merge it. | a step that names it |
| `tdd` | part | Failing-test-first, when asked for. | any agent, when it fits |
| `in-your-own-words` | part | Restate the user's goal before acting. | any agent, when it fits |
| `create-verification-skill` | part | Builds a per-project skill that drives the app the way a user does. | you, or a step that names it |
| `maintain-verification-skill` | part | Keeps that per-project skill up to date as the app changes. | you, or a step that names it |

"Only you" means you type it, and no skill tells an agent to start it. No skill in this table pushes, opens a PR or merges.

**From Matt Pocock**

| Skill | Kind | What it does | From |
|---|---|---|---|
| [`improve-codebase-architecture`](../skills/third-party/matt_pocock/improve-codebase-architecture/SKILL.md) | reference only | Kept for you to look at when a design decision is hard. No skill or agent uses it. | Matt Pocock, in [`third-party/matt_pocock`](../skills/third-party/matt_pocock) |
| [`cross-teach`](../skills/cross-teach/SKILL.md) | part | Teaches you a skill or concept over many sessions, in the folder you run it from: a mission, short HTML lessons, reference sheets and learning records. Every idea gets its own visual, and formulas and measurements are highlighted. You comment on a lesson page, by highlighting words or pressing the + beside a part, and the answer is worked out in the background while you read on. You can add an answer, or parts of it, into the lesson, and hovering over a glossary word shows its definition. Only you start it. | Matt Pocock, edited in place, in [`skills/cross-teach`](../skills/cross-teach). His licence is in [`third-party/matt_pocock`](../skills/third-party/matt_pocock) |

Used only to test this repo: `verify-cross-skills`, in `.claude/skills/`. It is never installed, so it has no kind.

Licences for third-party material are in [`skills/third-party/`](../skills/third-party).