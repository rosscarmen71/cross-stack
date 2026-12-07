# Spec: Problem-solving in action

## Behaviors
- **Given** a test project that is a clone of this repo, where Cross_Skills was installed with the README's Install steps and the pstack plugin is not installed, **when** the user runs `/why why did the verification hook start blocking Verification Handlers?` in Claude Code, **then** the skill builds a code anchor (file and line range, recent commits, PR bodies), starts one investigator per evidence source in parallel, starts one synthesizer, and answers with the sections What We Found, What We Can Reasonably Infer, What We Don't Know, Sources Consulted and Confidence Summary.
- **Given** the same project, **when** `/why` finds no tool for an evidence source (chat, observability, error tracking, analytics), **then** Sources Consulted lists that source as skipped with the reason "no MCP available".
- **Given** the `/why` question is a step before changing the code, **when** the answer is shown, **then** it ends with a Preserve / Change / Avoid / Risk list.
- **Given** the same project, **when** the user runs `/how how does /cross-execute hand a Task to a sub-agent?`, **then** the skill judges the question complex, starts 2–4 explorers in parallel and one explainer, and answers with Overview, Key Concepts, How It Works, Where Things Live and Gotchas. Every `file:line` reference in it opens to the line it describes.
- **Given** the same project, **when** the user runs `/correct the verification hook keeps refusing writes that are allowed`, **then** the skill names the mistake class and cites both past cases, `e66bbbb` and `bfce77c`, picks the highest level that works (architecture, then types, then a lint or check, then a test, then docs) and says why each higher level did not work, adds the guard, and shows it failing on the code from before one of those two fixes and passing on today's.
- **Given** any of these three runs, **when** an agent is started, **then** it is a Claude Code agent type, on the model set for its role in `~/.claude/rules/pstack-models.md` (or the skill's default when that line is missing).

## Rules
- No answer may cite a commit, PR, file or line that does not exist.
- `/why` keeps what was found, what is inferred and what is unknown in separate sections, and marks every inference as one.
- None of the three runs needs the pstack plugin, or any file outside Cross_Skills and the test project.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/why why did the verification hook start blocking Verification Handlers?` | Cites `848cdc3` and `bfce77c` (and `e66bbbb` as related history); at least one item under What We Don't Know; Sources Consulted has one line per evidence source |
| `/how how does /cross-execute hand a Task to a sub-agent?` | Steps reference `skills/cross-execute/SKILL.md` and `skills/cross-execute/playbooks/handle-task.md` with real line numbers |
| `/correct the verification hook keeps refusing writes that are allowed` | Cites `e66bbbb` and `bfce77c`, a chosen level with the reason, and a guard that fails on the code from before one of those fixes |

## Not shown in the demo
- The answers in the demo are mock text. The real wording, the number of explorers and which investigators find something will differ.
- How long a run takes and what it costs.
- The investigator, explorer and synthesizer prompt files (`references/…`) that the real skills load.
