# Spec: Docs and the who-starts-whom diagram

## Behaviors
- **Given** Task 15.8 is done, **when** a reader opens `docs/images/agents.svg`, **then** it shows who may start whom, by depth, for `/cross-execute`, `/cross-research`, `/arena`, `/interrogate`, `/why`, `/swarm`, `/poteto-mode`, `/recall`, `/figure-it-out`, `/maintain-verification-skill`, `/create-verification-skill` and `/cross-verification`, and who starts whom when nesting is off.
- **Given** any arrow in it, **when** the reader looks in the skill and agent files, **then** a line there says that the first may start the second. **Given** any such line in a skill or agent this plan changes, **then** the diagram has that arrow.
- **Given** `python3 docs/images/build.py` is run, **when** it finishes, **then** it prints no `OVERFLOW`, and `agents.svg` and `asks-when.svg` are the only pictures that differ from before the Task.
- **Given** the agent tables in `README.md` and `docs/architecture.md`, **then** each has the demo's three Helper rows, and every other row reads as before.
- **Given** a machine with an empty `~/.claude`, **when** the reader runs the README's link commands, **then** `~/.claude/agents/` has working links for the three Helper types and every agent it linked before, and `~/.claude/skills/standard-sub-agents` is a working link.
- **Given** the README's Install section, **then** it says to run `claude update` to v2.1.219 or later, to set `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` to `4` in the `env` block of `~/.claude/settings.json` without removing anything else from the file, and to start a new session. It also says that the skills work without this.
- **Given** `docs/execution-settings.md`, `docs/when-it-asks-you.md`, `docs/workflow.md` and the README's walk-through, **then** each says `Agents alive at once`, or asks how many agents may be alive at once, in place of how many Tasks or entries.
- **Given** `docs/when-it-asks-you.md` and `docs/workflow.md`, **then** they say that the user sees an estimate and answers before any agent starts.
- **Given** `docs/plan-files.md`, **then** it lists `agents-live/` and says that it is never committed.
- **Given** ADRs 0004, 0008 and 0021, **then** each has its one new line at the end of "Consequences", and no other change.
- **Given** ADRs 0018 and 0019, **then** their status is `accepted`.

## Rules
- The diagram is drawn by `agents()` in `build.py`, with the existing shapes, colors and font sizes. In `asks_when()` only the text of the first box changes. No other function, class or import changes.
- `Parallel entries` appears in none of the Task's files, except in ADR 0019 and its row in the README.
- The numbers for pieces, agents alive, children, the warning and the estimate appear in none of the Task's files. The `4` of the depth setting and the diagram's column names are the only depth numbers.
- Every link in the changed lines opens an existing file.
- Lines the demo does not list are not changed.

## Examples
| Input | Expected output |
|-------|-----------------|
| Arrow "Runner → Helper" | `agents/cross-runner-chef/AGENT.md` says it may start Helpers, as `cross-helper-chef` |
| Arrow "Helper → Judge" | Not in the diagram: a Helper never starts a Judge |
| `grep -rn "Parallel entries" README.md docs --include=*.md` | Only ADR 0019 and its row in the README |
| ADR 0003, first consequence | "Every verification costs an extra agent, which counts toward `Agents alive at once` (ADR 0019)." |
| `docs/execution-settings.md`, first setting | "Agents alive at once", with a link to the Sub-agent Standard as its default |

## Not shown in the demo
- The picture is drawn from the drafts of Tasks 15.1 to 15.7 and from pstack's `why`, `swarm`, `poteto-mode`, `recall` and `figure-it-out`. The finished files decide: an arrow they do not support is left out, and one they add is drawn.
- Helpers below depth 1 in the lower group may start Helpers of their own. They are left out to keep the picture to one page, because `Helper → Helper` is already drawn.
- Plans 7, 9, 11, 14, 17 and 18 change some of the surrounding lines first. "Today" is the text of 2026-12-06.
