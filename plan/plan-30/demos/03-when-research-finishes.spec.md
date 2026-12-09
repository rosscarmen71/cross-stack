# Spec: What happens when research finishes

## Behaviors
- **Given** research, **when** another skill asked for it, **then** that skill gets only the text and no page opens.
- **Given** you asked for research, **when** it stops partway, **then** the page still opens with what is done and a warning at the top naming the missing part, and the chat starts with "stopped partway" and says to ask again.
- **Given** you asked for research and it finished, **when** it is brainstorming and you said "save that", **then** the page opens by itself and the chat gives each direction people take with one line on why, and the link, and the text and the page are saved side by side in <code>research/</code>, which git ignores on this computer.
- **Given** you asked for research and it finished, **when** it is brainstorming and you did not say "save that", **then** the page opens by itself and the chat gives each direction people take with one line on why, and the link, and the page stays only in the computer's temp folder, and nothing is added to the project.
- **Given** you asked for research and it finished, **when** it is choosing a way and you said "save that", **then** the page opens by itself and the chat gives the pick and why, the strong ways in one line, and how many were left out, and the link, and the text and the page are saved side by side in <code>research/</code>, which git ignores on this computer.
- **Given** you asked for research and it finished, **when** it is choosing a way and you did not say "save that", **then** the page opens by itself and the chat gives the pick and why, the strong ways in one line, and how many were left out, and the link, and the page stays only in the computer's temp folder, and nothing is added to the project.
- **Given** you asked for research and it finished, **when** it is one fact and you said "save that", **then** the page opens by itself and the chat gives the fact, and the link, and the text and the page are saved side by side in <code>research/</code>, which git ignores on this computer.
- **Given** you asked for research and it finished, **when** it is one fact and you did not say "save that", **then** the page opens by itself and the chat gives the fact, and the link, and the page stays only in the computer's temp folder, and nothing is added to the project.
- **Given** you asked for research and it finished, **when** it is anything else and you said "save that", **then** the page opens by itself and the chat gives what it would follow and why, what is agreed, each disagreement in one line, and what to change in your idea, and the link, and the text and the page are saved side by side in <code>research/</code>, which git ignores on this computer.
- **Given** you asked for research and it finished, **when** it is anything else and you did not say "save that", **then** the page opens by itself and the chat gives what it would follow and why, what is agreed, each disagreement in one line, and what to change in your idea, and the link, and the page stays only in the computer's temp folder, and nothing is added to the project.

## Rules
- Only you opening research gets a page. Another skill never does.
- "Save that" counts at any time in the same chat, not only when you ask.
- Nothing goes into the project unless you say to save.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-plan` asks for login research | No page. /cross-plan carries on with the text |
| You ask about login, and the connection drops after 2 parts | A page with a warning that "stay signed in" is missing |
| You ask to brainstorm, then later say "save that" | 4 directions in the chat, the page, and both files in `research/` |

## Not shown in the demo
- What the chat and page look like. Demos 01 and 02 show that.
