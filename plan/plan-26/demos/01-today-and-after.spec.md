# Spec: Interviews, today and after

"Interviews" means `grill-what`, `grill-how`, `grill-non-negotiables` and `grilling`, whether the user starts them or `/cross-plan` or `/cross-map` runs them.

## Behaviors
- **Given** the user uses a vague word that is not in the glossary, **when** an interview answers, **then** it asks what they mean, with concrete candidates. **When** the user says there is no specific meaning, **then** it keeps the word as given and moves on.
- **Given** a word the glossary already defines, **when** the user uses it in that sense, **then** the interview does not ask about it. It asks only if the user seems to mean something different.
- **Given** the user says "too broad" or answers a question vaguely, **when** the next round is sent, **then** that question is split into smaller questions, each with a recommendation, without the user asking.
- **Given** the user lacks background for a question, **when** the interview replies, **then** it explains with a picture and asks the same question again.
- **Given** the user does not understand the same topic a second time, **when** the interview replies, **then** it explains it a different way and offers to look for a good outside explanation.
- **Given** outside facts would help, or the recommendation is only a guess, **when** the interview recommends, **then** it says it is guessing and offers research. **Given** no outside fact would help, **then** it offers none, including when explaining.
- **Given** the interview is not sure what a professional would do, **when** one or two trusted pages would settle it, **then** it reads them without asking and names the page in one line. A search beyond that runs only on the user's yes.
- **Given** a question needs a fact from the project that one or two file reads can give, **when** the interview looks it up, **then** it reads the files itself, with no helper agent.
- **Given** a question that can be drawn, **when** any of the four interviews asks it, **then** the question has a drawing.
- **Given** the interview gives multiple choice, **when** it lists options, **then** there are 2 to 4 good, clearly different options (never more than 5), with one recommended and why. With only one good answer, it says so and asks whether the user agrees.
- **Given** a choice the user would notice (what they see, wait for, pay, lose or have to do), **when** it comes up, **then** it is put to the user. **Given** a choice the user would not notice, **then** the agent decides it and lists it under "I decided these" in the read-back, with every hard-to-undo pick first and marked ⚠.
- **Given** a plan is being written, **when** the user settles a new word or a big decision, **then** its exact text is saved in the plan's `New Words And Decisions` section, and `GLOSSARY.md` and `docs/adr/` do not change.
- **Given** a word in that section changes later in the same plan, **when** it is saved, **then** the section holds only the newest text.
- **Given** no plan is being written, **when** an interview ends with new words or big decisions, **then** it shows their exact text and writes them to `GLOSSARY.md` or `docs/adr/` only on the user's yes. On a no, nothing is written.
- **Given** another unfinished plan already has a waiting word or decision, **when** `/cross-plan` saves one that clashes with it, **then** it asks the user which is right before saving.

## Rules
- An interview never offers research merely because the user asked for an explanation.
- No choice is silently assumed: every choice is either asked or listed under "I decided these".
- A dropped plan leaves `GLOSSARY.md` and `docs/adr/` exactly as they were.
- A waiting decision record in a plan has no number.

## Examples
| Input | Expected output |
|-------|-----------------|
| "the colors should be subtle" | Asks what "subtle" means, with drawn candidates |
| "that's too broad" | Next round: Q1a, Q1b, Q1c, each with a recommendation |
| "I don't know what that means here" | Picture, then the same question |
| Confused about the same thing twice | A different explanation, and an offer of an outside one |
| "Which file holds the color code?" | Not asked. Listed under "I decided these" |
| "How are colors saved?" (not visible, hard to undo) | Not asked. First on the list, marked ⚠ |
| "Call it a Color Tag", inside a plan | Saved in `New Words And Decisions`. Glossary unchanged |
| "Call it a Color Tag", no plan, user says no | Nothing written |

## Not shown in the demo
- The chats are invented. Real wording will differ. What must match is when the interview asks, draws, splits, offers research, looks things up and writes docs.
- The calendar app, plan 30 and plan 31 are made-up examples.
- The page named in scene 5 stands for any trusted page.
- How questions are worded and drawn in detail belongs to Map: Interview questions that are clear the first time.
