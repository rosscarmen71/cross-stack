# Recipe: adapting a pstack 0.15.36 skill for plan 22

Every agent that adapts a pstack skill for plan 22 follows this file. Do not edit anything in `plan/plan-22/run/`.

## The goal

Make the stack good at problem-solving the way pstack is, without the pstack plugin. Each pstack skill comes in, or is restored, with pstack 0.15.36's text kept line for line. Only the lines that can't work in Claude Code or in this stack change (decision record `docs/adr/0021-pstack-skills-are-edited-in-place-not-translated-at-run-time.md`).

## Tools

All paths are relative to the worktree root, `/Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-22`.

- `python3 plan/plan-22/run/pstack.py copy <name>` copies pstack's pristine files to the skill's destination. Add `--force` to overwrite a cut-down copy so you start again from pstack's text.
- `python3 plan/plan-22/run/pstack.py check <name> ...` runs every text rule below that a script can check. You are done only when it prints `0 failure(s)` for your names.
- `python3 plan/plan-22/run/pstack.py diff <name>` shows your changes against pstack. Every hunk must follow one rule below.
- `skills/third-party/pstack/claude-code.md` is the conversion table. Its Subagents section is the one pstack skills point to.
- The source is `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/`. Never edit it. Never take text from any other pstack version.

## What may change

Change a line only for one of these reasons. Leave every other line byte for byte as pstack has it, including punctuation and blank lines.

1. **Adapter line.** `[the Claude Code adapter](../../docs/harness/claude-code.md)` becomes `[the Claude Code adapter](../third-party/pstack/claude-code.md)`. In `agents/comment-sicko/AGENT.md` it is `../../skills/third-party/pstack/claude-code.md`. Keep the rest of that sentence.
2. **Subagents pointer.** "per the Subagents section of the **poteto-mode** skill" becomes "per the Subagents section of [the Claude Code adapter](../third-party/pstack/claude-code.md)". Any other pointer to poteto-mode's sections points to the matching place in `claude-code.md`, or to the principle skills it names.
3. **Cursor tool and field names**, translated with `claude-code.md`:
   - The `Task` tool is the `Agent` tool.
   - `subagent_type: generalPurpose` is `subagent_type: "general-purpose"`.
   - `readonly: true` is `subagent_type: "Explore"`, and the brief says "do not edit files".
   - `AskQuestion` is `AskUserQuestion`.
   - `run_in_background: true` is dropped, because agents run in the background already.
   - `environment: "cloud"` and Cursor cloud machines run locally, and the skill says so.
   - `.cursor/skills/` is `.claude/skills/`.
4. **Models.**
   - A Claude slug such as `claude-opus-5-5-xhigh` is written as a role value, `opus xhigh`.
   - A Grok slug such as `grok-4.7-xhigh-fast` is `sonnet` with the same effort, `sonnet xhigh`. Drop `-fast`.
   - Prefix-family rules (`claude-*`, `grok-*`, `composer-*`) become "Opus, Sonnet and Haiku each count as a different model".
   - `~/.cursor/rules/pstack-models.mdc` and `/setup-pstack`'s rule are `~/.claude/rules/pstack-models.md`. That file still overrides every default.
5. **Chat history.** Cursor's `~/.cursor/projects/<slug>/agent-transcripts/` is `~/.claude/projects/<slug>/<session>.jsonl`. The slug is the workspace path with each `/` and `.` changed to `-`. Subagent transcripts are in `<session>/subagents/`. Read only the current project's folder unless the user names another project.
6. **Left-out things.** Remove the clause that names any of these. Don't reword around it. The list is `setup-pstack`, `ketchup-video`, `statechart`, `create-formal-verification-skill`, `maintain-formal-verification-skill`, `poteto-help`, `automate-me`, `typescript-best-practices`, `make-bot-ui`, `poteto-mode` and its playbooks (such as `session-pickup`, babysit, shipping, opening-a-pr), `poteto-agent`, `control-ui`, `control-cli`, `deslop`, `cursor-team-kit`, `sharpen`, Bugbot, Cursor Automations. When a whole sentence exists only for the left-out thing, remove the sentence.
7. **Typed-only skills.** Only the user starts `why`, `correct`, `reflect`, `recall`, `bro`, `ketchup` and `teach`. No file outside a skill's own folder may tell an agent to start one. Where your Task's file says a skill reads commits and PRs itself in place of `why`, the agent runs read-only `git log`, `git show`, `git blame`, `gh pr list` and `gh pr view` itself. Elsewhere, remove the clause.
8. **Nothing reaches GitHub.** No pstack skill or agent pushes, opens a PR or merges. Remove such instructions, or turn them into a local commit where your Task says so. Reading PRs with `gh pr view` is fine.
9. **Glossary words.** Change a word `GLOSSARY.md` marks `_Avoid_` only where the pstack line uses it for the concept that glossary entry defines. pstack's own terms, such as `swarm`'s workers and lanes, stay.
10. **The deliberate differences** your Task names. Nothing else.

## Frontmatter

`pstack.py check` enforces who can start each skill.

- A skill that only the user starts, or that the user or a step starts, has `disable-model-invocation: true`.
- `unslop`, `technical-writing` and `benchmark-checklist` have no `disable-model-invocation` line.
- Every principle has `disable-model-invocation: true` and no `hooks:` line.

## Fences

- Edit only the files in your Task's file scope (the Road Map in `plan/plan-22.md`).
- Never edit the pstack plugin, `~/.claude/`, `plan/plan-22/run/`, `skills/third-party/pstack/claude-code.md` or `skills/third-party/pstack/ADAPTED.md`.
- Other agents are editing other folders of this worktree right now. Do not run `git add`, `git commit`, `git stash`, `git checkout`, `git reset` or `git clean`. The root agent commits. Read-only git commands are fine.
- Write no tests.

## Report

For every file, list each hunk of `pstack.py diff` with the rule number that allows it, one line each. Then paste the last line of `pstack.py check` for your names. List anything you could not make fit a rule, and anything in your Task file you could not do, with the reason.
