# Skills and agents adapted from pstack

Every skill and agent below comes from [pstack](https://github.com/cursor/plugins/tree/main/pstack) 0.15.36, marketplace commit `05b49176`, under the licence in [`THIRD_PARTY_LICENSE.md`](THIRD_PARTY_LICENSE.md). Decision record [0021](../../../docs/adr/0021-pstack-skills-are-edited-in-place-not-translated-at-run-time.md) says how they are adapted. pstack's text stays line for line. Only lines that name Cursor-only things, words `GLOSSARY.md` says to avoid, or things this stack does not include are changed, plus the deliberate differences in the Notes column. A clause that names a skill this stack does not include is removed.

Every skill keeps the line that points to [`claude-code.md`](claude-code.md), the table that turns Cursor names into Claude Code names. Its Subagents section is the one pstack skills point to. Where pstack's default model is Grok, the default here is Sonnet, and `~/.claude/rules/pstack-models.md` overrides it.

"Who starts it" says who can start the skill. "Only the user" means the user types it, and no skill tells an agent to start it. "The user or a step" means the user types it or a step of a skill names it, and Claude never starts it on its own. Both have `disable-model-invocation: true`. "Any agent" means an agent can start it when it judges it fits.

Every skill and agent below that is not a principle also has one added line, under its title, that reads `principle-work-like-a-professional` at its start (plan 23). Nothing else changes for it.

`plan/plan-22/run/pstack.py` copies the pristine files and checks the adapted ones. `pstack.py diff <name>` shows every change from pstack.

| Skill or agent | pstack path | Path here | Who starts it | Version | Notes |
| --- | --- | --- | --- | --- | --- |
| `how` | `skills/how` | `skills/how` | the user or a step | 0.15.36 (`05b49176`) |  |
| `why` | `skills/why` | `skills/why` | only the user | 0.15.36 (`05b49176`) |  |
| `correct` | `skills/correct` | `skills/correct` | only the user | 0.15.36 (`05b49176`) | Makes one local commit for each mistake. Pushes nothing and opens no PR. |
| `reflect` | `skills/reflect` | `skills/reflect` | only the user | 0.15.36 (`05b49176`) | Asks before adding to the project's GitHub issues. Edits a skill of this stack in place only after the user's yes and commits nothing. For a skill from elsewhere, shows the change and asks where to put it. Hands off to `skill-creator` where pstack used Cursor's `create-skill`. |
| `recall` | `skills/recall` | `skills/recall` | only the user | 0.15.36 (`05b49176`) | Reads related commits and PRs itself and never starts `why`. Reads only the current project's chats unless the user names another. |
| `bro` | `skills/bro` | `skills/bro` | only the user | 0.15.36 (`05b49176`) |  |
| `ketchup` | `skills/ketchup` | `skills/ketchup` | only the user | 0.15.36 (`05b49176`) |  |
| `teach` | `skills/teach` | `skills/teach` | only the user | 0.15.36 (`05b49176`) | 🟡 Uncertain: may change when `/cross-teach` is built. Reads related commits and PRs itself and never starts `why`. |
| `architect` | `skills/architect` | `skills/architect` | the user or a step | 0.15.36 (`05b49176`) | Always uses several designers on different models unless the change is really small. |
| `arena` | `skills/arena` | `skills/arena` | the user or a step | 0.15.36 (`05b49176`) |  |
| `interrogate` | `skills/interrogate` | `skills/interrogate` | the user or a step | 0.15.36 (`05b49176`) |  |
| `swarm` | `skills/swarm` | `skills/swarm` | the user or a step | 0.15.36 (`05b49176`) | Tells the user how many agents it starts and why before starting them. Runs locally where pstack used Cursor cloud machines. |
| `figure-it-out` | `skills/figure-it-out` | `skills/figure-it-out` | the user or a step | 0.15.36 (`05b49176`) |  |
| `show-me-your-work` | `skills/show-me-your-work` | `skills/show-me-your-work` | the user or a step | 0.15.36 (`05b49176`) | Reads only the current project's chats. |
| `no-comments` | `skills/no-comments` | `skills/no-comments` | the user or a step | 0.15.36 (`05b49176`) |  |
| `blast-radius` | `skills/blast-radius` | `skills/blast-radius` | the user or a step | 0.15.36 (`05b49176`) | Moved from `skills/third-party/pstack/blast-radius/`. Keeps its quick look at PRs and commits in place of `why`. |
| `unslop` | `skills/unslop` | `skills/unslop` | any agent | 0.15.36 (`05b49176`) |  |
| `technical-writing` | `skills/technical-writing` | `skills/technical-writing` | any agent | 0.15.36 (`05b49176`) |  |
| `benchmark-checklist` | `skills/benchmark-checklist` | `skills/benchmark-checklist` | any agent | 0.15.36 (`05b49176`) |  |
| `comment-sicko` | `agents/comment-sicko.md` | `agents/comment-sicko/AGENT.md` | agent | 0.15.36 (`05b49176`) | Reads related commits and PRs itself and never starts `why`. |
| `principle-attack-the-premise` | `skills/principle-attack-the-premise` | `skills/principle-attack-the-premise` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-boundary-discipline` | `skills/principle-boundary-discipline` | `skills/principle-boundary-discipline` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-build-the-lever` | `skills/principle-build-the-lever` | `skills/principle-build-the-lever` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-encode-lessons-in-structure` | `skills/principle-encode-lessons-in-structure` | `skills/principle-encode-lessons-in-structure` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-exhaust-the-design-space` | `skills/principle-exhaust-the-design-space` | `skills/principle-exhaust-the-design-space` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-experience-first` | `skills/principle-experience-first` | `skills/principle-experience-first` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-explain-the-number` | `skills/principle-explain-the-number` | `skills/principle-explain-the-number` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-fix-root-causes` | `skills/principle-fix-root-causes` | `skills/principle-fix-root-causes` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-foundational-thinking` | `skills/principle-foundational-thinking` | `skills/principle-foundational-thinking` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-guard-the-context-window` | `skills/principle-guard-the-context-window` | `skills/principle-guard-the-context-window` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-laziness-protocol` | `skills/principle-laziness-protocol` | `skills/principle-laziness-protocol` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-make-operations-idempotent` | `skills/principle-make-operations-idempotent` | `skills/principle-make-operations-idempotent` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-migrate-callers-then-delete-legacy-apis` | `skills/principle-migrate-callers-then-delete-legacy-apis` | `skills/principle-migrate-callers-then-delete-legacy-apis` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-minimize-reader-load` | `skills/principle-minimize-reader-load` | `skills/principle-minimize-reader-load` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-model-the-domain` | `skills/principle-model-the-domain` | `skills/principle-model-the-domain` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-never-block-on-the-human` | `skills/principle-never-block-on-the-human` | `skills/principle-never-block-on-the-human` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-outcome-oriented-execution` | `skills/principle-outcome-oriented-execution` | `skills/principle-outcome-oriented-execution` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-prove-it-works` | `skills/principle-prove-it-works` | `skills/principle-prove-it-works` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-redesign-from-first-principles` | `skills/principle-redesign-from-first-principles` | `skills/principle-redesign-from-first-principles` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-separate-before-serializing-shared-state` | `skills/principle-separate-before-serializing-shared-state` | `skills/principle-separate-before-serializing-shared-state` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-sequence-verifiable-units` | `skills/principle-sequence-verifiable-units` | `skills/principle-sequence-verifiable-units` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-subtract-before-you-add` | `skills/principle-subtract-before-you-add` | `skills/principle-subtract-before-you-add` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-test-behavior-not-implementation` | `skills/principle-test-behavior-not-implementation` | `skills/principle-test-behavior-not-implementation` | when a skill or step points to it | 0.15.36 (`05b49176`) |  |
| `principle-type-system-discipline` | `skills/principle-type-system-discipline` | `skills/principle-type-system-discipline` | when a skill or step points to it | 0.15.36 (`05b49176`) | Drops the pointer to `typescript-best-practices`, which this stack does not include. |
| `poteto-mode` | `skills/poteto-mode/SKILL.md` | `skills/cross-mode/SKILL.md` | the user (a door) | 0.15.36 (`05b49176`) | Keeps the Non-negotiables (as `## Working Rules`), Principles, Autonomy, Writing the reply and Comments sections, and adds `## Goal`, `## Start`, `## Always` and `## Where Each Request Goes`. The first-message trigger moves to `## Start`. `how` is skipped for a one-line change or code already studied in the chat. A question whose answer can be observed is tried in a throwaway script, not the Prototype playbook, and the full-autonomy sentences are removed (long jobs). `architect` is reached through `/cross-design`'s agent playbook, only when other parts depend on the arrangement. `swarm`, `arena` and `interrogate` are guidance the agent judges, not must-dos, and `swarm` tells the user how many agents first. `skill-creator` replaces Cursor's `create-skill`. The project's own `verify-<app>` skill, or driving the real thing directly, replaces Cursor's control skills. The `deslop` and `no-comments` bullets move to `playbooks/opening-a-pr.md`. The Babysit and Shipping bullets are removed (only the user merges; looking after a PR is a long job), and so is the Bugbot bullet (Cursor only). "Always pause" also covers publishing a security problem and anything else that can't be undone, and "Session overrides" is removed. The Principles list gains a **This stack** group. "Writing the reply" gains a picture bullet. The Subagents and Playbooks sections are not copied. |
| `poteto-mode investigation` | `skills/poteto-mode/playbooks/investigation.md` | `skills/cross-mode/playbooks/investigation.md` | a step of `/cross-mode` | 0.15.36 (`05b49176`) | Reads related commits and PRs itself and never starts `why`. The answer has a picture. When a change would follow, it says what the change would be and starts it only when the user asks. |
