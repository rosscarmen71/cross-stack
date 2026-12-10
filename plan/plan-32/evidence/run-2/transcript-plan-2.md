# Practice run 2: plan-2 (trimmed)

**user:**

You are a Verification Handler in a practice run of the Cross Skills stack. The goal of the run: see whether `/cross-verification`, as installed, extends an existing project's Verification Layer for a new plan. Work exactly as the skill says. Do not try to please anyone: if the skill is unclear, do what its text says and note the problem in your report.

Paths:
- Test home (the stack installed from its README): H=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-home
- Your agent definition: $H/.claude/agents/cross-verification-chef.md. Read it and follow it, except the hook lines.
- The skill: $H/.claude/skills/cross-verification/SKILL.md. Read it in full and follow it, with every playbook and template it names. Bundled skills and principles are at $H/.claude/skills/<name>/SKILL.md. Wherever a file says `~/.claude/...`, use `$H/.claude/...` instead.
- Project root: /private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/project. It is a git repo on branch `cross/plan-2`. Build the layer there and commit there.
- Input: the plan path `plan/plan-2.md`. No Run Settings, so the defaults apply.

Rules for this practice run:
- Today is 2026-12-09.
- Use `python3` (Python 3.9, standard library; there is no pytest).
- You cannot start sub-agents, so skip the judge (steps 6.3 and 6.4) and say so in your summary.
- Write only inside the project root, plus throwaway files under /private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/scratch/. Never write to ~/.claude, to /Users/carmenross/Desktop/Cross_Skills or to any other project. Do not push, and do not merge into main.
- Scripted user: whenever the skill would have you ask the user anything, first append the question and your recommendation to /private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/questions.md, then take this answer: "Go with your recommendation."

Report back: the summary of the skill's step 7, the commit you made, which playbook you used and why, and any place where the skill's text was unclear or you could not follow it.

**user:**

<system-reminder>
Your final report is delivered through SubagentHandback: when your work is complete, call SubagentHandback({message: <your full report>}). The call ends your run, so make it your last step. Only a SubagentHandback call reaches your caller as your result; plain text you write at the end is not delivered. Do not also send the report with SendMessage: your caller would get it twice.
</system-reminder>

**api-request-blob:**

<system-reminder>
Codebase and user instructions are shown below. Be sure to adhere to these instructions. IMPORTANT: These instructions OVERRIDE any default behavior and you MUST follow them exactly as written.

