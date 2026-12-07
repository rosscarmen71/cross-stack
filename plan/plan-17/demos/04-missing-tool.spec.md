# Spec: When a skill's tool is missing

## Behaviors
- **Given** an adapted pstack skill is started in Claude Code, **when** it needs no outside tool, **then** it runs normally.
- **Given** an adapted pstack skill is started in Claude Code, **when** it needs an outside tool (TLA+ for statechart, a video renderer for ketchup-video, a prover for the formal-verification skills) and the tool is installed, **then** it runs normally with the tool.
- **Given** an adapted pstack skill is started in Claude Code, **when** it needs an outside tool and the tool is not installed, **then** it stops before changing anything, names the missing tool and the exact command to install it, and ends without changing any file and without falling back to a weaker method.

## Rules
- Skills that need an outside tool: `statechart` (TLA+ tools), `ketchup-video` (a video renderer), `create-formal-verification-skill` and `maintain-formal-verification-skill` (the prover or model checker they pick), `control-ui` (a browser driver) and `control-cli` (a terminal driver). Any other adapted skill that turns out to need an outside tool follows the same tree.
- `control-cli` counts its terminal driver as installed when tmux or Python's `pty` can do the task. `pty` cannot show a rendered screen, so a task that needs one counts tmux as the missing tool.
- The tool check happens before the skill changes any file.
- The message names the missing tool and gives one install command that can be copied and run as is on macOS.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/statechart` with no TLA+ tools installed | Stops; names TLA+ tools and an install command; `git status` shows no change |
| `/statechart` with TLA+ tools installed | Runs the model check and draws the Mermaid statechart |
| `/bro` (needs no outside tool) | Runs normally |

## Not shown in the demo
- How the skill detects the tool (a command lookup, a version call).
- The exact install command for each tool, which the adapted skill fixes.
- Behaviors on operating systems other than macOS.
