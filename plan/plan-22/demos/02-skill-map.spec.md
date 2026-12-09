# Spec: The skill map

## Behaviors
- **Given** the stack installed from the README into an empty test home folder, **when** the installed skills and agents are listed, **then** each of these is there: `how`, `swarm`, `no-comments`, `blast-radius`, `show-me-your-work`, `figure-it-out`, `correct`, `reflect`, `recall`, `bro`, `ketchup`, `teach`, `benchmark-checklist`, `unslop`, `technical-writing`, the restored `why`, `architect`, `arena`, `interrogate` and 24 pstack principles, and the agent `comment-sicko`.
- **Given** the same install, **when** the skills are listed, **then** `sharpen` is not among them, and `~/.claude/skills/sharpen` no longer exists on the user's computer.
- **Given** a skill that only the user may start (`why`, `correct`, `reflect`, `recall`, `bro`, `ketchup`, `teach`), **when** an agent tries to start it, **then** it cannot.
- **Given** a skill that the user or a step may start (`how`, `swarm`, `arena`, `interrogate`, `architect`, `no-comments`, `blast-radius`, `show-me-your-work`, `figure-it-out`), **when** a chat in which the user typed no skill runs, **then** Claude does not start it by itself. **When** a step of a skill names it, **then** the agent can open it.
- **Given** `benchmark-checklist`, `unslop` or `technical-writing`, **when** an agent decides one fits, **then** it can start it without being told.
- **Given** a principle, **when** a skill or step points to it, **then** the agent reads it. **When** the user typed no skill, **then** no principle is read.
- **Given** `swarm` is about to start helpers, **then** it first tells the user how many and why.
- **Given** `reflect` has an idea for the task list, **then** it asks before adding it. **Given** it has a change to a skill, **then** it changes the skill in the user's folder only after their yes, and commits nothing.
- **Given** `recall`, `teach`, `comment-sicko` or step 2 of `skills/cross-execute/playbooks/bug-fix.md` needs history, **then** it reads the related commits and PRs itself, and never starts `why`.
- **Given** `architect`, **when** the change is not really small, **then** it uses several designers on different models.

## Rules
- Every skill keeps pstack 0.15.36's text line for line, except lines that name Cursor-only things, words `GLOSSARY.md` says to avoid, things that are left out, and the four deliberate differences.
- No skill or agent names a Cursor-only thing: `.mdc`, `generalPurpose`, `readonly`, `mcps/`, `AskQuestion`, Grok models, `~/.cursor`, Cursor cloud machines, `create-skill` or Bugbot.
- Every skill, agent, principle or file a skill names exists in the stack or is built into Claude Code.
- Where pstack's default model is Grok, the default is Sonnet. A line in `~/.claude/rules/pstack-models.md` overrides it.
- Opus, Sonnet and Haiku count as different models wherever a skill asks for a different one.
- No pstack skill pushes, opens a PR or merges. `/correct` makes one local commit for each mistake.
- The pstack plugin is not touched.
- `principle-redesign-from-first-principles` keeps "or feature".

## Examples
| Input | Expected output |
|-------|-----------------|
| `ls ~/.claude/skills` after the README install, in a test home | contains `how`, `correct`, `swarm`, …, and not `sharpen` |
| An agent tries to start `recall` | refused |
| Plain chat: "fix the typo" | no skill or principle starts |
| `/cross-execute` bug fix, step 2 | reads `git log` and PRs, no `why` |

## Not shown in the demo
- How a step that names a skill opens it while Claude can't start it by itself. That is a `how` decision.
- The exact text of each skill. Demo 3 lists what each restored copy gets back.
