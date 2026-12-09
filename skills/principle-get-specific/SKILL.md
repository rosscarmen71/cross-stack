---
name: principle-get-specific
description: Apply when the user states a want with a vague word (better, faster, clean, enough, nice, soon, some) and you are about to accept it as the definition of what they want.
disable-model-invocation: true
---

# Get Specific

A vague word hides the real want. "Faster", "cleaner" or "enough" can each mean a dozen different results, and the agent that accepts one guesses which, then builds the wrong thing with confidence. A statement is specific when it holds a number, an example or a named thing that two people would read the same way.

When a want carries a vague word, name the word and ask for the number, example or named thing behind it, offering a concrete guess the user can accept or correct: "Faster than what? Under 2 s on a 4G phone?" Keep asking on that statement until it is concrete.

Do not ask about a word the project's `GLOSSARY.md` defines when the user uses it in that sense. Ask only if they seem to mean something else. When the user says a word has no specific meaning, keep it as they said it and move on.

Push the user, and back off only when they say "it's fine" (or "ok", "good enough", "move on"). That ends the follow-ups on that one statement only, not on the rest of the interview. Keep the answer as given and mark it 🟡, so the read-back and the plan show it was accepted as given rather than made specific.
