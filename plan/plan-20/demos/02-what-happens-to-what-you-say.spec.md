# Spec: What happens to something you say

## Behaviors
- **Given** you say something in a /cross-map chat, **when** it is only a plain answer such as "yes" or "2", **then** it is not copied in as a message of its own, and only the answer is recorded.
- **Given** you say something in a /cross-map chat, **when** you asked to include it, or it says why, what you love or hate, or gives an example, nothing in it is private, and it is about one ticket, **then** that ticket gets your whole message, word for word.
- **Given** you say something in a /cross-map chat, **when** you asked to include it, or it says why, what you love or hate, or gives an example, nothing in it is private, and it is about two or more tickets, **then** each of them gets your whole message, word for word.
- **Given** you say something in a /cross-map chat, **when** you asked to include it, or it says why, what you love or hate, or gives an example, nothing in it is private, and it starts a new map, **then** the map's Notes get your whole message, word for word.
- **Given** you say something in a /cross-map chat, **when** it should go in and part of it is a password or key, **then** it goes in word for word with the password or key left out, and you are not asked.
- **Given** you say something in a /cross-map chat, **when** it should go in, part of it is about your own life, a person strangers could identify, or real money or someone else's business, and you say it can go in, **then** it goes in word for word.
- **Given** you say something in a /cross-map chat, **when** it should go in, part of it is about your own life, a person strangers could identify, or real money or someone else's business, and you say no, **then** it goes in with only that part replaced by [left out: private].

## Rules
- "Does it go in?" is yes when you asked to include it, or when it says why, what you love or hate, or gives an example. When that is unclear, it is yes.
- "Your whole message" is the whole message, never only the part with the reason.
- A summary may sit beside your words, but never replaces them.
- Dictation mistakes stay as they are, with a guess at what was meant beside them.
- It asks before posting something private only where strangers can read the tracker. In a private tracker, or local files, it goes in without asking (passwords and keys are still left out).

## Examples
| You say | Where it ends up |
|---|---|
| "Add what I just said to that grill ticket" after a long message | The ticket, with the whole long message |
| A ramble about why you love one line of *sharpen*, without asking | The ticket, with the whole ramble |
| "yes" | Recorded as your answer, not copied as a message |
| "Sam Lee at the gym tried it. Their number is 555-0100", then "no" to posting | The ticket, with that sentence as [left out: private] |
| A message with an API key in it | The ticket, with the key left out, and no question |

## Not shown in the demo
- How the words are laid out in the ticket, and what the next chat says. Demo 01 shows that.
- A message that is both about two tickets and has a private part: each ticket gets it, and you are asked once.
