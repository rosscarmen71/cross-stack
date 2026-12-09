# Spec: Before and after

## Behaviors
- **Given** you ask `/cross-research` today, **then** the whole report is pasted into the chat as it is, and a file is saved only if you asked when you made the request. **After this plan**, the chat gives the key points and a link, and the page opens by itself.
- **Given** another skill asks, **then** it gets the text before and after this plan, and never a page.
- **Given** you say "save that" after reading, **then** before this plan nothing is saved, because saving had to be decided when you asked. After it, the text and the page are saved in `research/`.

## Rules
- What a report says, and its order, does not change. Plan 27 owns it.
- You can still keep chatting while research runs, the question-before-starting rule stays, and the rules for trusting sources stay.
- Research stays switched off. This plan changes none of the places that say so, and lists all of them:
  - `rules/cross-doors.md`: never offer it until you say it's ready
  - `skills/cross-map/playbooks/research.md`: the "Switched off" note, which `skills/cross-map/SKILL.md` points to
  - `skills/cross-prototype/SKILL.md`: "Never run or offer", with no "until ready"
  - `skills/cross-plan/SKILL.md`: the old web-search stand-in line, held by `test/plan_2/test_plan_level.py` and the fixture `test/fixtures/plan-3/baseline/skills/cross-plan/SKILL.md`
  - `README.md`: describes the switch
  - Claude's saved notes for this project (outside the repo)
  - Plans 19, 21, 23, 26 and 27, which carry the rule into their builds

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-research` login, today | The whole report pasted in the chat |
| The same, after | Key points in the chat, and a page with the camps side by side |
| "save that" after reading, today | Nothing saved |
| The same, after | `research/03-login.md` + `.html` |

## Not shown in the demo
- The full page (demo 01) and the chats (demo 02).
- The list is as found on 2026-12-09. Plans built before this one may add or move lines, and the build updates the list.
