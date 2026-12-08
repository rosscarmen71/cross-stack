
## Skill catalogue

**The cross skills** (mine)

| Skill | What it does |
|---|---|
| [`cross-map`](../skills/cross-map/SKILL.md) | Charts an effort with too much undecided for one chat as a map of decision tickets, and settles them with you one per chat. Never writes product code. Adapted from Matt Pocock's Wayfinder. |
| [`cross-plan`](../skills/cross-plan/SKILL.md) | Turns a request into an approved, verifiable plan with demos and Tasks. Never executes. |
| [`cross-verification`](../skills/cross-verification/SKILL.md) | Creates or extends a project's Verification Layer so it passes only when the plan's final state is reached. |
| [`cross-execute`](../skills/cross-execute/SKILL.md) | Executes a plan or selected Tasks with the cross agents. |
| [`cross-research`](../skills/cross-research/SKILL.md) | Answers a Research Request with sourced findings: standards, best practices, options, examples. Runs in a background Research Agent. |
| [`cross-prototype`](../skills/cross-prototype/SKILL.md) | Shows how something could look or work in small versions that really run. Asks before it builds, and keeps only your pick and a note, on a side branch. Adapted from Matt Pocock's `prototype`. |

**Interview skills**

| Skill | What it does | From |
|---|---|---|
| `grill-what` | Interviews you about what you want and what done means. Never asks how. | mine |
| `grill-how` | Interviews you about how an already-defined request should be done. Never asks what. | mine |
| `grill-non-negotiables` | Finds every requirement you will not compromise on and makes each measurable. | mine |
| `grill-what-with-docs`, `grill-how-with-docs` | The same interviews, also updating the glossary and ADRs as they go. | mine |
| `grill-with-docs`, `domain-modeling` | A general interview with docs, and glossary and ADR upkeep. | adapted from Matt Pocock |
| `grilling`, `grill_me` | The base interview skills. | Matt Pocock, unchanged, in [`third-party/matt_pocock`](../skills/third-party/matt_pocock) |

**Principles**

Every principle `/cross-plan` applies has a full entry, with a diagram and a bad and a good example, in [Principles](principles.md).

Short rules the other skills cite by name. Five are mine:

| Principle | Apply when |
|---|---|
| `principle-decompose-tasks` | Work is too large to verify in one pass: break it into modular pieces and mark what can run in parallel. |
| `principle-extensive-verification` | Changing a Verification Layer: every requirement, rule and example gets its own Check. |
| `principle-incremental-verification` | Work is built in pieces: every Check runs on its own, and each piece is checked the moment it exists. |
| `principle-never-weaken-a-check` | About to edit, delete or skip a Check: it may only change when the plan changes the behavior, and only to become stricter. |
| `principle-prefer-visual-verification` | Verifying user-facing behavior: drive the real surface and capture what the user would see. |

<details>
<summary>Twenty-four are adapted from pstack</summary>

`principle-attack-the-premise` · `principle-boundary-discipline` · `principle-build-the-lever` · `principle-encode-lessons-in-structure` · `principle-exhaust-the-design-space` · `principle-experience-first` · `principle-explain-the-number` · `principle-fix-root-causes` · `principle-foundational-thinking` · `principle-guard-the-context-window` · `principle-laziness-protocol` · `principle-make-operations-idempotent` · `principle-migrate-callers-then-delete-legacy-apis` · `principle-minimize-reader-load` · `principle-model-the-domain` · `principle-never-block-on-the-human` · `principle-outcome-oriented-execution` · `principle-prove-it-works` · `principle-redesign-from-first-principles` · `principle-separate-before-serializing-shared-state` · `principle-sequence-verifiable-units` · `principle-subtract-before-you-add` · `principle-test-behavior-not-implementation` · `principle-type-system-discipline`

</details>

**Other skills from pstack**

| Skill | What it does | State |
|---|---|---|
| `arena` | Several agents attempt the same task; the best is picked and the others' strong parts are grafted in. | pstack's current text, with its [Claude Code sheet](../skills/third-party/pstack/claude-code.md) |
| `architect` | Sketch the shape of a change before writing code. | shortened |
| `interrogate` | Adversaries try to break a change; only findings proven by a run survive. | adapted |
| `why` | A cited read on why code works the way it does. | adapted |
| `tdd` | Failing-test-first, when asked for. | adapted |
| `in-your-own-words` | Restate the user's goal before acting. | adapted |
| `create-verification-skill`, `maintain-verification-skill` | Build and maintain a per-project skill that drives the app the way a user does. | adapted |
| `blast-radius`, `sharpen` | Find what a change could break elsewhere; deepen a task and rewrite its prompt. | unchanged, in [`third-party/pstack`](../skills/third-party/pstack) |

Licences for third-party material are in [`skills/third-party/`](../skills/third-party).