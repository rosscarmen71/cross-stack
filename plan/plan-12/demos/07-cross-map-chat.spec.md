# Spec: Cross-map: one research session as a chat, as a slide deck

`07-cross-map-chat.html` is a 7-slide mock transcript of one full research session on the Verification Layer redesign map: the ticket "Tagging work-in-progress tests" ("How do test frameworks tag work-in-progress tests?"). Each slide adds the next messages; earlier messages stay visible but dimmed; a side panel shows the map changing. It adds no new behavior: everything below follows specs 02, 03 and 04, and the deck must never contradict them.

## Behaviors
- **Given** the deck is open, **when** you press the right or left arrow key, **then** the next or previous slide shows, only one slide is visible at a time, the slide number ("n / 7") is visible on every slide, and the chat on slide n shows every message of slides 1 to n.
- **Given** slide n, **when** it is shown, **then** the messages added on slide n are at full size and outlined, and the messages of earlier slides are smaller and dimmed.
- **Given** slide n, **when** it is shown, **then** the side panel shows the "now" line, the three tickets that matter here with their type and state, and Decisions so far; whatever changed on this slide is highlighted in yellow.
- **Given** slide 1, **when** it is shown, **then** a fresh agent has claimed "Tagging work-in-progress tests" in this chat and says it marked the ticket first, so no other chat can edit it; the panel shows it as claimed.
- **Given** slide 2, **when** it is shown, **then** the research runs in the background, the panel shows it as running in the background, and cross-map says that a fresh agent works the next takeable ticket, "Wording Checks that guard an agent rule", meanwhile.
- **Given** slide 3, **when** it is shown, **then** the other ticket closes, the fog item graduates into the new grill "Graduated vs plan Checks in the Layer View" blocked by "Tagging work-in-progress tests", and the findings arrive as 3 short points, each with a source labelled as made up and no real link.
- **Given** slide 4, **when** it is shown, **then** the agent asks exactly one question, in the format `❓ **Q1** - **title**: body` followed by `➡️` a recommended answer, offers an explanation or example, and says the choice is yours.
- **Given** slide 5, **when** it is shown, **then** your answer to Q1 is in the chat and the agent asks the next round, here only Q2 because it depended on Q1, with a recommended answer.
- **Given** slide 6, **when** it is shown, **then** you answer Q2, the ticket closes with your decision as its answer and the findings file linked, and the panel shows it as closed.
- **Given** slide 7, **when** it is shown, **then** Decisions so far gains one line for the ticket (its name as a link, then the gist), and "Graduated vs plan Checks in the Layer View", which it was blocking, is takeable; the "now" line says "Waiting: none." and names that ticket.

## Rules
- The agent never decides for you: every decision in the chat is typed by you, and every `➡️` is only a recommendation.
- Only one question is on the table at a time.
- The research agent runs in the background; tickets that need you run one at a time.
- The ticket is claimed before any other work.
- Tickets are named, never numbered.
- The deck is one self-contained HTML file: inline CSS and JavaScript, no external requests; it follows the viewer's light or dark setting; each slide fits 1280 by 800 without scrolling.
- The three sources are labelled "fake" and carry no URL.
- The deck is throwaway demo tooling: nothing in it reads or writes the project.

## Examples
| Input | Expected output |
|-------|-----------------|
| Slide 1 | Two messages: cross-map announces the claim with the question; the agent says it is claimed. Panel: "Tagging work-in-progress tests" claimed |
| Slide 3 | Three numbered findings (name prefix, tags or markers, separate folder), each followed by a "[fake: ...]" source label |
| Slide 4 | `❓ Q1 - How should a work-in-progress test be marked?`, then `➡️ A name prefix: it works in every runner and is easy to remove.` |
| Slide 6 | You say "At graduation."; the ticket closes with "you decided to tag work-in-progress tests with a name prefix, and remove it at graduation" and the findings linked |
| Slide 7 | Decisions so far shows "Tagging work-in-progress tests: tag work-in-progress tests with a name prefix, and remove the prefix at graduation."; "Waiting: none. Graduated vs plan Checks in the Layer View is takeable." |

## Not shown in the demo
- Real timing: research takes minutes to hours; the deck shows none.
- The other session (the grill on "Wording Checks that guard an agent rule") is only mentioned, not shown, and the user answering it is not shown.
- The deck shows rendered chat: the `**bold**` marks of the question format appear as bold text, not as asterisks.
- The real findings and sources: all three findings and their sources are made up. Real findings are saved in `research/` by `/cross-research` and linked from the ticket.
- Error cases: research that fails, or you stopping before you decide (the ticket would stay open with the findings kept).
- 🟡 The session is placed in time after step 3 of the walk in demo 04 (the wording grill has just closed and "Graduated vs plan Checks in the Layer View" exists). Demo 04 itself has the research run in the background from the start and the decision arrive after other steps; the deck skips those steps.
- 🟡 Which ticket is worked meanwhile ("Wording Checks that guard an agent rule") and that it closes between slides 2 and 3 are invented timing. Demo 04 has it closed at step 3.
- 🟡 The wording of every message is made up, including: "I marked it in the ticket first, so no other chat can edit it", "Starting the research now, in the background", "Only a recommendation. The choice is yours."
- 🟡 The three findings (name prefix, tags or markers, separate folder), their sources, and the questions Q1 ("How should a work-in-progress test be marked?") and Q2 ("When does the prefix come off?") with their recommended answers are invented. Only the final decision comes from demo 04.
- 🟡 The panel shows the ticket "Tagging work-in-progress tests" as "claimed" (not running) from slide 3 while the agent grills you on the findings. The specs decide that a claimed ticket is worked by a fresh agent; they do not say how the map labels a research ticket whose background research is done.
- 🟡 The close of the ticket (slide 6) and the line on the map and the unblocking (slide 7) are split across two slides to show each step; the specs decide that the map gains its line after every closed ticket, not the order of the two.
- 🟡 The panel shows only three tickets, and Decisions so far shows only the lines of this session; the gist of "Wording Checks that guard an agent rule" is shortened from demo 04's wording.
- 🟡 A fresh agent claiming "Graduated vs plan Checks in the Layer View" is only announced ("claims it next"), not shown.
- 🟡 The side-panel legend ("Yellow = changed on this slide...") and the slide titles are demo tooling.
