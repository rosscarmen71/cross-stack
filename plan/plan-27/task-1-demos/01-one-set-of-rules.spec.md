# Spec: One set of source rules

## Behaviors
- **Given** the Research Agent runs a narrow or broad part, **when** it reads that part's scope file, **then** the scope file sends it to `skills/cross-research/source-rules.md` for every shared step, and itself gives only the part ending and the distinct-source count.
- **Given** a part whose topic people could disagree about, or where the Research Agent is unsure, **when** every researcher has returned, **then** one fresh camp-hunter runs on Sonnet if the Research Agent runs on Opus and on Opus otherwise, gets only the researchers' claims, and returns missed camps and evidence against the claims, which then go through the Link Checker.
- **Given** a part about a plain fact that people could not disagree about, **then** no camp-hunter runs.
- **Given** sources disagree, **when** both sides could be right under different conditions, **then** they are shown as camps with the camp block. Otherwise they are a conflict, and the stronger side is named with a reason.
- **Given** a kind of research that stays in `/cross-research` (`answer`, `principles`, `explanation`, `examples`), **when** its section is written, **then** it follows `playbooks/templates/<kind>.md`, and shows any camps with the camp block.

## Rules
- `source-rules.md` holds: the project-facts step, the rewritten question, the researchers, numbering, the camp-hunter, the Link Checker and its verdicts, the 8 outcomes, sources, kinds, dates, old-source marking and confidence, the 2-independent-sources rule for any pick, the no-seller-only rule, the camp block, the TL;DR, the Link Checker line, Assumptions, and the checklist.
- Each of those rules' key sentences appears in exactly one file among `skills/cross-research/`, `skills/find-best-practice/` and `skills/research-options/`.
- `scope-narrow.md`: the part ends with `**What this means for your decision**`, and cites 3 to 6 distinct sources, or up to 10 when it shows camps. `scope-broad.md`: the part ends with `**Map of the field**`, and cites 8 to 15.
- No file under `skills/cross-research/` sets a word limit.
- The `## Steps` sections of `conjure-answer.md`, `conjure-principles.md`, `conjure-explanation.md` and `conjure-examples.md` are word for word as before this plan.
- The step that starts researchers names `principle-use-helpers-on-purpose`, and the steps that start the camp-hunter and the Link Checker name `principle-maker-never-has-the-last-word`.

## Examples
| Input | Expected output |
|-------|-----------------|
| `grep -l "≥ 2 independent sources" skills/cross-research skills/find-best-practice skills/research-options -r` | exactly one file |
| `grep -rn "words" skills/cross-research` for a word cap | no cap found |
| A part asking "Should several agents write code at once?" | the camp-hunter runs |
| A part asking "How many agents can Claude Code run at once?" | no camp-hunter |

## Not shown in the demo
- The full wording of `source-rules.md`. It is today's shared steps moved word for word, plus the three changes on slide 2.
- No research is run to test it.
