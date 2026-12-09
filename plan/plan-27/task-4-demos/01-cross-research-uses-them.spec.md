# Spec: /cross-research uses them

## Behaviors
- **Given** a human request where it is clear what the research is for, **when** `/cross-research` reads it, **then** it asks nothing, and infers the kinds of research.
- **Given** a human request where it is unclear what the research is for, **then** it asks exactly one question with 2 to 4 answers, and starts once answered.
- **Given** an agent caller, **then** it asks nothing and writes its assumptions down, as today.
- **Given** `Outputs: standards` or `Outputs: best-practices`, **then** the part's kind is `best-practice`.
- **Given** a part of kind `best-practice`, **then** item 5 of the brief lists `skills/find-best-practice/method.md` and `template.md`. Given a part of kind `options`, it lists `skills/research-options/method.md` and `template.md`. Every brief lists `skills/cross-research/source-rules.md` and one scope file per part.
- **Given** a request with both a best-practice and an options piece, **then** the options piece cites the best-practice findings as `Part <n>·F<k>`, and does not look them up again.
- **Given** `Save:` is `yes` or a folder, in a git project, **then** before the Research Agent starts, `research/` (or the given folder) is in `.git/info/exclude`, and no tracked file is changed.

## Rules
- The kinds are exactly `answer`, `options`, `best-practice`, `principles`, `explanation`, `examples`, with run order principles → best-practice → examples → options → explanation → answer.
- `playbooks/conjure-best-practices.md`, `conjure-standards.md` and `conjure-options.md` do not exist, and no file in `skills/` or `agents/` names them.
- Apart from the lines this Task lists, `SKILL.md` and `AGENT.md` are word for word as before this plan, with the lines added by plans 21, 23 and 24 kept.
- The "stays the same" lines of demo 4, slide 9 still hold in `SKILL.md` and `AGENT.md`.
- `test/plan_1`, `test/plan_5` and `test/helpers/research_report.py` pass, with only the expectations that pinned the old text changed.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-research which way should my recipe app save photos?` | No question. One `options` part |
| `/cross-research passkeys` | One question about what it is for |
| `/cross-research How do apps let people log in, and which should mine use?` | Two parts: best-practice, then options citing it |
| `/cross-research … Save: yes` in a git project | `.git/info/exclude` contains `research/` |

## Not shown in the demo
- No research is run to test it. Its behavior is checked against its text.
