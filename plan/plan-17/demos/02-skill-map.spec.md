# Spec: Before → after skill map

## Behaviors
- **Given** a fresh project and Claude Code with only Cross_Skills installed through the README's Install steps, **when** the user opens the skill list, **then** every in-scope skill is listed once: how, figure-it-out, blast-radius, correct, sharpen, swarm, reflect, recall, benchmark-checklist, statechart, create-formal-verification-skill, maintain-formal-verification-skill, show-me-your-work, teach, bro, ketchup, ketchup-video, unslop, technical-writing, no-comments, poteto-mode, control-ui, control-cli, deslop.
- **Given** the same setup, **when** the user lists the available agents, **then** `poteto-agent` and `comment-sicko` are there.
- **Given** the plan is done, **when** the installed Claude Code plugins are listed, **then** the pstack plugin is not among them, and no skill named `pstack:<name>` appears.
- **Given** the plan is done, **when** the user runs `/poteto-help`, `/setup-pstack`, `/automate-me`, `/typescript-best-practices` or `/make-bot-ui`, **then** Claude Code reports an unknown skill.
- **Given** the plan is done, **when** each of the 32 skills already in Cross_Skills from pstack is compared with its pstack original, **then** every behavior of the original is found in it.

## Rules
- Each Cursor thing pstack relied on is replaced as slide 7 shows: `control-ui`, `control-cli` and `deslop` adapted; `create-skill` → `skill-creator`; Bugbot → `/code-review`; Cursor transcripts → `~/.claude/projects/<project>/`; Task tool, AskQuestion, `.mdc` rules and grok models → the Agent tool, AskUserQuestion, `~/.claude/rules` and Claude models; cloud machines → run locally and say so, the Orchestrate playbook included.
- No skill name appears twice in Claude Code's skill list.
- No cross skill (`cross-plan`, `cross-execute`, `cross-research`, `cross-verification`, `cross-mode` and the others) calls or names an adapted pstack skill that it did not already name before this plan.
- `skills/cross-mode/` is unchanged.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/how how does X work?` in a fresh project | Runs the adapted `how` from Cross_Skills |
| `/why …` | Runs the full adapted `why` (Demo A, S1), not today's 7-line version |
| `/setup-pstack` | Unknown skill |

## Not shown in the demo
- Line counts on slide 5 include each skill's reference files and were measured on 2026-12-03; they show the size of the cuts, not a target.
