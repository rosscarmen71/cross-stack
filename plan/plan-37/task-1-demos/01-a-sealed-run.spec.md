# Spec: A sealed run

## Behaviors
- **Given** a skill folder with `normal/case.md`, **when** `skill-runs run <skill folder> --kind normal` runs and no Saved Result with the same fingerprint exists, **then** it copies the stack from the working tree the Check runs in (tracked files as they are on disk, without the verification home and `plan/`), installs it by the README's install steps with `HOME` set to a new test home, copies the case's sample project, runs the request there with `claude -p`, and writes `conversation.md`, `changed-files.diff`, `run.json` and `transcript.jsonl` to `<evidence folder>/skill-runs/<skill>/normal/` of the main checkout.
- **Given** a Saved Result whose fingerprint still matches, **when** `skill-runs run` is asked for it again, **then** it prints `reused` with the fingerprint and starts no `claude` process.
- **Given** a Saved Result, **when** something in its fingerprint has changed (the case, the skill's whole folder, every stack file the last run read or loaded (through `Read`, the `Skill` tool or an agent it started), everything in `rules/`, every installed agent file, the sample project's `.claude/`, the model and `skill-runs`'s own version), **then** `skill-runs run` runs the request again and names what changed.
- **Given** a run whose skill turn ends with a question, **when** the Stand-in User is started, **then** it is a fresh `claude -p --model sonnet` with no tools, given only `templates/stand-in-user.md`, the case's script and the conversation so far, and its answer is sent with `--resume <session id>`.
- **Given** a run, **when** it reaches 25 Stand-in turns or 60 minutes, **then** it stops and fails with "did not finish" and the limit reached.
- **Given** no token in the environment or a test home that cannot answer one word, **when** `skill-runs run` starts, **then** it fails with "not logged in: run `claude setup-token` once and export `CLAUDE_CODE_OAUTH_TOKEN` in the shell that starts the build" and exits 1.
- **Given** a Claude Code with no command sandbox, **when** `skill-runs run` starts, **then** it refuses to run and exits 1.
- **Given** a transcript in which the skill opens one of the three research skills through `Skill` or `Read`, or starts `cross-research-chef`, **when** the run ends or is stopped, **then** it fails with "opened /cross-research while research is switched off".
- **Given** a case whose skill is `cross-research`, `find-best-practice` or `research-options`, **when** `skill-runs run` is asked to run it, **then** it refuses with "cannot be tested until research is ready" and exits 1.
- **Given** `claude` exits with an error, **when** the run ends, **then** it fails with the exit code, the time and the path to the transcript, and no Saved Result is marked current.
- **Given** two Checks of the same skill that start together, **when** both ask for the normal request, **then** one runs it and the other waits on the skill's lock file and reuses the result.

## Rules
- The three research skills and `cross-research-chef` are removed from the test home after install. The test home's settings turn on Claude Code's command sandbox, deny `Edit` and `Write` outside the two temporary folders, and deny the research skills and agent through `Skill`, `Read` and `Agent`.
- The stack copy and the sample project copy never hold the verification home or `plan/`, so the skill cannot find its cases, its Quality List or the plan.
- `TMPDIR` points inside the sample project's temporary folder, so a run started inside a run stays inside it.
- `run --break <name>` saves its run under `<evidence folder>/breaks/<name>/`, never over the shared Saved Result, and out of the pass and fail history.
- Only `PATH`, `HOME`, `LANG`, `TERM` and one of `CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY` reach `claude`. The token is never written to any file.
- The stack is a copy, never links into the project. Both temporary folders are deleted when the run ends, also when it fails.
- The stack is the cross-skills repo that holds this `skill-runs`, as it is in the working tree the Check runs in. A project's own skills come with the copy of its sample project.
- Nothing in the test home, the sample project or the request says it is a test; the request is typed as the user would, starting with `/<skill>` when the user would type that.
- `run.json` holds the fingerprint, the model, the Claude Code version, the start time, duration, token usage, number of turns, the stack files the run read, and the pass and fail history of each fingerprint.
- `skill-runs` uses the Python standard library only.

## Examples
| Input | Expected output |
|-------|-----------------|
| first `run --kind normal` | `ran normal in <time> · <n> turns · saved fingerprint <hash>` |
| the same command again | `reused normal · fingerprint <hash> still matches (0 runs)` |
| after a line is added to the skill's `SKILL.md` | `ran normal … · skills/<skill>/SKILL.md changed since <old hash>` |
| `CLAUDE_CODE_OAUTH_TOKEN` unset | `FAIL not logged in: …`, exit 1 |
| stub `claude` that never stops asking | `FAIL hard: did not finish: 25 Stand-in turns reached`, exit 1 |

## Not shown in the demo
- How a Saved Result is judged and shown: Task 37.2.
- The live smoke runs use a sample skill in `test/fixtures/plan-37/sample-project/.claude/skills/`; the slides show `/grill-what` only as an example.
- The exact stream-json fields read for token usage and the model come from the installed Claude Code.
