# Spec: Before and after

## Behaviors
- **Given** a request that names `standards` or `best-practices` in `Outputs:`, **when** it runs, **then** it is treated as `best-practice`.
- **Given** a human request where it is clear what the research is for, **when** it is typed, **then** no question is asked before starting, even when the kinds of research or what the user already knows were not stated.
- **Given** the user types `find-best-practice` or `research-options`, **then** it runs as its own skill and gives the same report `/cross-research` would for that piece.
- **Given** a run on a topic people could disagree about, **then** an extra agent on a different model from the Research Agent looks for camps that were missed, and its findings are link-checked like any other.
- **Given** a plain fact, **then** no extra camp-hunting agent runs.
- **Given** the user asked to save, **when** the report is saved to `research/`, **then** `git status` in the project does not list it, and no tracked file changed.

## Rules
- The kinds of research are exactly: `answer`, `options`, `best-practice`, `principles`, `explanation`, `examples`.
- The rules for trusting sources exist in exactly one file, and every research skill and playbook that needs them points to it rather than copying them.
- No research file sets a word limit.
- `find-best-practice` and `research-options` are locked skills, listed in the doors list with their one job.
- What stays the same: research runs in a background agent; a fresh agent opens every link; every source shows its kind and date; every finding has a confidence label; pasted notes are never sent word for word in a web search; "try it" ends with a yes-or-no offer of `/cross-prototype`; "teach me" is turned away; the answer, principles, explanation and examples kinds keep their search methods; nothing runs or offers research until the user says it is ready.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-research which way should my recipe app save photos?` | No question before starting |
| `/cross-research Request: … Outputs: standards` | A best-practice report |
| `research-options …, save it`, then `git status` | No `research/` entry listed |

## Not shown in the demo
- The text of the files themselves. The slides describe what changes for the user.
- The old tests that check the research agent's exact wording are updated to the new text.
