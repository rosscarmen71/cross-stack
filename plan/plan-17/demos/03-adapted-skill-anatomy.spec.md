# Spec: Anatomy of an adapted skill

## Behaviors
- **Given** any skill or agent adapted from pstack, **when** its Markdown files are searched for `.mdc`, `generalPurpose`, `readonly`, `mcps/` or Cursor the product, and its scripts for Cursor paths or commands, **then** nothing is found. Ordinary code, such as TypeScript's `readonly`, does not count.
- **Given** any adapted skill or agent, **when** every skill, agent, principle and file it names is looked up, **then** each one exists in Cross_Skills or is built into Claude Code (`skill-creator`, `/code-review`, `/simplify`, `/run`, the Agent tool, AskUserQuestion, Claude Code's chat transcripts under `~/.claude/projects/`).
- **Given** any adapted skill and its pstack original, **when** the behaviors of the original are listed, **then** each one is present in the adapted skill.
- **Given** any adapted skill, **when** its text is compared with the `_Avoid_` lists in `GLOSSARY.md`, **then** it uses none of the words to avoid in the meaning the glossary gives.
- **Given** any adapted skill or agent, **when** its source's `ADAPTED.md` is read, **then** it has a row with its source path, version and commit.
- **Given** the repo's third-party credits, **when** they are read, **then** pstack's MIT License (© 2026 Lauren Tan) is there, with one line for each adapted skill and agent.
- **Given** a newer pstack commit, **when** the recorded commits are compared with it, **then** the skills whose pstack original changed since their recorded commit can be listed.

## Rules
- An agent's model comes from its role line in `~/.claude/rules/pstack-models.md`, or the skill's default when the line is missing.
- Agents are Claude Code agent types.

## Examples
| Input | Expected output |
|-------|-----------------|
| `grep -rn "generalPurpose\|\.mdc\|mcps/" <adapted skills>` | no matches |
| adapted `why` | has Steps 1–5, the investigator roster, the synthesizer, the Preserve / Change / Avoid / Risk list and its `references/` files |
| adapted `reflect` editing a skill | uses `skill-creator`, not Cursor's `create-skill` |
| adapted `recall` | reads transcripts from `~/.claude/projects/<project>/`, not `~/.cursor/projects/` |
| adapted `swarm` | says "Evidence", not "artifact" |

## Not shown in the demo
- The full rewritten text of any skill; the slides show excerpts.
