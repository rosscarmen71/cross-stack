
# Plan: Tickets keep your words

**id:** 20  ·  **Date:** 2026-12-08  ·  **Status:** approved

>Note: all plans within a project must have a unique numeric `id`.

>Note: the `date` of the plan is the date that the plan was created by the user unless otherwise specified.

>Note: the status options are as follows:
* `writing in progress`: the plan is not completed being written, you are currently in the process of writing the plan or creating the demos and verification specifications.
* `draft`: the plan is done being written, but has not been approved to be acted upon yet.
* `approved`: the plan has been approved and may be acted upon.
* `in progress`: one or more agents (or a person) are currently working to fulfill the plan. 
* `paused`: the plan was previously `in progress`, however, progress has been put on hold for the time being. The plan has had some work towards it, but is not complete and is not currently being worked on.
* `done`: the plan has been fully executed and approved by the user as being completed, meaning that all of the requirements have successfully been met.
* `discarded`: the plan is no longer wanted. All progress towards the plan, user or agent wise should be halted and not resumed.

## Goal
Make `/cross-map` keep what the user says in a ticket in full, so that the next chat understands it as deeply as the one it was said in.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** "I don't wanna lose context." A ticket once got three separate quotes in place of the user's whole message, and the next chat "kind of lost some of why I really loved it". The full text had to be found in the old chat and added.
- **Why this result:** "You should have a biased towards including more information than too little."

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- One PR for each map, research saved in tickets, and the other changes to `/cross-map`. They belong to [Plan: One PR for each map](https://github.com/rosscarmen71/cross-stack/issues/95).

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
When the user explains something in a `/cross-map` chat, the ticket it is about holds their whole message word for word, with what was going on when they said it. The next chat on that ticket reads all of it, and opens with what the user wants and why, plus its first questions, so they never have to explain it again.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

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

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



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

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- Build on GitHub's main, not on the user's folder, which is behind it.
- Change only the lines that clash, in `skills/cross-map/SKILL.md`, `templates/ticket.md`, `trackers/github.md`, `trackers/local.md` and `playbooks/grill.md`. Keep the original wording everywhere else.
- When a ticket is made, the user's words go in its text, after the question. Words added later go in a comment, because earlier text is never edited.
- A message longer than one GitHub comment (65,536 characters) is split over comments that follow each other, each marked "part 1 of 2" and so on, with nothing lost at the joins.
- An `@name` in the user's words is put in code style so that nobody gets a notification. Nothing else in the words changes.
- The rule that replaces `#<number>` with a ticket's name does not apply inside the user's words.
- The tests use a pretend GitHub that records what would be posted. Nothing is posted to the real tracker.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Grill: How do your own words get into a ticket in full?: https://github.com/rosscarmen71/cross-stack/issues/68
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 20.1 | Tickets keep your words | `plan/plan-20/task-1.md` | `skills/cross-map/SKILL.md`<br>`skills/cross-map/templates/ticket.md`<br>`skills/cross-map/trackers/github.md`<br>`skills/cross-map/trackers/local.md`<br>`skills/cross-map/playbooks/grill.md` |  | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
