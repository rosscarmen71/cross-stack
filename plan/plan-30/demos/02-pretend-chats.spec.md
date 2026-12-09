# Spec: Pretend chats

## Behaviors
- **Given** you ask for research yourself, **when** it starts, **then** the chat says in one line what it is looking up, and nothing opens. You can keep chatting about other things.
- **Given** the research finishes, **then** the page opens by itself in a new browser tab, and the chat gives the key points, then the page's link and whether it is saved.
- **Given** most research, **then** the key points are what it would follow and why, what is agreed, each disagreement in one line, and what to change in your idea (when you gave one).
- **Given** brainstorming, **then** the key points are each direction people take, with one line on why.
- **Given** `research-options`, **then** the key points are the pick and why, the strong ways in one line, and how many were left out.
- **Given** a one-fact answer, **then** the chat gives the fact, and the page still opens.
- **Given** you say "save that" (or any clear ask to keep it) at any time later in the same chat, **then** the text and the page are saved side by side in `research/`, and the chat names both files.
- **Given** the run stops partway, **then** the chat starts with "stopped partway", names the missing part and says to ask again. The page opens with the same warning.
- **Given** another skill asks for research, **then** no page opens, and that skill gets only the text.
- **Given** you type `find-best-practice` or `research-options`, **then** you get the same chat message and page `/cross-research` would give.
- **Given** two requests in one chat, **then** each opens its own tab, and the first stays open.

## Rules
- The chat message alone always says what to follow and why. When brainstorming, it says which directions there are.
- The chat always ends with the page's link, even after the tab has opened.
- Nothing is saved into the project unless you ask. A saved report never reaches GitHub.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-research` login, then chatting about tags | The tag work is done meanwhile, then the key points and a login tab |
| "save that" after reading | `research/03-login.md` and `research/03-login.html` appear, and git ignores them |
| `/cross-plan` needs login research | /cross-plan carries on with the text, and no tab opens |

## Not shown in the demo
- How long research really takes. The waits shown are examples.
- The pages are shown small. Demo 01 shows them in full.
- The exact wording of each message, which follows the report.
