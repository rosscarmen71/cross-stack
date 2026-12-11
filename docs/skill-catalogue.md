
## Skill catalogue

**The cross skills** (mine)

| Skill | What it does |
|---|---|
| [`cross-map`](../skills/cross-map/SKILL.md) | Charts an effort with too much undecided for one chat as a map of decision tickets, and settles them with you one per chat. Never writes product code. Its decisions and new words go into one PR for each map, which only you merge. Adapted from [Matt Pocock's Wayfinder](https://github.com/mattpocock/skills). |
| [`cross-plan`](../skills/cross-plan/SKILL.md) | Turns a request into an approved, verifiable plan with demos and Tasks. Never executes. |
| [`cross-verification`](../skills/cross-verification/SKILL.md) | Creates or extends a project's Verification Layer so it passes only when the plan's final state is reached. It also works without a plan: typed in a project, it writes first tests or brings its tests up to par, each as one PR. It keeps one set of Checks grouped by Area, with a Coverage Map per Area whose history is only added to. |
| [`cross-execute`](../skills/cross-execute/SKILL.md) | Executes a plan or selected Tasks with the cross agents. |
| [`cross-research`](../skills/cross-research/SKILL.md) | Answers a Research Request with sourced findings of six kinds: answer, options, best-practice, principles, explanation, examples. Runs in a background Research Agent. |
| [`find-best-practice`](../skills/find-best-practice/SKILL.md) | Finds how a thing is usually done, with sources: the camps, how common each is, how good its reasons are, and which to follow. Official rules are kept apart. Gives the same report as `cross-research`. |
| [`research-options`](../skills/research-options/SKILL.md) | Finds the 2 to 4 strongest, really different ways to do one thing, with sources, and picks one. Gives the same report as `cross-research`. |
| [`cross-prototype`](../skills/cross-prototype/SKILL.md) | Shows how something could look or work in small versions that really run. Asks before it builds, and keeps only your pick and a note, on a side branch. Adapted from Matt Pocock's `prototype`. |
| [`cross-design`](../skills/cross-design/SKILL.md) | Helps decide any system or architecture question that other parts depend on: something new, something that exists, or one decision. Ends on a design you agree on, as a picture plus a story. Changes no code and keeps nothing. |
| [`cross-mode`](../skills/cross-mode/SKILL.md) | Does almost any job in your in-depth way: answers questions, fixes, changes, builds, speeds up and tidies, each as one PR you merge, and opens the other cross skills when a request asks for them. Also does long jobs, such as working alone overnight, looking after a PR, improving one number, running a big project or a list of jobs, and cleaning up old worktrees. Never writes plans. Adapted from pstack's poteto-mode. |

Typed by you, the three research skills give the key points in chat and open the whole report as a Report Page, a drawn page with the camps side by side. Another skill gets the text only.

`/cross-execute` writes the Checks Task by Task, each Task's just before it, and its builders write Builder Tests of their own.

To see how all your tests stand, say "show me my tests" in any chat. The `show-tests` part opens the Layer View, one page with what needs you on top, a map of the parts and a table of what is tested in each.

**Interview skills**

| Skill | What it does | From |
|---|---|---|
| `grill-what` | Interviews you about what you want and what done means. Never asks how. | mine |
| `grill-how` | Interviews you about how an already-defined request should be done. Never asks what. | mine |
| `grill-non-negotiables` | Finds every requirement you will not compromise on and makes each measurable. | mine |
| `domain-modeling` | A general interview with docs, and glossary and ADR upkeep. | adapted from Matt Pocock |
| `grilling` | The base interview skill. | Matt Pocock, edited in place, in [`third-party/matt_pocock`](../skills/third-party/matt_pocock) |

**Principles**

Every principle `/cross-plan` applies has a full entry, with a diagram and a bad and a good example, in [Principles](principles.md).

Principles that every skill reads at its start:

| Principle | When it applies |
|---|---|
| `principle-work-like-a-professional` | Always, from the start of every skill and agent: ask what a top professional would do and ask here. Type it for a list of what you're missing. |

Short rules the other skills cite by name. Nine are mine:

| Principle | Apply when |
|---|---|
| `principle-ask-only-real-choices` | About to give the user multiple choice, or a choice comes up: 2 to 4 good options, the user decides only what they would notice, the rest is listed under "I decided these". |
| `principle-decompose-tasks` | Work is too large to verify in one pass: break it into modular pieces and mark what can run in parallel. |
| `principle-extensive-verification` | Changing a Verification Layer: every requirement, rule and example gets its own Check. |
| `principle-incremental-verification` | Work is built in pieces: every Check runs on its own, and each piece is checked the moment it exists. |
| `principle-maker-never-has-the-last-word` | Something you made is about to be called done, or a test is about to change: a fresh agent decides that it works. |
| `principle-never-weaken-a-check` | About to edit, delete or skip a Check: it may only change when the plan changes the behavior, and only to become stricter, or in a repair that still demands the same thing. A second fresh agent reviews the change first. |
| `principle-prefer-visual-verification` | Verifying user-facing behavior: drive the real surface and capture what the user would see. |
| `principle-shaping-or-settled-work` | Deciding how to arrange or change something: good organization leads while the shape is open, less is more once it's settled. |
| `principle-use-helpers-on-purpose` | About to start a helper or do a big job alone: only when it makes the result clearly better. |

<details>
<summary>Twenty-four are adapted from pstack</summary>

`principle-attack-the-premise` · `principle-boundary-discipline` · `principle-build-the-lever` · `principle-encode-lessons-in-structure` · `principle-exhaust-the-design-space` · `principle-experience-first` · `principle-explain-the-number` · `principle-fix-root-causes` · `principle-foundational-thinking` · `principle-guard-the-context-window` · `principle-laziness-protocol` · `principle-make-operations-idempotent` · `principle-migrate-callers-then-delete-legacy-apis` · `principle-minimize-reader-load` · `principle-model-the-domain` · `principle-never-block-on-the-human` · `principle-outcome-oriented-execution` · `principle-prove-it-works` · `principle-redesign-from-first-principles` · `principle-separate-before-serializing-shared-state` · `principle-sequence-verifiable-units` · `principle-subtract-before-you-add` · `principle-test-behavior-not-implementation` · `principle-type-system-discipline`

</details>

**Other skills from pstack**

Each is pstack 0.15.36's text, changed only where it named something Cursor-only or left out. [`ADAPTED.md`](../skills/third-party/pstack/ADAPTED.md) lists every source and every deliberate difference, and [`claude-code.md`](../skills/third-party/pstack/claude-code.md) is the table that turns Cursor names into Claude Code names.

| Skill | What it does | Who starts it |
|---|---|---|
| `how` | Explains how code works: the steps, the owners, the layers. | you, or a step that names it |
| `why` | A cited read on why code works the way it does, from every source it can reach. | only you |
| `architect` | Sketch the shape of a change before writing code, with several designers on different models. | you, or a step that names it |
| `arena` | Several agents attempt the same task; the best is picked and the others' strong parts are grafted in. | you, or a step that names it |
| `interrogate` | Adversaries try to break a change; only findings proven by a run survive. | you, or a step that names it |
| `swarm` | Many agents at once, for coverage, races or gauntlets. It says how many and why first. | you, or a step that names it |
| `figure-it-out` | Designs a playbook for a large change no other skill fits, and keeps a decision trail. | you, or a step that names it |
| `show-me-your-work` | A decision trail for long or unattended work. | you, or a step that names it |
| `blast-radius` | Finds what a change could break somewhere else. | you, or a step that names it |
| `no-comments` | Removes comments that don't earn their place, using the `comment-sicko` agent. | you, or a step that names it |
| `correct` | Finds the mistakes agents keep repeating here and makes each one impossible, one local commit each. | only you |
| `reflect` | Reviews the chat for lessons and routes each to an edit on a skill, made only after your yes. | only you |
| `recall` | Loads what you worked on before, from this project's chats and its commits and PRs. | only you |
| `bro`, `ketchup`, `teach` | Restates the last message in plain words; catches you up on what changed and what waits on you; teaches a piece of work. | only you |
| `unslop`, `technical-writing`, `benchmark-checklist` | Clean prose, docs and PR text, and trustworthy benchmark numbers. | any agent, when it fits |
| `job-pr` | The rules a cross skill follows when it finishes a job without a plan and opens one PR for it: how it looks, the checks before you see it, and that only you merge it. | a step that names it |
| `tdd` | Failing-test-first, when asked for. | any agent, when it fits |
| `in-your-own-words` | Restate the user's goal before acting. | any agent, when it fits |
| `create-verification-skill`, `maintain-verification-skill` | Build and maintain a per-project skill that drives the app the way a user does. | you, or a step that names it |

"Only you" means you type it, and no skill tells an agent to start it. No skill in this table pushes, opens a PR or merges.

Licences for third-party material are in [`skills/third-party/`](../skills/third-party).