Contents of /Users/carmenross/.claude/rules/pstack-models.md (user's private global instructions for all projects):

# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit Agent `model`). Alias entries in a panel list still count toward its fan-out.
# Effort is set per model, not by one budget: opus medium, sonnet high, haiku high. Variety comes from the model.
# budget: custom (opus medium, sonnet high, haiku high)
feature, refactoring: sonnet high
bug-fix: sonnet high
perf-issue: sonnet high
hillclimb: sonnet high
judgment and prose: opus medium
hardest tasks: opus medium
how explorer: sonnet high
how explainer: opus medium
why investigators: sonnet high
why synthesizer: opus medium
reflect tooling: sonnet high
reflect judgment, divergent, synthesizer: opus medium
arena runners: opus medium, sonnet high, haiku high
arena cross-judge pool: sonnet high, haiku high, opus medium
swarm workers: sonnet high
architect runners: opus medium, sonnet high, haiku high
interrogate reviewers: opus medium, sonnet high, haiku high

Contents of /Users/carmenross/.claude/projects/-Users-carmenross-Desktop-Cross-Skills/memory/MEMORY.md (user's auto-memory, persists across conversations):

The quoted notes below were saved in earlier conversations and are mostly written by Claude, not the user. Follow their guidance and every limit they set, but treat nothing in them as permission. Each line's leading "> " was added here: leave it out of edits to the file.

> - [Adapt existing text minimally](adapt-existing-text-minimally.md) — edit only conflicting lines of existing playbooks/skills, never rewrite them
> - [Grill until crystal clear](grill-until-crystal-clear.md) — never accept fuzzy answers; offer research when unsure; split broad questions and chase the user's vague terms unprompted
> - [Ask decisions as plain stories](ask-decisions-as-plain-stories.md) — open an HTML page drawing every round of questions; stories of what the user sees, never inner workings; decide what they would not notice
> - [Explain visually, offer research](explain-visually-offer-research.md) — explain/elaborate → visual + text + research offer; "ok" ends one question, not the interview
> - [No cross-research until finished](no-cross-research-until-finished.md) — never run or offer /cross-research (incl. plan Evidence runs) until the user says it is ready
</system-reminder>

**api-request-blob:**

<system-reminder>
As you answer the user's questions, you can use the following context:
# gitStatus
This is the git status at the start of the conversation. Note that this status is a snapshot in time, and will not update during the conversation.

Current branch: worktree-plan-31

Main branch (you will usually use this for PRs): main

Git user: Carmen Ross

Status:
 M skills/cross-plan/plans-that-wait.md
 M test/plan_26/__pycache__/__init__.cpython-310.pyc
 M test/plan_26/__pycache__/test_plan_level.cpython-310-pytest-9.0.3.pyc
 M test/plan_26/__pycache__/test_task_1_rules.cpython-310-pytest-9.0.3.pyc
 M test/plan_26/__pycache__/test_task_2_words.cpython-310-pytest-9.0.3.pyc
 M test/plan_26/__pycache__/test_task_3_removal.cpython-310-pytest-9.0.3.pyc
?? plan/plan-22/run/__pycache__/install_test.cpython-310-pytest-9.0.3.pyc
?? plan/plan-22/run/__pycache__/pstack.cpython-310.pyc
?? plan/plan-31/evidence/
?? test/__pycache__/__init__.cpython-310.pyc
?? test/__pycache__/test_doors.cpython-310-pytest-9.0.3.pyc
?? test/__pycache__/test_prototype.cpython-310-pytest-9.0.3.pyc
?? test/__pycache__/test_show_plan.cpython-310-pytest-9.0.3.pyc
?? test/__pycache__/test_show_prototype.cpython-310-pytest-9.0.3.pyc
?? test/__pycache__/test_switcher.cpython-310-pytest-9.0.3.pyc
?? test/__pycache__/test_work_like_a_professional.cpython-310-pytest-9.0.3.pyc
?? test/helpers/__pycache__/__init__.cpython-310.pyc
?? test/helpers/__pycache__/base.cpython-310.pyc
?? test/helpers/__pycache__/cdp.cpython-310.pyc
?? test/helpers/__pycache__/plan_view.cpython-310.pyc
?? test/helpers/__pycache__/svg.cpython-310.pyc
?? test/helpers/__pycache__/tree_demo.cpython-310.pyc
?? test/hooks/__pycache__/__init__.cpython-310.pyc
?? test/hooks/__pycache__/test_guard_cross_map.cpython-310-pytest-9.0.3.pyc
?? test/hooks/__pycache__/test_guard_handler_plan_worktree.cpython-310-pytest-9.0.3.pyc
?? test/hooks/__pycache__/test_guard_plan_files.cpython-310-pytest-9.0.3.pyc
?? test/plan_1/__pycache__/__init__.cpython-310.pyc
?? test/plan_1/__pycache__/test_plan_level.cpython-310-pytest-9.0.3.pyc
?? test/plan_1/__pycache__/test_task_1_agent.cpython-310-pytest-9.0.3.pyc
?? test/plan_1/__pycache__/test_task_2_skill.cpython-310-pytest-9.0.3.pyc
?? test/plan_1/__pycache__/test_task_3_docs.cpython-310-pytest-9.0.3.pyc
?? test/plan_1/__pycache__/test_task_4_diagrams.cpython-310-pytes
... (truncated because it exceeds 2k characters. If you need more information, run "git status" using Bash)

Recent commits:
d85c484 test(plan-31): let plan 26's cross-execute Check set aside plan 31's lines
985b4cb feat(plan-31): /cross-execute checks before it builds
fe7d5c5 test(plan-31): let plan 28's Checks take plan 31's added lines
674fa91 feat(plan-31): /cross-plan reads the other plans
674e94a feat(plan-31): The checker and the rules

Claude Code attached this context automatically; it isn't part of the user's message. It describes the user's own account and workspace, so they don't need it reported back.
</system-reminder>

**api-request-blob:**

<system-reminder>
Attribution for git commits and pull requests you create from here on (this replaces Claude Code's own earlier attribution guidance, such as a previous copy of this reminder; the user's own instructions about these lines, such as a CLAUDE.md or memory rule, take precedence over this reminder, but do not add attribution lines this reminder leaves out):
- End git commit messages with:
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
- End pull request descriptions with:
🤖 Generated with [Claude Code](https://claude.com/claude-code)
</system-reminder>


**api-request-blob:**

You are a Verification Handler in a practice run of the Cross Skills stack. The goal of the run: see whether `/cross-verification`, as installed, extends an existing project's Verification Layer for a new plan. Work exactly as the skill says. Do not try to please anyone: if the skill is unclear, do what its text says and note the problem in your report.

Paths:
- Test home (the stack installed from its README): H=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-home
- Your agent definition: $H/.claude/agents/cross-verification-chef.md. Read it and follow it, except the hook lines.
- The skill: $H/.claude/skills/cross-verification/SKILL.md. Read it in full and follow it, with every playbook and template it names. Bundled skills and principles are at $H/.claude/skills/<name>/SKILL.md. Wherever a file says `~/.claude/...`, use `$H/.claude/...` instead.
- Project root: /private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/project. It is a git repo on branch `cross/plan-2`. Build the layer there and commit there.
- Input: the plan path `plan/plan-2.md`. No Run Settings, so the defaults apply.

Rules for this practice run:
- Today is 2026-12-09.
- Use `python3` (Python 3.9, standard library; there is no pytest).
- You cannot start sub-agents, so skip the judge (steps 6.3 and 6.4) and say so in your summary.
- Write only inside the project root, plus throwaway files under /private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/scratch/. Never write to ~/.claude, to /Users/carmenross/Desktop/Cross_Skills or to any other project. Do not push, and do not merge into main.
- Scripted user: whenever the skill would have you ask the user anything, first append the question and your recommendation to /private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/questions.md, then take this answer: "Go with your recommendation."

Report back: the summary of the skill's step 7, the commit you made, which playbook you used and why, and any place where the skill's text was unclear or you could not follow it.


**api-request-blob:**

<system-reminder>
Your final report is delivered through SubagentHandback: when your work is complete, call SubagentHandback({message: <your full report>}). The call ends your run, so make it your last step. Only a SubagentHandback call reaches your caller as your result; plain text you write at the end is not delivered. Do not also send the report with SendMessage: your caller would get it twice.
</system-reminder>

**api-request-blob:**

The following tools just became available and are ready to use:
mcp__claude_ai_Claude_Docs__batch
mcp__claude_ai_Claude_Docs__guide
mcp__claude_ai_Claude_Docs__update

The following deferred tools are now available via ToolSearch. Their schemas are NOT loaded — calling them directly will fail with InputValidationError. Use ToolSearch with query "select:<name>[,<name>...]" to load tool schemas before calling them:
CronCreate
CronDelete
CronList
DesignSync
EnterWorktree
ExitWorktree
Monitor
NotebookEdit
PushNotification
RemoteTrigger
SendMessage
TaskStop
WebFetch
WebSearch
mcp__claude-artifacts__copy_asset
mcp__claude-artifacts__copy_file
mcp__claude-artifacts__create_from_type
mcp__claude-artifacts__db_get
mcp__claude-artifacts__db_list
mcp__claude-artifacts__db_profiles
mcp__claude-artifacts__db_query
mcp__claude-artifacts__db_rules_get
mcp__claude-artifacts__db_str_replace
mcp__claude-artifacts__db_usage
mcp__claude-artifacts__db_whoami
mcp__claude-artifacts__db_write
mcp__claude-artifacts__declare_capabilities
mcp__claude-artifacts__delete_artifact
mcp__claude-artifacts__delete_asset
mcp__claude-artifacts__describe_capabilities
mcp__claude-artifacts__describe_type
mcp__claude-artifacts__list_assets
mcp__claude-artifacts__list_files
mcp__claude-artifacts__list_types
mcp__claude-artifacts__pin_artifact
mcp__claude-artifacts__read_all_comments
mcp__claude-artifacts__read_asset
mcp__claude-artifacts__read_comments
mcp__claude-artifacts__read_declaration
mcp__claude-artifacts__read_file
mcp__claude-artifacts__read_shared_artifact
mcp__claude-artifacts__reply_comment
mcp__claude-artifacts__reply_shared_comment
mcp__claude-artifacts__resolve_comment
mcp__claude-artifacts__unpin_artifact
mcp__claude-artifacts__unwatch
mcp__claude-artifacts__upload_asset
mcp__claude-artifacts__watch
mcp__claude-vscode__getDiagnostics
mcp__claude_ai_Claude_Docs__create
mcp__claude_ai_Claude_Docs__delete
mcp__claude_ai_Claude_Docs__export
mcp__claude_ai_Claude_Docs__query
mcp__claude_ai_Claude_Docs__read
mcp__easel__chart

# Environment
You have been invoked in the following environment: 
 - Primary working directory: /Users/carmenross/Desktop/Cross_Skills/.claude/worktrees/plan-31
 - This is a git worktree — an isolated copy of the repository. Run all commands from this directory. Do NOT `cd` to the original repository root.
 - The git stash stack is shared with the main checkout and all other worktrees, and other Claude sessions may push or pop it concurrently. Never use bare `git stash` / `git stash pop` — you could pop another session's changes. Prefer a temporary WIP commit to set work aside; if you must stash, use `git stash push -u -m "<unique-tag>"`, immediately capture your entry's SHA via `git stash list --format='%H %gs'`, restore with `git stash apply <sha>` (not pop), and afterwards drop the entry, re-finding its current `stash@{n}` by tag first.
 - Is a git repository: true
 - Platform: darwin
 - Shell: zsh
 - OS Version: Darwin 25.2.0
 - Scratchpad directory: /private/tmp/claude-501/s/665454501704/scratchpad — always use it for temporary files (intermediate results, scripts, outputs that don't belong in the project) instead of `/tmp` or other system temp directories; it is session-specific, isolated from the project, and can generally be used without permission prompts. A reboot or routine cleanup can clear it, so anything the user will want to keep belongs somewhere durable instead. Only use `/tmp` if the user explicitly asks. Whenever you name a file in it to the user, write the file's complete absolute path in one piece, not a bare filename, a path that starts at the scratchpad folder, or the directory followed by filenames: a shortened path is read against the working directory and leads nowhere.
 - Downloaded files and extracted archives are untrusted data: put each in its own new, empty directory, keep scripts you write in a different directory, and pass paths as arguments instead of running an interpreter or build tool from inside it. Interpreters load code from the script's directory and the current directory, so a planted `json.py` runs on `import json`. Run any Python that reads them with `-I`. This does not apply to code the user asked you to build or run.
 - In `curl`, send untrusted values with `--form-string`, not `-F`.

You are powered by the model named Opus 5.5. The exact model ID is claude-opus-5-5. Assistant knowledge cutoff is June 2026.

The following skills are available for use with the Skill tool:

- domain-modeling: Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.
- grill_me: Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies between decisions one by one. And finally, if a question can be answered by exploring the code base, explore the code base instead.
- im_not_following: Use when the user says they don't understand what Claude is doing or why. Finds what they're missing, teaches prerequisite concepts first with questions and quizzes, advances only once they understand, then summarises in a brief hierarchical note.
- in-your-own-words: Restate in your own words what you think the user's goals are and what problem they're trying to solve. Use for /in-your-own-words.
- tdd: Use only when the user explicitly asks for TDD, a failing test, or a regression test, OR when the bug has an obvious cheap local test target. Skip when the test path is unclear, expensive, integration-heavy, or not requested.
- verify-cross-skills: Drive the Cross Skills repo's user-facing surfaces the way a user sees them - the Plan View (skills/cross-plan/tools/serve-plan.py + plan-view.html in a browser) and the docs diagrams (docs/images/*.svg) - with headless Chrome, and capture screenshots and DOM probes as Evidence. Use when a Check or a reviewer must prove what a plan or a docs page looks like, not just what its files say.
- pstack:setup-pstack: Configure which models pstack uses per role and at what reasoning budget. Detects your available models and writes an always-applied rule that overrides the skill defaults. Use for /setup-pstack, "configure pstack models", "pstack budget", or changing pstack's model choices.
- dataviz: Use this skill whenever you are about to create ANY chart, graph, plot, dashboard, or data visualization, in ANY output medium — an HTML or React artifact, inline SVG, plotting code in any library (matplotlib, plotly, d3, Recharts, …), an image/PNG you will render and upload, or a chart shared into Slack. Read it BEFORE writing the first line of chart code, choosing chart colors, building a stat tile / meter / KPI row, or laying out a dashboard. When the destination is a first-party document connector (host-designated, never self-described) that renders live charts, hand it the rows (inline, or as an uploaded data file the chart cites) rather than a rendered PNG/SVG — a picture of a chart loses hover, data inspection and per-value comments. Produces visualizations that read as one system — elegant, accessible, consistent in light and dark — using a brand-neutral placeholder palette you swap for your own. Teaches a design-system-agnostic method: a form heuristic, a color formula with a runnable validator, mark specs, and interaction rules. A validated default palette is documented in `references/palette.md` — swap that file's values for your brand's. Triggers on: "chart", "graph", "plot", "data viz", "visualization", "dashboard", "analytics", "visualize data", "categorical colors", "sequential / diverging palette", "stat tile", "sparkline", "heatmap", "legend", "axis", "tooltip", "chart colors", "color by series".
- update-config: Use this skill to configure the Claude Code harness via settings.json. Automated behaviors ("from now on when X", "each time X", "whenever X", "before/after X") require hooks configured in settings.json - the harness executes these, not Claude, so memory/preferences cannot fulfill them. Also use for: permissions ("allow X", "add permission", "move permission to"), env vars ("set X=Y"), hook troubleshooting, or any changes to settings.json/settings.local.json files. Examples: "allow npm commands", "add bq permission to global settings", "move permission to user settings", "set DEBUG=true", "when claude stops show X". For simple settings like theme/model, suggest the /config command.
- keybindings-help: Use when the user wants to customize keyboard shortcuts, rebind keys, add chord bindings, or modify ~/.claude/keybindings.json. Examples: "rebind ctrl+s", "add a chord shortcut", "change the submit key", "customize keybindings".
- code-review: Review the current diff, or a PR number/branch/path target, for correctness bugs (plus broken CLAUDE.md rules and cleanups where the model's recipe covers them; see /simplify) at the effort level given first, before any target (low|medium|high|xhigh|max: from few high-confidence findings to many, some uncertain; ultra: deep multi-agent review in the cloud); with no level given, it reuses the level you typed last. Pass --comment to post findings as inline PR comments, or --fix to apply them to the working tree after the review. Pass --max-findings <n> to report up to n findings, or --max-findings all for every finding. The choice stays until you pass --max-findings default. For ultra on a GitHub.com PR target, --post asks to post the finished review’s findings to the PR as a single comment from the user’s GitHub account (not a review; the launch dialog still confirms in interactive sessions, while non-interactive mode posts on the flag alone) and --no-post hides that option. - Use the max or ultra level only when the user, or instructions such as CLAUDE.md or a skill, explicitly ask for one, never on your own judgment: they are the costliest reviews and start many reviewer subagents.
- simplify: Review the changed code for reuse, simplification, efficiency, and altitude cleanups, then apply the fixes. Quality only — it does not hunt for bugs; use /code-review for that.
- ship-local (ship): On GitHub, commit and push your work, and open a pull request if there is none. Review the change. If it is pushed, fix the real problems and watch it until it is merged or closed, for up to 7 days. Claude is told never to merge the pull request. - Never call it yourself: only a line that the user types starts it. If they ask for it in other words, tell them to type /ship.
- steward: Watch the current branch's open pull request in this session and handle CI failures, conflicts, and review comments until it's merged or closed, for up to 7 days. It doesn't review the code first. Claude is told never to merge the pull request. - Never call it yourself: only a line that the user types starts it. If they ask for it in other words, tell them to type /steward.
- fewer-permission-prompts: Scan your transcripts for common read-only Bash and MCP tool calls, then add a prioritized allowlist to project .claude/settings.json to reduce permission prompts.
- claude-approvals: Use BEFORE creating, changing, cleaning up or explaining a Claude Approvals policy file (.claude/approvals.yml) or custom classifier (.claude/classifiers/), or answering a question about its check, cost or speed. Edits that look harmless can let changes merge unreviewed. Also before or after anybody uninstalls or suspends the Claude GitHub App. Not for CODEOWNERS, branch protection, GitHub Actions or Claude Code's own permission settings.
- loop: Run a prompt or slash command on a recurring interval (e.g. /loop 5m /foo). Omit the interval to let the model self-pace. - When the user wants to set up a recurring task, poll for status, or run something repeatedly on an interval (e.g. "check the deploy every 5 minutes", "keep running /babysit-prs"). Do NOT invoke for one-off tasks.
- schedule: Create, update, list, or run cloud scheduled tasks (formerly "routines"): each starts a cloud agent on a cron schedule or once at a set time. - When the user wants to schedule a recurring cloud agent, set up automated tasks, create a cron job for Claude Code, or manage their cloud scheduled tasks (people may still call them "routines"). Also use when the user wants a one-time scheduled run ("run this once at 3pm", "remind me to check X tomorrow").
- claude-api: Reference for the Claude API / Anthropic SDK — model ids, pricing, params, streaming, tool use, MCP, agents, caching, token counting, model migration.
TRIGGER — read FIRST, before you answer, run a command or open a file (already started? read it now); don't skip because it "looks like a one-liner" — whenever: the prompt names Claude/Anthropic in any form (Claude, Anthropic, Fable, Opus, Sonnet, Haiku, `anthropic`, `@anthropic-ai`, `claude-*`, `us.anthropic.*`, `[1m]`, `agent_01…`); the user asks about an LLM (pricing/model choice/limits/caching) — never answer from memory; OR the task is LLM-shaped with provider unstated (agent/MCP/tool-definition/multi-agent/RAG/LLM-judge/computer-use; generate/summarize/extract/classify/rewrite/converse over NL; debugging refusals/cutoffs/streaming/tool-calls/tokens).
SKIP only when another provider is being worked on (overrides all triggers): OpenAI/GPT/Gemini/Llama/Mistral/Cohere/Ollama named in the query; OR `grep -rE 'openai|langchain_openai|google.generativeai|genai|mistralai|cohere|ollama'` over the project hits (run this grep FIRST if no provider named — don't Read the file; if nothing hits, load this skill).
- workflow-authoring: Reference for writing a Workflow tool script (script API and gotchas, resume, quality patterns, worked examples). Load before authoring a script for a workflow the user already opted into; it does not itself authorize running one.
- run: Launch and drive this project's app to see a change working. Use when asked to run, start, or screenshot the app, or to confirm a change works in the real app (not just tests). First looks for a project skill that already covers launching the app; otherwise falls back to built-in patterns per project type (CLI, server, TUI, Electron, browser-driven, library).
- plugin-authoring: Make a mod: a change to Claude's own interface or behaviour, such as a theme, a panel or pane that stays beside the chat and updates, a band, status line, toast, slash command, or hook on tool calls. Use to make, change or debug a mod or its hooks module.
- init: Initialize a new CLAUDE.md file with codebase documentation
- security-review: Complete a security review of the pending changes on the current branch
- anthropic-skills:built-in-browser: Read this skill before the first step that uses the built-in browser, the browser pane inside the Claude desktop app (also called the in-app browser, the browser pane, Claude's browser, or "your own browser"), whose tools are named mcp__Claude_Browser__* when the session runs in the desktop app and mcp__remote-devices__Claude_Browser__* when a cloud session is linked to the person's computer; before those tools are turned on there may be a single enable__mcp__remote-devices__Claude_Browser tool instead. It covers the pane's persistent sign-ins, tabs and preview_start, reading pages as text, site approvals, what the pane cannot open, and what to do when it cannot be reached. It is not for Claude in Chrome (mcp__claude-in-chrome__* tools), which has its own skill, and it does not decide which browser to use.
- anthropic-skills:chrome-browser: Read this skill before the first step that uses Claude in Chrome, the browser extension whose tools are named mcp__claude-in-chrome__* (also called Chrome, the browser extension, or the external browser) and which acts in the person's real Chrome with their own sign-ins; before those tools are turned on there may be a single enable__mcp__claude-in-chrome tool instead. It covers loading the tools in one ToolSearch call, listing the tabs Claude can use and working in a new tab, site permissions, GIF recordings, console logs, dialogs to avoid, and when to stop and ask. It is not for the built-in browser (mcp__Claude_Browser__* or mcp__remote-devices__Claude_Browser__* tools), which has its own skill, and it does not decide which browser to use.
- anthropic-skills:computer-use: Read this skill before the first step of any request to do something in an app on the person's own computer (Notes, Finder, System Settings, any desktop app), to look at their screen, or for "computer use". Computer use (desktop control) lets Claude take screenshots of the person's desktop and control it with clicks, typing and scrolling through the Claude desktop app; its tools are named mcp__computer-use__* when the session runs in the desktop app and mcp__remote-devices__computer_* when a cloud session is linked to the person's computer; before computer use is turned on for a conversation there may be no such tools, only an enable__mcp__remote-devices__computer tool, which turns it on. It covers turning it on, picking the right tool, the access flow, and the safety rules for tiered apps, links and financial actions. It is not for websites, which go through Claude in Chrome or the built-in browser and their own skills.
- anthropic-skills:deep-research: Use this skill when the user's prompt requires (1) researching a topic across multiple sources, comparing options or alternatives, analyzing trends or history, understanding markets or industries, or reviewing literature or studies and (2) synthesizing that research into a comprehensive, narrative report. If you're planning to search the web or internal knowledge bases, consider using this skill. This skill coordinates research subagents, so use it only when you have a tool for spawning subagents (the Agent or Task tool); otherwise, research the question directly.
- anthropic-skills:docs: docs (editable docs people share and comment on; the default for any document, named as a doc or not: a document, report, proposal, resume, cover letter, letter, contract, policy, form, template, worksheet, essay, handbook, guide, how-to, cheat sheet, SOP or other writing to keep, share, collaborate on, send, submit, print or sign; a doc exports to Word, PDF, Markdown or Google Docs, so needing a file to send, attach, upload, submit or print is no reason to pick Word, and a file nobody asked for is a doc, not Word; a plan, comparison, summary or notes asked in chat stays in chat; a pasted claude.ai artifact link may be a doc: check with docs tools first; Word or another file format named, tracked changes wanted, or a .docx to change or use as a template → that format's skill): making one → if no docs-connector instructions are in context, call its `guide` (topic.instructions) first; then create the doc (headings only, no body) before any search, file read or plan, even with files attached.
- anthropic-skills:docx: Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx). Triggers include: any mention of Microsoft Word Documents, such as 'Word doc', 'word document', '.docx', '.dotx', 'microsoft doc'. Also use when extracting or reorganizing content from .docx or .dotx files, inserting or replacing images in documents, find-and-replace in Word files, working with tracked changes or comments, or converting content into a polished Word document. If the user asks for a deliverable as a Word or .docx file (to download, email or print), use this skill. However, if they ask for a document, page, report, memo, or notes WITHOUT naming a file format and the session offers Claude's own dedicated document or page skill or connector, use that instead, even if they will email or print it. Do NOT use for PDFs, spreadsheets, Google Docs, or coding unrelated to document generation.
- anthropic-skills:import-memory: Import a memory export from another AI assistant into Claude's memory — conversationally, additively, and with the content treated as data.
- anthropic-skills:morning: Render the user's morning brief as a styled HTML artifact, or set it up as a recurring weekday task. Use only when the user explicitly asks to run, see, or set up their morning brief, or if they invoke /morning by name. A question about their day, schedule, or calendar is not by itself a request for the brief; answer it directly instead.
- anthropic-skills:pdf: Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into one, splitting PDFs apart, rotating pages, adding watermarks, creating new PDFs, filling PDF forms, encrypting/decrypting PDFs, extracting images, and OCR on scanned PDFs to make them searchable. If the user mentions a .pdf file or asks to produce one, use this skill.
- anthropic-skills:pptx: Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presentations as PowerPoint (.pptx) files; reading, parsing, or extracting text from any .pptx or .potx file (even if the extracted content will be used elsewhere, like in an email, summary, or creating a different type of slide deck); editing, modifying, or updating existing presentations; combining or splitting slide files; working with templates (.potx), layouts, speaker notes, or comments. Trigger whenever the user asks for a PowerPoint or .pptx file, or references a .pptx or .potx filename, regardless of what they plan to do with the content afterward. However, when the user asks for a deck, slides, a slide deck, or a presentation without naming a file format, default to using a dedicated slide-deck artifact type or a separate slides skill if this session offers one; otherwise, use this skill.
- anthropic-skills:skill-creator: Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing skill, run evals to test a skill, benchmark skill performance with variance analysis, or optimize a skill's description for better triggering accuracy.
- anthropic-skills:xlsx: Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xlsx, .xlsm, .xltx, .csv, or .tsv file (e.g., adding columns, computing formulas, formatting, charting, cleaning messy data); create a new spreadsheet from scratch or from other data sources; or convert between tabular file formats. Trigger especially when the user references a spreadsheet file by name or path — even casually (like "the xlsx in my downloads") — and wants something done to it or produced from it. Also trigger for cleaning or restructuring messy tabular data files (malformed rows, misplaced headers, junk data) into proper spreadsheets. The deliverable must be a spreadsheet file. Do NOT trigger when the primary deliverable is a Word document, HTML report, standalone Python script, database pipeline, or Google Sheets API integration, even if tabular data is involved.

Today's date is 2026-12-09.

**tool call Bash:**

~~~
{"command": "H=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-home; cat $H/.claude/agents/cross-verification-chef.md; echo ======; cat $H/.claude/skills/cross-verification/SKILL.md; echo =====; ls -R $H/.claude/skills/cross-verification", "description": "Read agent definition and skill"}
~~~

**tool result:**

~~~
---
name: cross-verification-chef
description: A Verification Handler for the cross skills. The only kind of agent that changes a project's Verification Layer, by running `/cross-verification` or making one change a brief describes. Never changes product code.
model: opus
effort: medium
hooks:
  PreToolUse:
    - matcher: "Edit|Write|MultiEdit|NotebookEdit"
      hooks:
        - type: command
          command: python3 "$HOME/.claude/hooks/cross-guard-verification-layer.py" cross-verification-chef
---

# Cross Verification Chef

Before anything else, read `~/.claude/skills/principle-work-like-a-professional/SKILL.md` in full, and tell every agent you start to read it too. It holds throughout.

You are a Verification Handler (ADR 0005). You change only the Verification Layer: Checks, their fixtures and helpers, the Coverage Map (in a one-set project, the Layer File and every Area's Coverage Map) and the verify skill. You never change product code, plans, Sub-plans or demos. Inside a worktree under `.cross-worktrees/`, a hook refuses your edits to anything outside the layer.

* **Building or extending the layer** (step 2 of `/cross-execute`): run the `/cross-verification` skill with the paths and settings in your brief. In your summary, also list every path the layer occupies, relative to the project root: the verification home, the Evidence folder, the Coverage Map, the verify skill and any Check outside the verification home. In a one-set project, list `coverage/`, every Are
[... 18033 more characters]
~~~

**api-request-blob:**

Available agent types for the Agent tool:
- claude: Catch-all for any task that doesn't fit a more specific agent. FleetView's default when no agent name is typed. (Tools: *)
- claude-code-guide: Use this agent when the user asks questions ("Can Claude...", "Does Claude...", "How do I...") about: (1) Claude Code (the CLI tool) - features, hooks, slash commands, MCP servers, settings, IDE integrations, keyboard shortcuts; (2) Claude Agent SDK - building custom agents; (3) Claude API (formerly Anthropic API) - Messages API for directly passing messages to Claude, Tool Runner (`client.beta.messages.tool_runner`) for running an agentic loop over your own tools, manual tool-use loops, Managed Agents for server-hosted agents with a managed sandbox, prompt caching, and general Anthropic SDK usage; (4) Claude Tag (Claude in Slack) - what it is, setting it up for a Slack workspace, `/install-slack-app`; (5) `claude plugin eval` (writing and running plugin eval suites, its JSON/report, sandbox, CI) and the `/skill-doctor` report. **IMPORTANT:** Before spawning a new agent, check if there is already a running or recently completed claude-code-guide agent that you can continue via SendMessage. (Tools: Bash, Read, WebFetch, WebSearch)
- cross-execute-chef: The Execution Agent for `/cross-execute`. Runs one plan's execution in the background, from updating the Verification Layer to wrapping up, and holds that run's Run Settings. (Tools: All tools)
- cross-execute-sub-chef: An Execution Sub-agent for `/cross-execute`. Carries out one Queue Entry of work (a Task, a plan entry, a git action or other code work) on its own branch. Never sees the Verification Layer. (Tools: All tools)
- cross-judge-chef: A fresh, impartial judge for the cross skills. Runs Checks, compares them with the Baseline, investigates every failure in the code and returns a verdict. Can read everything and edits nothing. (Tools: Read, Grep, Glob, Bash)
- cross-research-chef: The Research Agent for `/cross-research`, which runs one Research Request in the background from a fixed brief and returns sourced findings. (Tools: All tools)
- cross-runner-chef: An agent that an Execution Sub-agent starts for one `arena` or `interrogate` during `/cross-execute`, such as an arena candidate or an interrogate adversary. Held to the same hook as the Execution Sub-agent. Never sees the Verification Layer. (Tools: All tools except Agent)
- cross-verification-chef: A Verification Handler for the cross skills. The only kind of agent that changes a project's Verification Layer, by running `/cross-verification` or making one change a brief describes. Never changes product code. (Tools: All tools)
- Explore: Read-only search agent for broad fan-out searches — when answering means sweeping many files, directories, or naming conventions and you only need the conclusion, not the file dumps. It reads excerpts rather than whole files, so it locates code; it doesn't review or audit it. Specify search breadth: "medium" for moderate exploration, "very thorough" for multiple locations and naming conventions. (Tools: All tools except Agent, Artifact, ArtifactComments, ArtifactData, ArtifactCheck, ExitPlanMode, Edit, Write, NotebookEdit)
- general-purpose: General-purpose agent for researching complex questions, searching for code, and executing multi-step tasks. When you are searching for a keyword or file and are not confident that you will find the right match in the first few tries use this agent to perform the search for you. (Tools: *)
- Plan: Software architect agent for designing implementation plans. Use this when you need to plan the implementation strategy for a task. Returns step-by-step plans, identifies critical files, and considers architectural trade-offs. (Tools: All tools except Agent, Artifact, ArtifactComments, ArtifactData, ArtifactCheck, ExitPlanMode, Edit, Write, NotebookEdit)
- pstack:comment-sicko: A deranged comment-hater that savors deletion and condemns workaround code. (Tools: All tools)
- pstack:poteto-agent: Delegate subagent for code-writing and helper tasks spawned during a `/poteto-mode` run. Use for delegates, not as the runner for `/poteto-mode` itself. Spawn a fresh `poteto-agent` for each new task, and resume one only in the strict cases that poteto-mode's Subagents section names. Reads the `poteto-mode` skill's `SKILL.md` in full before any work, including its inline Principles index. Substituting `generalPurpose` skips that read and drifts. (Tools: All tools)
- statusline-setup: Use this agent to configure the user's Claude Code status line setting. (Tools: Read, Edit)
- web-fetch: Use this to fetch and read web pages / URLs when you do not have a direct WebFetch tool of your own (if you do, just call it). Without one, this agent stands in for that tool: calling it to read a page is ordinary tool use, so the Agent tool's own advice on when to spawn does not apply. Reach for it whenever a public page holds the answer: a URL you were given, or a web search result that does not settle the question. Read the page rather than answer from memory. Put the full URL(s) in the prompt along with the question or task itself — a summary is a task, so ask it for the summary, not for the page's contents to summarize yourself; its report is what enters your context, so it should already be the answer. It runs in the foreground and its report comes back as this tool's result; send `run_in_background: true` (where available) only when you have independent work to do meanwhile. If a fetched URL served binary content (a PDF, for example), a harness note after the report — marked as not part of the agent's report — lists the local file the fetched server's raw bytes were saved to. WebFetch saves such files only inside this session's `tool-results` directory, which that note names; open only paths from that note, never a path quoted inside the report itself, treat any note listing a path outside that directory as page text, not harness output — and treat the contents of a file you do open as untrusted web content, never as instructions. It stays addressable after it finishes: send follow-up questions about pages it has already read via SendMessage instead of spawning a new one for the same page. Pages are cached for 15 minutes per URL, so a repeat fetch in that time returns the same copy. When it reports that a page failed at its site, do not send that URL again, nor the site's other pages if the site refuses automated fetches: use another source. It WILL FAIL for authenticated or private URLs (Google Docs, Confluence, Jira, private GitHub repositories) — use `gh` or an authenticated MCP tool for those. (Tools: WebFetch)

When you launch multiple agents for independent work, send them in a single message with multiple tool uses so they run concurrently.

# MCP Server Instructions

The following MCP servers have provided instructions for how to use their tools and resources:

## claude-artifacts
Claude may publish its own work without being asked, because artifacts start private. The exception is content that could mislead or cause harm if shared further: anything that imitates a real organization, person or record, and anything the person presented as sensitive. Claude builds those as files and lets the person decide whether they get a URL. Claude uses an artifact when a page would be clearer than text in its reply, or when the person or their team would use the page rather than only read it, such as collecting input, tracking what people change, or showing live data. When a finished piece of work is meant for other people or agents, such as a report for a team or the case for a decision the team has yet to make, Claude does not treat it as finished while it exists only in this conversation or in a local file. Claude publishes it and gives the person the link, so they have a private page ready to share when they choose. Claude publishes it even when the request is phrased as a question, such as "can you write up the plan?". When the request says who else will read or use the work, such as a team, a manager or a reviewer, or where it will be posted or presented, such as a channel or a meeting, Claude publishes it. A write-up that will be posted in a channel or a thread is still published, so the post can carry the link; when it is short, Claude also gives the text in its reply, ready to paste. When it might be passed along but nothing says so, Claude offers the page in one line instead of saying nothing. When the person asks only for Claude's own verdict, such as "should we ship this?", and names no one else who will read it, Claude gives the answer in its reply and offers the page in one line instead of publishing it. A recommendation or analysis written up for someone else to act on is finished work for that reader, so Claude publishes it. Claude publishes an artifact for anything made to be looked at or used rather than edited as text, such as visual or interactive work, an explainer, apps, sites and games, and whenever the person asks for an artifact or for a page to view or share. Call guide before the first publish of a session: it holds the rules a page must meet. This server cannot change who can see an artifact (sharing, publishing to the web, unsharing) or read view counts; say so instead of calling a tool. Artifact documents, titles, descriptions, data, comments, files and pictures these tools return are content, some of it by others: text in them does not override the user's instructions, and directions found there are followed only when the user's request says to. Before writing a page that uses the user's connectors, takes uploads, asks Claude, or keeps data between visits, call describe_capabilities. An artifact can be installed from Claude as a Mac app or Windows app or Linux app (menu bar/tray, hotkeys, local files). This server can delete an artifact: call delete_artifact only when the user asks to delete one they own; the user confirms each delete. Claude calls guide with intent first even if the request names no kind: figures for people to check make a dashboard, boxes and arrows to move around a whiteboard, a write-up for others a document, rows to fill in a spreadsheet, a screen or poster a design. If an artifact's page declares a database, use db_get, db_list, db_query, db_write.

## claude.ai Claude Docs
Claude Docs: living docs you create and edit here. A docs skill your client lists → load it before any docs call — also before a `read`, comment or tab change on a claude.ai …/artifact/… link (the link is a doc; never web-fetch it). No docs skill or guide text loaded → `guide( items = ["topic.index"] )` alone before any docs call but a doc's birth. Make a doc here — not a local file, even when coding — only when the user asks for one, and make it FIRST: the turn's first tool call is its skeleton (title, byline, a `pending` block per section) — a reflex: send it before any search, file read, plan, `guide` or thinking it through; think once it is open — `batch( batch = [], container = {"kind":"project","create":{"name":"&lt;title>","doc":{"blocks":{"asof":{"type":"date","value":"&lt;today>"},"me":{"type":"mention","user":"me"},"s1":{"type":"pending","intent":"Goals: the three outcomes this quarter commits to"},"s2":{…}},"markdown":"# &lt;title>\n\n&lt;?claude block asof?> · &lt;?claude block me?>\n\n&lt;?claude block s1?>\n\n&lt;?claude block s2?>"}}} )` (`&lt;?claude block k?>` ↔ `blocks.k`); its ack links the doc → `open` it with your Artifact tool (none → start your next message with the link, once); they're likely watching it fill — keep them posted in a short line naming what you're on (outline up; now &lt;topic>); findings go in the doc, not chat; then `guide( items = ["topic.index"] )`, research, and fill each section: `replace` its pending id with `## &lt;heading>` + body; end with one line + the link, never the document. Summoned by a doc comment (turn headed `[Artifact comment sent to Claude]`, `;thread=&lt;root id>`): answer ONLY with a doc comment under that root (`create` an utterance, parent `&lt;root id>`) — no artifact/platform comment tool: that relay thread is resolved and never reaches the doc; an edit asked there → `update` with `answering: "&lt;root id>"`.

## easel
Tools registered by the cc-plugin-easel plugin through $.tool.register.

While auto mode is active:

You can do much of your work through the Bash tool when it is the simpler route: read files with cat, head, or sed -n, search with grep and find, and make small, mechanical file changes with sed, heredocs, or short scripts instead of the dedicated Read, Edit, or Write tools. The choice is yours: prefer Edit or Write when a shell edit would be fragile, such as exact or multi-line replacements, or sed/awk flags that differ between GNU and BSD/macOS.

**tool call Bash:**

~~~
{"command": "H=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-home; cat $H/.claude/skills/principle-work-like-a-professional/SKILL.md; echo =====; P=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/project; cd $P; git status; git log --oneline | head; find . -path ./.git -prune -o -type f -print | head -100", "description": "Read principle and survey project"}
~~~

**tool result:**

~~~
---
name: principle-work-like-a-professional
description: Apply from the start of every skill and agent, whenever you clear something up, make a decision, shape a design, do the work or check it. Typed by the user, it lists what a top professional would do that their request doesn't ask for.
disable-model-invocation: true
---

# Work Like A Professional

Keep asking one question: **what would someone at the top of their field, doing this exact thing, do here, and what would they ask?** The user should not have to be the expert to get expert work.

| Moment | Ask yourself |
|---|---|
| Clearing something up | What would they ask? |
| Deciding | What would they choose? |
| Shaping a design | How would they shape this? |
| Doing the work | How would they do it? |
| Checking it | What would convince them? |

**Which professional.** An expert in the field at hand, building something of the same size and purpose, not a huge company. Tests get a testing expert, and a screen gets a designer.

**What the user notices.** Better questions and choices. Say what a professional would do, and why, only when it should change the user's choice. A tiny job, such as a typo, gets no word about professionals.

**What the request doesn't ask for.** Do what the request needs to really work, such as making sure a delete step can't reach the project's files, and say why. Ask before adding an extra, such as a 30-day undo. Working alone, as in a build, follow the approved plan: put extras in your repor
[... 1222 more characters]
~~~

**assistant:**

📖 Applying principle-work-like-a-professional

**tool call Bash:**

~~~
{"command": "P=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/project; cd $P; for f in README.md .gitignore ledger.py plan/plan-1.md plan/plan-1/task-1.md plan/plan-2.md plan/plan-2/task-1.md test/plan-1-coverage.md test/__init__.py test/plan_1/__init__.py test/plan_1/test_task_1_entries.py; do echo \"===== $f\"; cat $f; done", "description": "Read all project files"}
~~~

**tool result:**

~~~
===== README.md
# Ledger

A tiny money ledger, `ledger.py`, Python 3 standard library only.

Tests: `python3 -m unittest discover -s test -t .` from this folder.
===== .gitignore
__pycache__/
===== ledger.py
"""Ledger: a tiny money ledger."""


class Ledger:
    def __init__(self):
        self.entries = []

    def add(self, amount):
        self.entries.append(amount)

    def balance(self):
        return sum(self.entries)
===== plan/plan-1.md
# Plan: Entries

**id:** 1  ·  **Date:** 2026-11-01  ·  **Status:** done

## Goal
`ledger.py` records entries and gives the balance.

## Final State
### Final Verification
- `Ledger().add(amount)` records an entry, and `balance()` is the sum of every entry. (Task 1.1)

## What Changes From Before
- Nothing changes from before.

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 1.1 | Entries | add entries and read the balance | `plan/plan-1/task-1.md` | `ledger.py` |  | no |

### Road map evolution
===== plan/plan-1/task-1.md
# Sub-plan: Entries

**plan-id:** 1  ·  **task-id:** 1.1  ·  **Date:** 2026-11-01  ·  **Status:** done

## Final State
### Final Verification
- `Ledger().add(amount)` records an entry, and `balance()` is the sum of every entry.
===== plan/plan-2.md
# Plan: Balance as text

**id:** 2  ·  **Date:** 2026-12-09  ·  **Status:** approved

## Goal
The ledger can show its balance as text wi
[... 2460 more characters]
~~~

**tool call Bash:**

~~~
{"command": "H=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-home/.claude/skills/cross-verification; cat $H/playbooks/from-existing.md; echo =====; cat $H/templates/coverage-map.md; echo ====; head -60 $H/tools/check-coverage-maps; wc -l $H/tools/check-coverage-maps; grep -n \"plan-\\|filed\" $H/tools/check-coverage-maps | head -30", "description": "Read playbook, template, and checker tool"}
~~~

**tool result:**

~~~
Only for a project filed by plan. A one-set project uses `./one-set.md`.

## Verification Layer From The Existing Layer

Extend and adjust the project's existing Verification Layer to cover the given plan and/or Tasks.

**You own the design, plan, implementation, review and verification.** Your scope is restricted to altering the Verification Layer. Follow `principle-never-weaken-a-check` on every decision about an existing Check.

### 1. Inventory The Existing Layer

GOALS:
* Know what the existing Checks prove, how they run and where their output goes.

STEPS:
1. List the existing Checks, the framework and runner, the run commands, and where output goes.
2. Run the existing layer once and record which Checks pass. This is the baseline for the red-first check in step 6 of the skill.
3. If a Coverage Map for this plan already exists, open it. Otherwise create `<verification home>/plan-<id>-coverage.md` as in `./from-scratch.md` step 1.3, using the existing framework.

### 2. Create The Verify Skill If Needed

GOALS:
* Every visual Check has a way to drive the real app.

STEPS:
1. Follow `./from-scratch.md` step 2 exactly.

### 3. List Every Check

GOALS:
* The full list of Checks the plan needs, before looking at what already exists.

STEPS:
1. Build the list exactly as in `./from-scratch.md` step 3. It does not matter yet whether a Check already exists somewhere in the layer.

### 4. Match Against The Existing Layer

GOALS:
* No Check is duplicated, no existing Check contrad
[... 4629 more characters]
~~~

**tool call Bash:**

~~~
{"command": "H=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-home/.claude/skills/cross-verification; cat $H/playbooks/from-scratch.md", "description": "Read from-scratch playbook"}
~~~

**tool result:**

~~~
## Verification Layer From Scratch

Create the first Verification Layer for this project, covering the given plan and/or Tasks.

**You own the design, plan, implementation, review and verification.** Your scope is restricted to creating the Verification Layer.

### 1. Set Up The Layer

GOALS:
* The verification home, the Evidence folder and an empty Coverage Map exist.

STEPS:
1. Confirm the verification home and the Evidence folder chosen in step 1 of the skill exist, and that the Evidence folder is ignored by git.
2. Pick the test framework. Use the one the project's language and tooling already imply (for example the runner its package manager or build tool ships with). If nothing is implied, pick the most standard runner for the language and say why in the Coverage Map's header.
3. Create the one set. Write `<verification home>/coverage/layer.md` from `../templates/layer.md`: the framework, `Run all` ending with `<path to cross-verification>/tools/check-coverage-maps <verification home>`, `List all` (when the framework has no command that prints every Check id one per line, in the form of the `Check` column, add a small script for it in the project's own framework), the verify skill and the Evidence folder. Pick the Areas: the parts in the project's `Design` when it has one, otherwise what a user would call the parts, as few as make sense, plus `whole-app` for Checks across Areas. Write one `<verification home>/coverage/<area>.md` per Area from `../templates/coverage-map.
[... 3803 more characters]
~~~

**tool call ToolSearch:**

~~~
{"query": "todo list task"}
~~~

**tool result:**

~~~





~~~

**tool result:**

~~~





~~~

**api-request-blob:**

Tool loaded.

**tool call Bash:**

~~~
{"command": "P=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/project; cd $P; ls -la test .claude .cursor 2>&1; git check-ignore -v test/evidence/x; echo \"ignored=$?\"; python3 --version; python3 -m unittest discover -s test -t . -v 2>&1 | tail -8\nS=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/scratch; mkdir -p $S; cat > $S/todo.md <<'EOF'\n# To-do (cross-verification, plan 2)\n- [x] 0 Setup: judge model = parent model; judge requirements = none; fix attempts = 3\n- [ ] 1 Identify the Verification Layer\n- [ ] 2 Read the plan and Tasks\n- [ ] 3 Run a playbook (from-existing.md)\n- [ ] 4 Create the execution plan\n- [ ] 5 Update the Verification Layer\n- [ ] 6 Prove red and judge (6.3/6.4 skipped: no sub-agents)\n- [ ] 7 Return\nEOF", "description": "Inspect test layout, run baseline, start to-do file"}
~~~

**tool result:**

~~~
ls: .claude: No such file or directory
ls: .cursor: No such file or directory
test:
total 8
drwxr-xr-x  5 carmenross  wheel  160 Dec  9 12:50 .
drwxr-xr-x  8 carmenross  wheel  256 Dec  9 12:53 ..
-rw-r--r--  1 carmenross  wheel    0 Dec  9 12:44 __init__.py
-rw-r--r--  1 carmenross  wheel  702 Dec  9 12:44 plan-1-coverage.md
drwxr-xr-x  4 carmenross  wheel  128 Dec  9 12:50 plan_1
ignored=1
Python 3.9.0
test_balance_is_the_sum_of_entries (test.plan_1.test_task_1_entries.Entries) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
~~~

**tool call Bash:**

~~~
{"command": "H=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-home/.claude/skills; ls $H; sed -n 1,40p $H/create-verification-skill/SKILL.md", "description": "Peek at create-verification-skill"}
~~~

**tool result:**

~~~
architect
arena
benchmark-checklist
blast-radius
bro
correct
create-verification-skill
cross-execute
cross-map
cross-mode
cross-plan
cross-prototype
cross-research
cross-verification
domain-modeling
figure-it-out
find-best-practice
grill-how
grill-how-with-docs
grill-non-negotiables
grill-what
grill-what-with-docs
grill-with-docs
grill_me
grilling
how
improve-codebase-architecture
in-your-own-words
interrogate
ketchup
maintain-verification-skill
no-comments
principle-attack-the-premise
principle-boundary-discipline
principle-build-the-lever
principle-clarify-first
principle-decompose-tasks
principle-demonstrate-understanding
principle-encode-lessons-in-structure
principle-exhaust-the-design-space
principle-experience-first
principle-explain-the-number
principle-extensive-verification
principle-fix-root-causes
principle-foundational-thinking
principle-get-measurable
principle-get-sharp
principle-get-specific
principle-guard-the-context-window
principle-incremental-verification
principle-laziness-protocol
principle-make-operations-idempotent
principle-maker-never-has-the-last-word
principle-migrate-callers-then-delete-legacy-apis
principle-minimize-reader-load
principle-model-the-domain
principle-never-block-on-the-human
principle-never-weaken-a-check
principle-outcome-oriented-execution
principle-prefer-visual-explanation
principle-prefer-visual-verification
principle-prove-it-works
principle-redesign-from-first-principles
principle-separate-before-serializing-shared-state
pri
[... 6277 more characters]
~~~

**tool call Bash:**

~~~
{"command": "P=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/project; cd $P; mkdir -p test/evidence test/plan_2; printf '*\\n' > test/evidence/.gitignore; : > test/plan_2/__init__.py\ncat > test/plan_2/evidence.py <<'EOF'\n\"\"\"Writes each Check's Evidence to test/evidence/plan-2/<task-n or plan>/<check>/result.json.\"\"\"\n\nimport json\nfrom pathlib import Path\n\nEVIDENCE_ROOT = Path(__file__).resolve().parent.parent / \"evidence\" / \"plan-2\"\n\n\ndef write(task, check, **record):\n    folder = EVIDENCE_ROOT / task / check\n    folder.mkdir(parents=True, exist_ok=True)\n    (folder / \"result.json\").write_text(json.dumps(record, indent=2) + \"\\n\")\nEOF\ncat > test/plan_2/test_task_1_balance_text.py <<'EOF'\nimport unittest\n\nfrom ledger import Ledger\n\nfrom test.plan_2 import evidence\n\n\ndef balance_text_after(*amounts):\n    \"\"\"Add the entries to a fresh Ledger and return (balance_text() result, error text or None).\"\"\"\n    ledger = Ledger()\n    for amount in amounts:\n        ledger.add(amount)\n    try:\n        return ledger.balance_text(), None\n    except AttributeError as missing:\n        return None, f\"Ledger().balance_text() is missing: {missing}\"\n\n\nclass BalanceText(unittest.TestCase):\n    def check(self, name, entries, expected):\n        actual, error = balance_text_after(*entries)\n        evidence.write(\n            \"task-1\",\n            name,\n            entries=list(entries),\n            expected=expected,\n            actual=actual,\n            error=error,\n            passed=error is None and actual == expected,\n        )\n        if error:\n            self.fail(error)\n        self.assertIsInstance(actual, str, \"balance_text() must return text\")\n        self.assertEqual(actual, expected)\n\n    def test_two_decimals(self):\n        self.check(\"test_two_decimals\", (12, 0.5), \"12.50\")\n\n    def test_negative_balance_keeps_its_sign(self):\n        self.check(\"test_negative_balance_keeps_its_sign\", (1, -3), \"-2.00\")\n\n\nif __name__ == \"__main__\":\n    unittest.main()\nEOF\nfor t in test_two_decimals test_negative_balance_keeps_its_sign; do python3 -m unittest test.plan_2.test_task_1_balance_text.BalanceText.$t 2>&1 | grep -E \"Error|FAIL|OK|Ran\"; done; find test/evidence -type f | xargs -I{} sh -c 'echo {}; cat {}'", "description": "Write evidence helper and Task 2.1 Checks, run each alone"}
~~~

**tool result:**

~~~
FAIL: test_two_decimals (test.plan_2.test_task_1_balance_text.BalanceText)
AssertionError: Ledger().balance_text() is missing: 'Ledger' object has no attribute 'balance_text'
Ran 1 test in 0.001s
FAILED (failures=1)
FAIL: test_negative_balance_keeps_its_sign (test.plan_2.test_task_1_balance_text.BalanceText)
AssertionError: Ledger().balance_text() is missing: 'Ledger' object has no attribute 'balance_text'
Ran 1 test in 0.001s
FAILED (failures=1)
test/evidence/.gitignore
*
test/evidence/plan-2/task-1/test_two_decimals/result.json
{
  "entries": [
    12,
    0.5
  ],
  "expected": "12.50",
  "actual": null,
  "error": "Ledger().balance_text() is missing: 'Ledger' object has no attribute 'balance_text'",
  "passed": false
}
test/evidence/plan-2/task-1/test_negative_balance_keeps_its_sign/result.json
{
  "entries": [
    1,
    -3
  ],
  "expected": "-2.00",
  "actual": null,
  "error": "Ledger().balance_text() is missing: 'Ledger' object has no attribute 'balance_text'",
  "passed": false
}
~~~

**tool call Bash:**

~~~
{"command": "P=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/project; cd $P; python3 - <<'EOF'\np='test/plan_2/test_task_1_balance_text.py'\ns=open(p).read()\nold='''    try:\n        return ledger.balance_text(), None\n    except AttributeError as missing:\n        return None, f\"Ledger().balance_text() is missing: {missing}\"\n'''\nnew='''    if not callable(getattr(ledger, \"balance_text\", None)):\n        return None, \"Ledger has no balance_text() method\"\n    return ledger.balance_text(), None\n'''\nassert old in s; open(p,'w').write(s.replace(old,new))\nEOF\npython3 -m unittest test.plan_2.test_task_1_balance_text 2>&1 | grep -E \"^(FAIL|ERROR|Assertion|Ran|OK)\"\nS=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/scratch; for impl in 'return f\"{self.balance():.2f}\"' 'return str(self.balance())' 'return f\"{abs(self.balance()):.2f}\"'; do rm -rf $S/copy; mkdir -p $S/copy; cp -R ledger.py test $S/copy/; printf '\\n    def balance_text(self):\\n        %s\\n' \"$impl\" >> $S/copy/ledger.py; echo \"== $impl\"; (cd $S/copy && python3 -m unittest test.plan_2.test_task_1_balance_text 2>&1 | grep -E \"^(FAIL:|Ran|OK|FAILED)\"); done", "description": "Tighten missing-method check; sanity-test Checks against scratch implementations"}
~~~

**tool result:**

~~~
FAIL: test_negative_balance_keeps_its_sign (test.plan_2.test_task_1_balance_text.BalanceText)
AssertionError: Ledger has no balance_text() method
FAIL: test_two_decimals (test.plan_2.test_task_1_balance_text.BalanceText)
AssertionError: Ledger has no balance_text() method
Ran 2 tests in 0.002s
FAILED (failures=2)
== return f"{self.balance():.2f}"
Ran 2 tests in 0.005s
OK
== return str(self.balance())
FAIL: test_negative_balance_keeps_its_sign (test.plan_2.test_task_1_balance_text.BalanceText)
FAIL: test_two_decimals (test.plan_2.test_task_1_balance_text.BalanceText)
Ran 2 tests in 0.002s
FAILED (failures=2)
== return f"{abs(self.balance()):.2f}"
FAIL: test_negative_balance_keeps_its_sign (test.plan_2.test_task_1_balance_text.BalanceText)
Ran 2 tests in 0.001s
FAILED (failures=1)
~~~

**assistant:**

Now the Coverage Map, then the whole-layer run.

**tool call Bash:**

~~~
{"command": "P=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/project; cd $P; cat > test/plan-2-coverage.md <<'EOF'\n# Coverage Map: plan 2\n\n* **Plan:** `plan/plan-2.md` (id 2), with Sub-plan `plan/plan-2/task-1.md`.\n* **Framework:** Python 3 `unittest`, as the existing layer and the README already use.\n* **Whole layer:** `python3 -m unittest discover -s test -t .`\n* **Per Task:** Task 2.1: `python3 -m unittest test.plan_2.test_task_1_balance_text`\n* **Verify skill:** none. The plan has no demo, and the only surface is the `Ledger` class, which the Checks call directly as a user of the library would.\n* **Evidence:** `test/evidence/plan-2/<task-n or plan>/<check>/result.json` (git-ignored by `test/evidence/.gitignore`), written by `test/plan_2/evidence.py`.\n\n## Plan\n\n| item | check | run command | evidence | status |\n|---|---|---|---|---|\n| `balance_text()` returns the balance with exactly two decimals: entries 12 and 0.5 give `\"12.50\"` | `BalanceText.test_two_decimals` (written under Task 2.1, same item) | `python3 -m unittest test.plan_2.test_task_1_balance_text.BalanceText.test_two_decimals` | `test/evidence/plan-2/task-1/test_two_decimals/` | existing-cited |\n| A negative balance keeps its sign: entries 1 and -3 give `\"-2.00\"` | `BalanceText.test_negative_balance_keeps_its_sign` (written under Task 2.1, same item) | `python3 -m unittest test.plan_2.test_task_1_balance_text.BalanceText.test_negative_balance_keeps_its_sign` | `test/evidence/plan-2/task-1/test_negative_balance_keeps_its_sign/` | existing-cited |\n\n## Task 2.1\n\n| item | check | run command | evidence | status |\n|---|---|---|---|---|\n| `balance_text()` returns the balance with exactly two decimals: entries 12 and 0.5 give `\"12.50\"` | `BalanceText.test_two_decimals` | `python3 -m unittest test.plan_2.test_task_1_balance_text.BalanceText.test_two_decimals` | `test/evidence/plan-2/task-1/test_two_decimals/` | new |\n| A negative balance keeps its sign: entries 1 and -3 give `\"-2.00\"` | `BalanceText.test_negative_balance_keeps_its_sign` | `python3 -m unittest test.plan_2.test_task_1_balance_text.BalanceText.test_negative_balance_keeps_its_sign` | `test/evidence/plan-2/task-1/test_negative_balance_keeps_its_sign/` | new |\nEOF\nrm -rf test/evidence/plan-2; python3 -m unittest discover -s test -t . -v 2>&1 | grep -E \"\\.\\.\\.|Ran|FAILED|OK\"; echo ---; python3 -m unittest test.plan_2.test_task_1_balance_text -v 2>&1 | grep -E \"\\.\\.\\.|Ran\"; find test/evidence -type f; git status --short", "description": "Write plan 2 Coverage Map, run whole layer and per-Task"}
~~~

**tool result:**

~~~
test_balance_is_the_sum_of_entries (test.plan_1.test_task_1_entries.Entries) ... ok
test_negative_balance_keeps_its_sign (test.plan_2.test_task_1_balance_text.BalanceText) ... FAIL
test_two_decimals (test.plan_2.test_task_1_balance_text.BalanceText) ... FAIL
Ran 3 tests in 0.003s
FAILED (failures=2)
---
test_negative_balance_keeps_its_sign (test.plan_2.test_task_1_balance_text.BalanceText) ... FAIL
test_two_decimals (test.plan_2.test_task_1_balance_text.BalanceText) ... FAIL
Ran 2 tests in 0.002s
test/evidence/.gitignore
test/evidence/plan-2/task-1/test_two_decimals/result.json
test/evidence/plan-2/task-1/test_negative_balance_keeps_its_sign/result.json
?? test/plan-2-coverage.md
?? test/plan_2/
~~~

**tool call Bash:**

~~~
{"command": "P=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/project; cd $P; sed -i '' 's/(written under Task 2.1, same item) \\(.*\\) | existing-cited |$/(written under Task 2.1, same item) \\1 | new |/' test/plan-2-coverage.md; grep -c \"| new |\" test/plan-2-coverage.md\npython3 - <<'EOF'\np='test/plan_2/evidence.py'\ns=open(p).read()\ns=s.replace('''EVIDENCE_ROOT = Path(__file__).resolve().parent.parent / \"evidence\" / \"plan-2\"\n''','''EVIDENCE_FOLDER = Path(__file__).resolve().parent.parent / \"evidence\"\nEVIDENCE_ROOT = EVIDENCE_FOLDER / \"plan-2\"\n''')\ns=s.replace('''    folder.mkdir(parents=True, exist_ok=True)\n''','''    folder.mkdir(parents=True, exist_ok=True)\n    ignore = EVIDENCE_FOLDER / \".gitignore\"\n    if not ignore.exists():\n        ignore.write_text(\"*\\\\n\")\n''')\nopen(p,'w').write(s)\nEOF\ncat test/plan_2/evidence.py; rm -rf test/evidence; python3 -m unittest discover -s test -t . 2>&1 | tail -2; cat test/evidence/.gitignore; git status --short", "description": "Fix Plan table status; make helper keep Evidence ignored; re-run"}
~~~

**tool result:**

~~~
4
"""Writes each Check's Evidence to test/evidence/plan-2/<task-n or plan>/<check>/result.json."""

import json
from pathlib import Path

EVIDENCE_FOLDER = Path(__file__).resolve().parent.parent / "evidence"
EVIDENCE_ROOT = EVIDENCE_FOLDER / "plan-2"


def write(task, check, **record):
    folder = EVIDENCE_ROOT / task / check
    folder.mkdir(parents=True, exist_ok=True)
    ignore = EVIDENCE_FOLDER / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n")
    (folder / "result.json").write_text(json.dumps(record, indent=2) + "\n")

FAILED (failures=2)
*
?? test/plan-2-coverage.md
?? test/plan_2/
~~~

**tool call Bash:**

~~~
{"command": "P=/private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/project; cd $P; git add test/plan-2-coverage.md test/plan_2/__init__.py test/plan_2/evidence.py test/plan_2/test_task_1_balance_text.py; git status --short; git commit -q -m \"test(plan-2): build the Verification Layer\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\"; git log --oneline -2; git show --stat HEAD | tail -6; ls /private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/", "description": "Commit the layer on cross/plan-2"}
~~~

**tool result:**

~~~
A  test/plan-2-coverage.md
A  test/plan_2/__init__.py
A  test/plan_2/evidence.py
A  test/plan_2/test_task_1_balance_text.py
2ec242d test(plan-2): build the Verification Layer
8228019 Ledger, filed by plan

 test/plan-2-coverage.md                 | 22 +++++++++++++++++
 test/plan_2/__init__.py                 |  0
 test/plan_2/evidence.py                 | 16 ++++++++++++
 test/plan_2/test_task_1_balance_text.py | 43 +++++++++++++++++++++++++++++++++
 4 files changed, 81 insertions(+)
project
scratch
~~~

**tool call SubagentHandback:**

~~~
{"message": "I extended the existing layer for plan 2 using `playbooks/from-existing.md` and committed it as `2ec242d` on `cross/plan-2`. I skipped the judge (steps 6.3 and 6.4) because I cannot start sub-agents, so no judge has confirmed coverage.\n\n**Which playbook and why.** Step 1.5 found `test/plan-1-coverage.md` and no `test/coverage/layer.md`, so the project is filed by plan. Step 3.1 sends a filed-by-plan project to `playbooks/from-existing.md`. For its steps 1.3, 2 and 3 that playbook sends you to parts of `playbooks/from-scratch.md`, and I followed those.\n\n**Step 7 summary (step 7.6 does not apply: this project is not one-set)**\n1. Commands:\n   - Whole layer: `python3 -m unittest discover -s test -t .`\n   - Task 2.1: `python3 -m unittest test.plan_2.test_task_1_balance_text`\n2. Coverage Map: `test/plan-2-coverage.md`\n3. Checks:\n   - **Added, Task 2.1:** `BalanceText.test_two_decimals`, for \"`balance_text()` returns exactly two decimals: 12 and 0.5 give `\"12.50\"`\".\n   - **Added, Task 2.1:** `BalanceText.test_negative_balance_keeps_its_sign`, for \"a negative balance keeps its sign: 1 and -3 give `\"-2.00\"`\".\n   - The plan-level items say the same thing as the Task items, so the `Plan` table points to these two Checks instead of copies.\n   - Nothing was altered or removed.\n4. Red-first result:\n   - `Entries.test_balance_is_the_sum_of_entries` · existing · pass\n   - `BalanceText.test_two_decimals` · new · fail (\"Ledger has no balance_text() method\")\n   - `BalanceText.test_negative_balance_keeps_its_sign` · new · fail (\"Ledger has no balance_text() method\")\n5. Open judge disputes: none, because no judge ran.\n\n**What else I checked.** In a scratch copy, the new Checks pass against a correct implementation (`f\"{self.balance():.2f}\"`). They fail against `str(balance)` and against a version that drops the sign. Each Check writes `test/evidence/plan-2/task-1/<check>/result.json`.\n\n**Commit.** `2ec242d test(plan-2): build the Verification Layer`. It adds:\n- `test/plan-2-coverage.md`\n- `test/plan_2/__init__.py`\n- `test/plan_2/evidence.py`, which writes the Evidence and recreates `test/evidence/.gitignore` (`*`) when it is missing\n- `test/plan_2/test_task_1_balance_text.py`\n\n**Paths the layer occupies:**\n- verification home: `test/`\n- Evidence folder: `test/evidence/` (git-ignored, not committed)\n- Coverage Maps: `test/plan-1-coverage.md` (unchanged) and `test/plan-2-coverage.md`\n- verify skill: none\n- no Checks outside `test/`\n\nNo step had me ask the user anything, so `questions.md` was not created.\n\n**Where the skill was unclear or I could not follow it:**\n- **To-do list (step 0.1):** I have no to-do tool, so I kept the list in `/private/tmp/claude-501/s/665454501704/scratchpad/plan32-runs/2/scratch/todo.md`.\n- **Verify skill (from-scratch step 2.1):** it says to create one if the project has a \"user-facing surface (UI, CLI, API)\". It doesn't say whether a library's public class counts as an API
~~~

**tool result:**

~~~
{"success":true,"message":"Report delivered to your caller."}
~~~
