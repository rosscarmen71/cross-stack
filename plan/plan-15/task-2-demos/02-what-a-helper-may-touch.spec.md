# Spec: What may a Helper touch? (the hook on files and Checks)

## Behaviors
- **Given** a cross-helper-chef at any Nesting Depth, **when** it reads a file of the Verification Layer, in the project root or in a worktree, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): the Verification Layer, the Coverage Map and the Evidence are never opened by the agent doing the work."
- **Given** a cross-helper-chef at any Nesting Depth, **when** it searches a folder of the Verification Layer, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): do not search the Verification Layer."
- **Given** a cross-helper-chef at any Nesting Depth, **when** it runs a command recorded as running Checks, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): only a judge runs Checks. Ask for a verification instead."
- **Given** a cross-helper-chef whose file list names src/api, **when** it writes src/api/x.ts in its own worktree, **then** the call is allowed.
- **Given** an agent that gave src/api to a Helper whose worktree still exists, **when** it writes src/api/x.ts in its own worktree, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): src/api/x.ts is on the file list of your Helper in cross-plan-15-task-1-h1. Wait until you have merged its branch and removed its worktree."
- **Given** a cross-helper-chef whose file list does not name src/ui/a.ts, which is on another Helper's list, **when** it writes that file in its own worktree, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): this file is not on your entry's file list. Do not edit it: report that the work needs it."
- **Given** a cross-helper-chef in a worktree with no file list, **when** it writes any file there, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): this worktree has no file list, so a Helper may not edit in it. Report it to your starter."
- **Given** a worktree that another Helper has claimed by editing in it first, **when** a cross-helper-chef writes a file there, even one on that worktree's file list, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): cross-plan-15-task-1-h2 is another Helper's worktree. Work only in the one your Brief names."
- **Given** a cross-helper-chef, **when** it writes plan/plan-15/agents-live/helper-b.json in the project root, which no other agent has written, **then** the call is allowed and the file is claimed for it.
- **Given** a status file that another agent wrote first, **when** a cross-helper-chef writes it, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): helper-b.json is another agent's status file. Write only the one your Brief names, always with Write or Edit."
- **Given** the status file of a judge, **when** a cross-helper-chef, cross-runner-chef or cross-execute-sub-chef reads it, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): judge-1.json is not your status file. You never read another agent's: its Return tells you what you need."
- **Given** a cross-helper-chef, **when** it writes plan/plan-15.md in the project root, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): only the Execution Agent writes the plan files, except those on your entry's file list. Put it in your report."

## Rules
- A refused call exits with code 2 and the text on stderr.
- A `cross-helper-chef` or `cross-verification-helper-chef` edits only in a Helper worktree, named `<its starter's worktree folder>-h<n>`, and only files on that worktree's list. A `scratch-` folder is free.
- The first Helper whose edit passes every other check claims the worktree by its `agent_id`. A refused edit claims nothing. From then on every other agent's edit there is refused, its starter's included.
- A Helper that has claimed one worktree cannot claim a second while the first exists.
- The first agent to write a status file claims it by its `agent_id`. A status file that exists without a claim, such as a judge's, which is written through the shell, is refused to everyone who uses an edit tool.
- When two agents try to claim the same thing at once, exactly one is allowed.
- A worktree's claim ends when the worktree is removed. A status file's claim ends when the `agents-live/` folder is deleted before the next run.
- A `cross-execute-sub-chef`, `cross-runner-chef` or `cross-helper-chef` reads and searches nothing in `agents-live/` except the status file it has claimed.
- No agent with this hook writes `run.json`.
- A `cross-verification-helper-chef` follows the same file list and claim rules, may read and run Checks, and outside a layer build may edit only files that are in the Verification Layer.
- A `cross-check-helper-chef` has no edit tools, and may read and run Checks.

## Examples
| Input | Expected output |
|-------|-----------------|
| A Helper edits a listed file in its starter's worktree | exit 2, "cross-plan-15-task-1 is not a Helper's worktree. Work only in the one your Brief names." |
| A Helper that claimed `-h91` edits in `-h92`, which nobody has claimed | exit 2, "cross-plan-15-task-1-h92 is another Helper's worktree. Work only in the one your Brief names." |
| The call has no `agent_id`: a Helper's edit in a worktree, or any agent's status file | exit 2, "Claude Code did not say which agent you are, so this cannot be claimed for you. Put it in your Return." |
| Any agent writes `agents-live/run.json` | exit 2, "only the main agent writes run.json. Write only the status file your Brief names." |
| A Helper searches `plan/plan-15/agents-live/` | exit 2, "do not search the status files of other agents." |
| A Helper searches `plan/plan-15/` and asks for matching lines | exit 2, "this search would show lines of other agents' status files. Search a narrower folder, or list matching files only." |
| A Helper runs `cat` on a judge's status file | exit 2, the path, then " is not your status file. You never read another agent's: its Return tells you what you need." |
| A Helper reads the status file it has claimed | exit 0 |
| `cross-verification-helper-chef` in a Task, a product file that is on its list | exit 2, "a Verification Handler's Helper changes only the Verification Layer, never product code." |
| `plan/plan-15/agents-live/x/y.json`, or a status file inside a worktree | exit 2, refused as a plan file |

## Not shown in the demo
- Writing a Helper's file list. Demo 03 shows it.
- **What a claim cannot know.** The hook sees an id, not which worktree or name the Brief gave. An agent that makes its very first edit in the wrong, still unclaimed, worktree claims it, and the rightful Helper is then refused and reports it.
- Shell commands that write files. They claim nothing and are checked on a best-effort basis only, as today. Shell commands that read status files are also best effort.
- The projects, files and folder names are made up. The refusal texts come from a throwaway prototype of the hook that was given sample calls, not from a real run.
