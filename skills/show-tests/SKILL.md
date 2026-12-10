---
name: show-tests
description: Open the picture of the project's tests, the Layer View, when the user asks to see, open or check the state of their tests or what is tested ("show me my tests", "what's tested?", "open the picture of my tests", "run my tests").
---

# Show tests

A part, not a door: use it whenever the user asks, and never offer it.

## Steps

1. Only when the user asked to **run** the tests ("run my tests"), first run the `**Run all:**` command of `<verification home>/coverage/layer.md` from the project root. Nothing else ever runs a test.
2. From the project root, run `python3 <stack>/tools/show-layer`, where `<stack>` is two folders above this file's real location (`~/.claude/skills/show-tests` is a link to it). It builds the page from the latest Run Record and the Coverage Maps, and opens it.
3. Answer in one message of at most 3 lines, from what it printed:
   * **Exit 0, with a Run Record:** its first line, then `Opened: <its second line>`.
   * **Exit 0, no Run Record yet:** its first line, which gives the run command, then `Opened: <its second line>`.
   * **Exit 3, filed by plan:** its one line. No page opens.
   * **Exit 2, no layer:** its one line, which offers `/cross-verification`, ending "(yes/no)". No page opens.

Never change a file, and never open anything but the page.
