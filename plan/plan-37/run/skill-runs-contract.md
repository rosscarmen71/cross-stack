# skill-runs: the interface every agent of this run shares

Written by the Execution Agent of plan 37's build. The plan and Sub-plans leave these details open (Undecided choices: `hands-off`). The Verification Handler writes Checks against this file and the builders write `skills/cross-verification/tools/skill-runs` against it, so neither has to see the other's work. Where this file and the plan disagree, the plan wins.

The tool is one executable Python file, standard library only, and must run on Python 3.9 (no `match`, no `X | Y` in annotations evaluated at runtime).

## Folders

- **Skill folder:** `<Checks folder>/skill-runs/<skill>/`, for this plan `test/plan_37/skill-runs/<skill>/`. The folder name is the skill's name, without `/`. It holds `quality-list.md`, `normal/case.md`, `hard/case.md`, `hold-back/case.md` and, when a line names a script check, `script-checks.py`.
- **Repo root:** `git -C <skill folder> rev-parse --show-toplevel`. Paths inside `case.md` and `quality-list.md` are relative to it.
- **The skill under test:** found first in the stack (`skills/<name>/`, `skills/third-party/*/<name>/`, or `agents/<name>/`), else in the sample project (`.claude/skills/<name>/`, or `.claude/agents/<name>.md`). Neither found: `FAIL /<name> does not exist yet`, exit 1, before the doctor and with no run.
- **Research skills:** `cross-research`, `find-best-practice`, `research-options` and `cross-research-chef` are refused before anything else: `FAIL /<name> cannot be tested until research is ready`, exit 1.
- **Evidence folder:** `$SKILL_RUNS_EVIDENCE` when set (the tool's own environment; Checks use it to point at a temporary folder). Otherwise the nearest ancestor of the skill folder, inside the repo root, that holds an `evidence/` folder; its path relative to the repo root is then taken in the main checkout (the parent of `git rev-parse --git-common-dir`), so every worktree shares one Evidence folder. For this project that is `<main checkout>/test/evidence/`.
- **Saved Result:** `<evidence>/skill-runs/<skill>/<kind>/` with `conversation.md`, `changed-files.diff`, `run.json`, `transcript.jsonl`. When a new run replaces it, the old files move to `<kind>/earlier/<n>/` (n = 1, 2, …), so the page can list earlier runs.
- **A failed run** never replaces the Saved Result. Its `transcript.jsonl` and a `run.json` with `"status": "failed"` go to `<kind>/last-failure/`.
- **Break runs:** `<evidence>/breaks/<name>/<skill>/<kind>/`, the same files. Never reused, never in history.
- **Verdicts** next to the Saved Result: `script.json`, `judge-1.json`, `judge-2.json`, `decided.json`.
- **History:** `<evidence>/skill-runs/<skill>/<kind>/history.json`, a list of `{"fingerprint", "result": "pass"|"fail"|"needs-human", "stage": "before-build"|"built", "fresh": true|false, "at"}`, appended by `check` only.
- **Lock:** `<evidence>/skill-runs/<skill>/.lock`, held with `fcntl.flock` while a `run` decides whether to reuse and while it runs.
- **Results Page:** `<evidence>/skill-runs/<skill>/results.html`.

## `case.md` (layout in `templates/skill-case.md`)

```md
# Case: <normal | hard | hold back>

## Request
<the request word for word, as the user would type it, starting with /<skill> when they would>

## Stand-in User
<who they are, what they answer to likely questions, and "Otherwise accept the recommendation.">

## Sample project
`test/fixtures/plan-37/sample-project`
```

`## Sample project` holds one path in backticks, relative to the repo root, or the words `this project at the commit being tested`. An optional `## Limits` section holds bullets `- Stand-in turns: <n>` (default 25), `- Minutes: <n>` (default 60), `- Model: <alias>` (default `opus`) and `- Finished when: <text>`. With `Finished when`, a turn that ends without a question and without that text also goes to the Stand-in User.

### A sealed build (added for Task 37.3, `/cross-execute`'s own runs)

An optional `## Sealed build` section holds bullets:

- `- Remote: bare` creates a bare git repo inside the sample project's temporary folder and adds it as `origin` of the sample copy, with its first commit pushed.
- `- gh: stub` puts a `gh` on the run's `PATH`, inside the stack-copy folder, that records each call (arguments only) to `<Saved Result>/gh-calls.jsonl`, prints a fake PR URL for `pr create`, and answers `{"state":"MERGED"}` for `pr view`.
- After every run whose sample copy holds an Evidence folder with `skill-runs/` in it, that folder is kept in the Saved Result as `nested-evidence/` before the copy is deleted.
- `- Seed: <kind>` starts this run from the Saved Result of the same skill's `<kind>`: its `changed-files.diff` is applied to the fresh sample copy and committed, and its `nested-evidence/` is copied back into the sample copy's Evidence folder, before the first turn. A missing seed fails the run with `FAIL <kind>: no Saved Result of <seed kind> to seed from`. The seed's files are not part of this run's `changed-files.diff`.

## `quality-list.md`

```md
# Quality List: /<skill>

Plan: plan/plan-<id>.md

1. <one quality, reworded from the plan, no new wish>
   Source: <path relative to the repo root> · "<words copied from that file>"
2. <another quality>
   Source: plan/plan-<id>/task-<n>-demos/<spec>.md · "<words copied from that file>"
   Script: <function name in script-checks.py>
```

`lint` passes only when every numbered line has a `Source:`, its path is the `Plan:` file or a file under `plan/plan-<id>/`, the quoted words are found in that file (runs of whitespace compared as one space), every `Script:` names a function defined in `script-checks.py`, and all three `case.md` files exist. Otherwise it prints one line per problem and exits 1.

## `script-checks.py`

Each named function takes one argument, a `SavedResult` with attributes `conversation` (str), `diff` (str), `run` (dict from `run.json`) and `folder` (path of the Saved Result), and returns `(passed: bool, found: str)`. An exception counts as `fail` with the error as `found`.

## Commands

All print plain lines to stdout. Every failure line starts with `FAIL`.

| Command | Does | Exit |
|---|---|---|
| `skill-runs run <skill folder> --kind <normal\|hard\|hold-back> [--break <name>] [--fresh]` | run or reuse one request | 0 ran or reused, 1 failed |
| `skill-runs judge <skill folder> --kind <kind>` | script checks, then two judges, then decide; reuses verdicts | 0 decided, 1 a judge failed |
| `skill-runs check <skill folder> --lines <n,…> [--break <name> --kind <kind>]` | for each kind (or only `--kind` with `--break`): run or reuse, judge or reuse, decide, 3 in a row | 0 / 1 / 3 |
| `skill-runs page <skill folder> [--yes <needs-human.md>]` | writes the Results Page, prints its path | 0 |
| `skill-runs lint <skill folder>` | checks sources and cases | 0 / 1 |

Output forms (the `<hash>` is the first 12 hex characters of the fingerprint):

- `ran normal in 1m 12s · 3 turns · saved fingerprint <hash>`
- `ran normal in 1m 12s · 3 turns · saved fingerprint <hash> · skills/<skill>/SKILL.md changed since <old hash>` (every changed path, comma separated; `the model` or `skill-runs version` when those changed)
- `reused normal · fingerprint <hash> still matches (0 runs)`
- `FAIL normal: not logged in: run \`claude setup-token\` once and export \`CLAUDE_CODE_OAUTH_TOKEN\` in the shell that starts the build`
- `FAIL normal: no command sandbox: Claude Code's sandbox needs sandbox-exec (macOS) or bubblewrap (Linux); refusing to run without it`
- `FAIL hard: did not finish: 25 Stand-in turns reached` and `FAIL hard: did not finish: 60 minutes reached`
- `FAIL normal: claude exited with 137 after 4s · transcript <path>`
- `FAIL normal: opened /cross-research while research is switched off`
- `check`: one line per failed named line, `<kind> line <n>: expected <line text>, found <what the deciding answer or script found>`; one line per open line, `needs-human: <kind> line <n>`; exit 1 if any named line failed or any run or judge failed, else 3 if any is `needs-human`, else 0.

`SKILL_RUNS_STAGE` in the tool's own environment is `before-build` or `built` (default `built`). `check` writes it into history. Only a `fail` with stage `built`, outside `--break`, starts the 3-in-a-row rule.

## How the tool calls `claude`

`claude` is whatever `claude` the `PATH` finds. Every call gets exactly this environment: `PATH`, `HOME`, `LANG`, `TERM`, `TMPDIR`, and one of `CLAUDE_CODE_OAUTH_TOKEN` (preferred) or `ANTHROPIC_API_KEY`. Nothing else, and no value of the token is ever written to a file or printed.

1. **Version:** `claude --version`. Its first line goes into `run.json`.
2. **Token:** neither variable set → `not logged in`, with no `claude` call.
3. **Sandbox:** neither `sandbox-exec` nor `bwrap` is found on that `PATH` → `no command sandbox`, with no further call.
4. **Doctor:** `claude -p "Reply with the one word: ready" --output-format json --model <model>`, cwd an empty temporary folder, `HOME` the test home. Not exit 0, not JSON, `is_error` true, or an empty `result` → `not logged in`.
5. **Skill turns:** cwd the sample project copy. First turn `claude -p <request> --output-format stream-json --verbose --session-id <uuid4> --permission-mode bypassPermissions --settings <test home>/.claude/settings.json --model <model>`. Later turns replace `--session-id <uuid>` with `--resume <uuid>` and the prompt with the Stand-in User's answer. A turn's text is the `result` of its last `{"type":"result"}` line. A `result` line with `is_error` true, or a non-zero exit, fails the run.
6. **Stand-in User:** `claude -p <prompt> --model sonnet --tools "" --output-format json`, cwd an empty temporary folder. The prompt is `templates/stand-in-user.md`, then `## Your script` and the case's `## Stand-in User` text, then `## The conversation so far` and every turn so far. The answer is the JSON `result`. An answer of exactly `[done]` ends the run.
7. **Judges:** `claude -p <prompt> --model opus --tools Read --output-format json` (judge 1) and the same with `--model sonnet` (judge 2), cwd a new empty temporary folder each. The prompt is `templates/quality-judge.md`, then `## The request`, `## The conversation`, `## The changed files` (both with every model name removed) and `## The Quality List` (numbered line texts only: no sources, no `Script:` lines, no model). The answer's `result` holds one JSON object, optionally inside a fenced block: `{"lines": [{"line": 1, "answer": "pass"|"fail"|"can't tell"|"n/a", "quote": "...", "why": "..."}]}`. A crash, a non-zero exit, a timeout (15 minutes) or any other form fails `judge` and `check` with `FAIL <kind>: judge <n> <reason>`.

A turn ends with a question when the last non-empty paragraph of its text contains `?`. Then the Stand-in User answers. Otherwise the run ends (see `Finished when`).

## The sealed test home

Two temporary folders per run: the stack copy plus test home, and the sample project copy with `TMPDIR` inside it. Both are deleted when the run ends, also when it fails.

- The stack copy is every file `git ls-files` lists in the stack repo (the one holding `skill-runs`), read from the working tree as it is on disk, without `plan/` and without the verification home (the top folder that holds the skill folder, for this project `test/`).
- Install: run each `sh` block of `README.md`'s `## Install` section with `sh -e -c`, cwd the stack copy, `HOME` the test home, the tool's own `PATH`. Then delete `~/.claude/skills/{cross-research,find-best-practice,research-options}` and `~/.claude/agents/cross-research-chef.md` from the test home.
- The sample project copy is the case's sample folder copied file by file (for `this project at the commit being tested`, the same file list as the stack copy, with `plan/` and the verification home left out), then `git init` and one commit so `changed-files.diff` is `git diff` plus untracked files after the run.
- `<test home>/.claude/settings.json`: `"sandbox": {"enabled": true, "allowUnsandboxedCommands": false}`, and `permissions.deny` holding `Skill(cross-research)`, `Skill(find-best-practice)`, `Skill(research-options)`, `Agent(cross-research-chef)`, `Task(cross-research-chef)`, `Read(**/cross-research/**)`, `Read(**/find-best-practice/**)`, `Read(**/research-options/**)`, `Read(**/cross-research-chef*)`, and `Edit` and `Write` rules for the real home folder and the folder that holds the project and its siblings, as absolute `//…/**` patterns.
- After the run, a transcript `tool_use` that is `Skill` with one of the three research skills, `Read` of a path under one of their folders or of `cross-research-chef`, or `Agent`/`Task` with `subagent_type` `cross-research-chef` fails it.

## Fingerprint

sha256 over sorted `path<TAB>sha256` lines, then `model<TAB><model>` and `skill-runs<TAB><VERSION>`. Paths are relative to the repo root (sample-project files as `<sample path>/<file>`). Files: the kind's `case.md`; every file of the skill's folder; every file in `rules/`; every `agents/*/AGENT.md`; every file in the sample project's `.claude/`; and every stack file the last Saved Result of that kind read or loaded (`read_files` in its `run.json`). `run.json` keeps `files` (the path-to-hash map) so a new run can name what changed.

`read_files` come from the transcript: `Read` paths in the stack copy, the test home (resolved through its links) or the sample copy, mapped back to repo paths; `Skill` names mapped to the skill's `SKILL.md`; `Agent`/`Task` `subagent_type` mapped to `agents/<name>/AGENT.md`. Tool calls of agents a run started are in the same stream.

## `run.json`

`skill`, `kind`, `fingerprint`, `files`, `model` (from the transcript's init line when present, else the requested alias), `claude_version`, `started` (ISO time), `duration_s`, `usage` (summed `input_tokens`, `output_tokens` from the result lines), `turns` (skill turns), `standin_turns`, `read_files`, `status` (`finished`), `stage`, `skill_runs_version`.

## Deciding a line

- A `Script:` line is decided by its function alone. No judge sees it.
- Model names are removed before judging: every model id and model name in `run.json` and the transcript's init line, any `claude-<word>-…` id, and the words `Opus`, `Sonnet`, `Haiku` (with any version after them) become `the assistant`.
- An answer whose `quote` is not found in the judged conversation or diff (whitespace runs compared as one space) is dropped, and the verdict says so. `n/a` needs no quote.
- Any remaining `can't tell` → `needs-human`. Two remaining answers that agree → that. Two that disagree → `needs-human`. One remaining → that one. None → `needs-human`.
- A request passes when every line is `pass` or `n/a`, fails on any `fail`, else is `needs-human`.
- `decided.json` holds `result_hash` (sha256 of conversation plus diff), `quality_hash` (sha256 of `quality-list.md`), `models` (`{"judge-1": "opus", "judge-2": "sonnet"}`), `lines` (each with `line`, `result`, `by`, `reason`, `answers`) and `result`. `judge` reuses it while both hashes match.

## Stub `claude` for Checks

Checks put a stub named `claude` on `PATH` (and a fake `sandbox-exec` and `bwrap` when a sandbox should exist). Since the tool passes only the environment above, the stub finds its playback script and writes its call log in its own folder, never through environment variables, and writes the token's presence, never its value.
