#!/usr/bin/env python3
"""Write skills/third-party/pstack/ADAPTED.md from pstack.py's map."""
import pathlib

import pstack

START = {
    pstack.USER: "only the user",
    pstack.USER_OR_STEP: "the user or a step",
    pstack.ANY: "any agent",
    pstack.PRINCIPLE: "when a skill or step points to it",
    None: "agent",
}
NOTES = {
    "architect": "Always uses several designers on different models unless the change is really small.",
    "swarm": "Tells the user how many agents it starts and why before starting them. Runs locally where pstack used Cursor cloud machines.",
    "reflect": "Asks before adding to the project's GitHub issues. Edits a skill of this stack in place only after the user's yes and commits nothing. For a skill from elsewhere, shows the change and asks where to put it. Hands off to `skill-creator` where pstack used Cursor's `create-skill`.",
    "recall": "Reads related commits and PRs itself and never starts `why`. Reads only the current project's chats unless the user names another.",
    "teach": "🟡 Uncertain: may change when `/cross-teach` is built. Reads related commits and PRs itself and never starts `why`.",
    "comment-sicko": "Reads related commits and PRs itself and never starts `why`.",
    "blast-radius": "Moved from `skills/third-party/pstack/blast-radius/`. Keeps its quick look at PRs and commits in place of `why`.",
    "correct": "Makes one local commit for each mistake. Pushes nothing and opens no PR.",
    "show-me-your-work": "Reads only the current project's chats.",
    "principle-type-system-discipline": "Drops the pointer to `typescript-best-practices`, which this stack does not include.",
}

rows = [
    "| Skill or agent | pstack path | Path here | Who starts it | Version | Notes |",
    "| --- | --- | --- | --- | --- | --- |",
]
for name, (src, dst, cls, _task) in pstack.MAP.items():
    rows.append(f"| `{name}` | `{src}` | `{dst}` | {START[cls]} | 0.15.36 (`05b49176`) | {NOTES.get(name, '')} |")

BODY = """# Skills and agents adapted from pstack

Every skill and agent below comes from [pstack](https://github.com/cursor/plugins/tree/main/pstack) 0.15.36, marketplace commit `05b49176`, under the licence in [`THIRD_PARTY_LICENSE.md`](THIRD_PARTY_LICENSE.md). Decision record [0021](../../../docs/adr/0021-pstack-skills-are-edited-in-place-not-translated-at-run-time.md) says how they are adapted. pstack's text stays line for line. Only lines that name Cursor-only things, words `GLOSSARY.md` says to avoid, or things this stack does not include are changed, plus the deliberate differences in the Notes column. A clause that names a skill this stack does not include is removed.

Every skill keeps the line that points to [`claude-code.md`](claude-code.md), the table that turns Cursor names into Claude Code names. Its Subagents section is the one pstack skills point to. Where pstack's default model is Grok, the default here is Sonnet, and `~/.claude/rules/pstack-models.md` overrides it.

"Who starts it" says who can start the skill. "Only the user" means the user types it, and no skill tells an agent to start it. "The user or a step" means the user types it or a step of a skill names it, and Claude never starts it on its own. Both have `disable-model-invocation: true`. "Any agent" means an agent can start it when it judges it fits.

`plan/plan-22/run/pstack.py` copies the pristine files and checks the adapted ones. `pstack.py diff <name>` shows every change from pstack.

{rows}
"""

(pstack.ROOT / "skills/third-party/pstack/ADAPTED.md").write_text(BODY.format(rows="\n".join(rows)))
