# Architecture: the pieces and who may do what

You do not need this page to use the stack. It explains the names that appear in reports and why the work is split the way it is. Every term is defined in the [glossary](../GLOSSARY.md), and the reasons behind each rule are in the [decision records](adr/).

## The idea

An agent that writes the code, writes the tests and decides whether the tests pass tends to fit the tests to the code. The stack gives those three jobs to three different kinds of agent, and puts your approval before and after all of them.

![You approve demos, a Verification Handler writes Checks, a Sub-agent writes code without seeing them, a Judge runs them, and you compare the result](images/idea.svg)

## The doors

The big skills are doors: `/cross-mode`, `/cross-map`, `/cross-plan`, `/cross-execute`, `/cross-verification`, `/cross-research`, `find-best-practice`, `research-options`, `/cross-prototype`, `/cross-design`, `/cross-critique`, `/cross-survey` (never offered: only you or a `Survey:` map ticket open it), and the grill skills (`grilling`, `grill-what`, `grill-how`, `grill-non-negotiables`). Each does one job, and [picking a skill](picking-a-skill.md) says which to type. `/cross-mode` does most jobs itself, with Mode Helpers. A plan goes through three of them: `/cross-plan` writes it, then `/cross-execute` builds it Task by Task and runs `/cross-verification` to write each Task's Checks.

![A plan's run: /cross-plan, then /cross-execute, which writes each Task's Checks with /cross-verification, and one Plan PR that only you merge](images/overview.svg)

## The agents

![The agents of a run and who starts whom](images/agents.svg)

| Agent | Its job | Product code | The Checks | Plan files, queue, verdicts |
|---|---|---|---|---|
| **Execution Agent** | Works through the queue, starts each entry when it is ready | never writes it | blocked | writes them |
| **Execution Sub-agent** | Builds one Task on its own branch | writes it, only the files in its Task's file scope | blocked, cannot even read them | reads the plan |
| **Helper** | A helper a Sub-agent starts: part of its Task, a lookup, or one attempt or one adversary when it uses `arena` or `interrogate` | writes only the files in its Task's file scope, in its own worktree or a scratch folder | blocked, cannot even read them | reads the plan |
| **Judge** | Runs the Checks, finds the cause of every failure, returns a verdict | reads it | reads and runs them | reads them |
| **Verification Handler** | Writes the Checks, and repairs one when a verdict or you say so | blocked | writes them, never weakening one | reads the plan |
| **Research Agent** | Carries out one Research Request from a fixed brief, for `/cross-research` | never writes it | never | never |
| **Mode Helper** | Does one piece of a `/cross-mode` job ([`cross-mode-chef`](../agents/cross-mode-chef/AGENT.md)) | writes it, only in the Job Branch's worktree | never changes or deletes an existing test | never |

The Research Agent reads only its brief and the files the brief lists (the playbooks, `source-rules.md`, and the method and layout of `find-best-practice` or `research-options`), never the project on its own ([ADR 0008](adr/0008-research-runs-in-a-background-agent-with-a-fixed-brief.md)). Its final message goes unchanged to a calling skill. For a person, the skill that was typed gives the key points in chat and turns the message into a Report Page with `skills/cross-research/report-page/make-page.py`.

Every Judge is new. It knows nothing of the reasoning of the agent whose work it examines, and is given facts and paths only.

"Blocked" is enforced by a hook, [`guard-verification-layer.py`](../agents/hooks/guard-verification-layer.py), and not only by instructions. It refuses a Sub-agent's attempts to open the Checks, to run them, or to edit a file outside its Task's file scope. The hook works in Claude Code only, and shell commands are checked on a best-effort basis.

## Where the work lives in git

Each run has one Plan Branch, and each Task its own Task Branch in its own copy of the project. A Task Branch merges into the Plan Branch only after a Judge has passed it. The picture is on the [branches](branches.md) page.

## Going deeper

| To understand | Read |
|---|---|
| What happens to one Task | [Task life cycle](task-life-cycle.md) |
| What each verdict leads to | [A Judge's verdict](judge-decision.md) |
| The exact rules each agent follows | The agent definitions in [`agents/`](../agents/) and the playbooks in [`skills/cross-execute/playbooks/`](../skills/cross-execute/playbooks/) |
| Why a rule exists | The [decision records](adr/) |
