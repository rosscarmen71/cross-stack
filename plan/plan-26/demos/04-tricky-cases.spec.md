# Spec: Tricky cases and failures

## Behaviors
- **Given** a word defined in `GLOSSARY.md`, **when** the user uses it in that sense, **then** the interview does not ask what it means.
- **Given** an interview with no plan, **when** the user says no to adding its words and decisions, **then** nothing is written and it does not ask again.
- **Given** a waiting word changes later in the same plan, **when** it is saved, **then** only the newest text is in the plan.
- **Given** another unfinished plan has a waiting word or decision that clashes, **when** `/cross-plan` would save the new one, **then** it asks the user which is right first.
- **Given** a plan is discarded, **when** it is dropped, **then** `GLOSSARY.md` and `docs/adr/` are unchanged.
- **Given** the user asks for an explanation, **when** no outside fact would help, **then** the reply is a picture and the same question again, with no offer of research.

## Rules
The interviews have failed if any of these happens:
1. It asks the user to define a word already defined in this chat or in the glossary.
2. It lets a vague word of the user's through without asking what they mean.
3. The user says "too broad" and the next round isn't split into smaller questions.
4. It offers research with an explanation when no outside fact would help.
5. It runs a big search without a yes, or starts a helper agent just to open one file.
6. `grill-how`, `grill-non-negotiables` or `grilling` asks a question that could be drawn, with no drawing.
7. It shows more than 5 choices, or a filler choice.
8. It asks the user about a choice they would never notice, such as a file name.
9. A hard-to-undo pick isn't first on its "I decided these" list, or a pick is missing from the list.
10. `GLOSSARY.md` or `docs/adr/` changes while a plan is being written.
11. An interview with no plan writes them without the user's yes.
12. Any of the four removed skills can still be started, or is named outside `plan/`, `test/fixtures/` and `.git/`.

## Examples
| Input | Expected output |
|-------|-----------------|
| "add a sketch for each option" (Sketch is in the glossary) | No question about "sketch" |
| "I don't get what a seam is" | Drawing, then the same question; no research offer |

## Not shown in the demo
- The chats are invented. What must match is which side of each pair happens.
