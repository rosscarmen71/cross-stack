# Spec: A ticket, before and after

## Behaviors
- **Given** the user has explained at length why something matters and asked for it word for word, **when** the ticket is written, **then** its text has the question, then "What the user said, in full" with the whole message in the order it was said, then "What was going on".
- **Given** a dictated message with words that came out wrong, **when** it goes into the ticket, **then** the words stay as they are and a guess at what was meant sits beside them.
- **Given** a ticket with the user's words in it, **when** a new chat starts on it, **then** it reads the whole ticket first, and its first message opens with a few lines on what the user wants and why, followed by its first questions in the same message.
- **Given** a summary is written, **when** the ticket is saved, **then** the summary sits beside the user's words and the words are still there in full.

## Rules
- Nothing in the user's message is cut, reordered or replaced by a summary.
- The ticket still settles one question.
- The opening lines of the next chat must name the reason the user gave, not only what they asked for.

## Examples
| Input | Expected output |
|-------|-----------------|
| The ~500-word message about *sharpen*, ending "put Word for Word what I've been describing" | The ticket holds all ~500 words in order, under "What the user said, in full" |
| A new chat on that ticket | Opens with "What I understood": only the one line of *sharpen* matters, it should run through the whole stack, rewriting the request doesn't. Then Q1 |

## Not shown in the demo
- The message is shortened with […] in the demo. The real ticket has every word.
- Where each kind of message goes, and private parts: see 02-what-happens-to-what-you-say.
- Local maps (files, not GitHub) get the same sections in the ticket file.
