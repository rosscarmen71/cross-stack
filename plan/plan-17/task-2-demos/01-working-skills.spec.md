# Spec: Restore the working skills

## Behaviors
- **Given** Task 17.2 is done, **when** this is checked, **then** it holds: **S1, live:** in a clone of this repo, `/why why did the verification hook start blocking Verification Handlers?` cites `848cdc3` and `bfce77c` and PR #29, marks its guesses as inferences, and says what the record does not answer (Demo A).
- **Given** Task 17.2 is done, **when** this is checked, **then** it holds: **NN7:** every commit, PR, file and line cited in the S1 transcript exists and says what the answer claims.
- **Given** Task 17.2 is done, **when** this is checked, **then** it holds: All 17 missing and 11 partial rows for `why`, `architect` and `arena` in `plan/plan-17/demos/06-behavior-audit.html` are kept.
- **Given** Task 17.2 is done, **when** this is checked, **then** it holds: `skills/why/references/` and `skills/architect/references/` hold every file of pstack's matching folders.
- **Given** Task 17.2 is done, **when** this is checked, **then** it holds: `arena` picks a judge on a different Claude model from the parent when only Claude models are available.
- **Given** Task 17.2 is done, **when** this is checked, **then** it holds: `arena` and `create-verification-skill` no longer tell the agent to read `claude-code.md`.

## Rules
- **NN1:** a Judge lists each original's behaviors and finds none missing or partial, apart from the changes plan 17 approves.
- **NN2:** the Markdown has no Cursor-only instruction, and the scripts no Cursor path or command.
- **NN3:** every skill, agent or file named exists in this repo or in Claude Code, or is on plan 17's in-scope list. Task 17.10 checks that they all exist.
- The text uses no word in the sense `GLOSSARY.md` says to avoid.
- None of these skills has `disable-model-invocation: true`, so Claude can start them.
- **NN9:** Any of these skills that can commit, push, merge, delete or post has this line: "If you started this skill on your own, ask the user before you commit, push, merge, delete or post anything."
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Examples
| Input | Expected output |
|-------|-----------------|
| S1 | Cites `848cdc3`, `bfce77c` and PR #29, with at least one item under What We Don't Know |
| `/arena` with an Opus parent | The judge runs on Sonnet or Haiku |
| why: finding sources | list the available MCPs from this session's tools, whose names start with `mcp__`. |
| arena: the judge | The judge is never from the parent's family, as Phase A step 3 defines families. Opus, Sonnet and Haiku are different families. |
| architect: the models | use `opus` and `sonnet` |

## Not shown in the demo
- The slides show a few of the edited lines, not all of them. The "after" wording is an example: what must hold is its meaning and the rules above.
- How long a live run takes and what it costs.
