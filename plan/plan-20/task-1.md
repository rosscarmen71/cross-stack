# Sub-plan: Tickets keep your words

**plan-id:** 20  ·  **task-id:** 20.1  ·  **Date:** 2026-12-08  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none


## Goal
Make `/cross-map` keep what the user says in a ticket in full, and have the next chat open with what it understood, so the user never explains something twice.

## Why
- **Why the user wants this:** "I don't wanna lose context." A ticket once got three separate quotes in place of the user's whole message, and the next chat "kind of lost some of why I really loved it". The full text had to be found in the old chat and added.
- **Why this result:** "You should have a biased towards including more information than too little."

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- One PR for each map, research saved in tickets, and the other changes to `/cross-map`. They belong to [Plan: One PR for each map](https://github.com/rosscarmen71/cross-stack/issues/95).
- Tickets and maps that already exist are not changed.

## Permissions
- None beyond the plan, which has none.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
When the user explains something in a `/cross-map` chat, the ticket it is about holds their whole message word for word, with what was going on when they said it. The next chat on that ticket reads all of it, and opens with what the user wants and why, plus its first questions, so they never have to explain it again.

### Final Verification
- `plan/plan-20/demos/01-ticket-before-and-after.html` (+ `.spec.md`): the *sharpen* story in 3 steps, today and after this plan: what you say, what the ticket holds, and how the next chat opens. Playbook: `interactive-prototype`.
- `plan/plan-20/demos/02-what-happens-to-what-you-say.html` (+ `.spec.md`): a tree of where each kind of message ends up, including private parts and passwords. Playbook: `decision-tree`.
- When the user says "include what I just said", or something like it, their whole message goes into the ticket word for word, however long it is, even if part of it is about something else.
- When they don't ask, their words still go in, in full, whenever they explain why, say what they love or hate, or give an example. When it is unclear whether something matters, it goes in.
- "Their words" means the whole message, never only the part with the reason. A summary may sit beside it but never replaces it.
- A ticket holds as much as it needs: the question, then the user's words in full, then what was going on when they said them. It still settles one question. The rule that a ticket's text is "Only the question" is gone.
- A message about two or more tickets goes into each of them in full.
- The message that starts a new map goes into the map's Notes in full, because every chat reads them.
- A plain answer such as "yes" or "2" is not copied in as a message of its own.
- Dictation mistakes stay as they are, with a guess at what was meant beside them.
- A new chat on a ticket reads all of it before asking anything. It opens with a few lines on what the user wants and why, together with its first questions, so the user can correct it right away.
- Passwords and keys never go in, and nobody is asked about them.
- On a tracker strangers can read, it asks before posting anything private: the user's own life (such as being ill), a person strangers could identify (a full name with a phone number), and real money or someone else's business (what the gym pays). Blunt opinions about the work, people nobody could identify, and ideas for the project go straight in. On a no, only that part is left out, and the ticket shows `[left out: private]` where it was.
- Tickets that already exist are not changed.
- Proof: the skill is run on 3 different pretend requests (a normal one, a hard one, and one where it should hold back), judged on qualities by two judges on different models, and the user reads all 3 results, as [How does /cross-verification decide on its Checks?](https://github.com/rosscarmen71/cross-stack/issues/43) settled.
- It has failed if the user has to explain something again that they already said in an earlier chat.
- The 3 pretend requests: **normal**, a ~500-word dictated message, then "add what I just said to that ticket" (the ticket has every word in order, and a new chat on it opens with the user's reason). **Hard**, a long message the user does not ask to save, about two tickets, with someone else's phone number and a pasted key (both tickets get the whole message, it asks about the number first and on a no shows `[left out: private]`, the key is nowhere and is not asked about). **Hold back**, "yes, 2" and "the last version was garbage" (nothing is copied as a message, and it asks about nothing). They run against a pretend GitHub that records what would be posted, so the user's real issues never change.

**Non-negotiables (what)**
- N1: No word of a message that goes in is cut, changed or moved. A guess at a dictation mistake sits beside the words, never in place of them. **Verify by:** comparing the ticket text with the message, character by character, in the normal and hard runs.
- N2: On a tracker strangers can read, nothing private goes in without the user's yes. **Verify by:** in the hard run, the pretend GitHub records no post with the phone number before the answer, and none after a no.
- N3: No password or key ever goes in a ticket. **Verify by:** in the hard run, the key appears in nothing the pretend GitHub recorded.



## Current Delta
- **Start from GitHub's main.** The user's folder is behind it: `/cross-prototype` changed `skills/cross-map/SKILL.md` and `playbooks/prototype.md` there (merged in PR 63), and those changes are not in the folder.
- `skills/cross-map/templates/ticket.md`, "The ticket's text": "Only the question." Nothing makes room for the user's words or what was going on.
- `skills/cross-map/templates/ticket.md`, "Notes": asks for "the user's reasons", which invites a summary. Nothing says to keep their words. "The answer" has no place for them either.
- `skills/cross-map/SKILL.md`, "Tickets": "Its body is the question, sized to one 100K token agent session", with a body that is only `## Question`.
- `skills/cross-map/SKILL.md` says nothing about "add what I just said to that ticket", about keeping the user's words when they don't ask, or about private parts and passwords in them.
- `skills/cross-map/SKILL.md` step 3.6: "Read its earlier notes first." It does not say to read the whole ticket, or to open with what the user wants and why.
- `skills/cross-map/SKILL.md` step 2 (charting): the message that starts a map has no place in the map's Notes.
- `skills/cross-map/trackers/local.md`: a local ticket file is only the name, type, state, what it waits for and `## Question`.
- `skills/cross-map/trackers/github.md`: GitHub takes at most 65,536 characters in one comment, and nothing says what to do with a longer message. Words in the user's message such as `@name` notify that person on GitHub.
- `skills/cross-map/playbooks/grill.md`, "Leaves Behind": "notes with what was settled, what is open and the user's reasons".
- `skills/cross-map/SKILL.md` non-negotiable "Show names, never bare numbers" replaces every `#<number>`, which would change the user's own words.
- No test checks any of this today. The only test of `/cross-map` is its hook, `test/hooks/test_guard_cross_map.py`.



## How 
- Build on GitHub's main, not on the user's folder, which is behind it.
- Change only the lines that clash, in `skills/cross-map/SKILL.md`, `templates/ticket.md`, `trackers/github.md`, `trackers/local.md` and `playbooks/grill.md`. Keep the original wording everywhere else.
- When a ticket is made, the user's words go in its text, after the question. Words added later go in a comment, because earlier text is never edited.
- A message longer than one GitHub comment (65,536 characters) is split over comments that follow each other, each marked "part 1 of 2" and so on, with nothing lost at the joins.
- An `@name` in the user's words is put in code style so that nobody gets a notification. Nothing else in the words changes.
- The rule that replaces `#<number>` with a ticket's name does not apply inside the user's words.
- The tests use a pretend GitHub that records what would be posted. Nothing is posted to the real tracker.

### How out of scope
- Any change to `agents/hooks/guard-cross-map.py`.



## Context
- [map] Grill: How do your own words get into a ticket in full?: https://github.com/rosscarmen71/cross-stack/issues/68
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- The two demos are the plan's own: `plan/plan-20/demos/01-ticket-before-and-after.html` and `plan/plan-20/demos/02-what-happens-to-what-you-say.html`, with their spec files.