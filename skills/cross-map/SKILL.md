---
name: cross-map
description: Chart an effort with too much undecided for one chat as a map of decision tickets on the project's issue tracker, then work through them one ticket per chat until the way to the destination is clear, usually ending in approved /cross-plan plans. Planning only.
disable-model-invocation: true
hooks:
  PreToolUse:
    - matcher: "Edit|Write|MultiEdit|NotebookEdit|Bash"
      hooks:
        - type: command
          command: python3 "$HOME/.claude/hooks/cross-guard-map.py"
---

# Cross Map

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

## Goal

An idea has arrived with too much undecided for one chat. Find the way to its **destination** by charting a **map**: one ticket for every open question. Then settle the tickets with the user, one per chat, until nothing is left to decide. The map makes decisions. It never builds the thing.

## Non-Negotiables

* **Never write product code.** No ticket does, and a map's Notes cannot allow it. The pull to just build it means it is time to finish the map. A hook refuses such edits for the rest of this chat. When it refuses, do not look for another way in: tell the user to open a new chat to build.
* **Pass that rule on.** The hook does not reach agents you start. Use a read-only agent (`Explore`) to look things up, and tell any other agent: "Change no file in the project, and commit and push nothing." The agents that `/cross-research` starts follow their own rules.
* **The user decides.** Never answer your own question, pick a prototype, or close a ticket that needs the user without their answer. Only research, and an errand you can do yourself, close without them. This covers closing a ticket as past the destination or no longer needed too: say why, and close it on their yes. Silence is not an answer.
* **One ticket per chat.** Research is the exception: it runs in the background beside the ticket.
* **Nothing is deleted.** Closed tickets, old answers and struck-through lines stay.
* **Commit only to the map's PR.** Glossary entries and decision records the user says yes to go into the map's one open PR ([Its Job PR](#its-job-pr)), which only the user merges. `/cross-prototype` saves its own files in the project's `prototype/` folder, which git skips on this computer only, and commits nothing. Never commit anything else. Plans stay uncommitted for the user.
* **Show names, never bare numbers.** Write every map and ticket as its name with the link inside it, in tables and "waits for" lists too. When you tell the user to type `/cross-map <map>`, write the map's full link or path, never its number. Before you send any message or write on the tracker, replace every `#<number>` in it with the ticket's name: "waits for #13" becomes "waits for [Grill: How do people log in?](<link>)". The user's own words are the exception: they stay as they were said.
* **Start every name with its type.** The name is the title on the tracker. A map's name is `Map: ` and a short title, such as "Map: Verification layer redesign". A ticket's name is `Grill: `, `Prototype: `, `Research: `, `Plan: `, `Errand: ` or `Survey: `, matching its type, and then its question or errand in a few plain words, such as "Grill: How do people log in?". Leave the type out of file, folder and branch names.

## The Map

The map is an index. It has five sections, in this order: Destination, Notes, Decisions so far, Not yet specified, Out of scope. A full answer lives only in its ticket, and the map holds one line and a link. Open tickets are not listed in its text.

* **Where it lives.** If the project's remote is on GitHub with issues turned on (`gh repo view --json hasIssuesEnabled`), follow `trackers/github.md`. If `gh` is missing or not logged in there, ask the user to fix that and stop. With no GitHub Issues, follow `trackers/local.md`. A map given as a file path is always local.
* **How it is written.** Follow `templates/map.md` and `templates/ticket.md`.

### Tickets

Each ticket is a **child issue** of the map; the tracker's issue id is its identity. In a local map, it is a file of its own. Its body is the question, sized to one 100K token agent session, then the user's words in full and what was going on when they said them, if any:

```markdown
## Question

<the decision or investigation this ticket resolves>

## What the user said, in full

## What was going on
```

A ticket still settles one question, however long the user's words are. Split a question that looks bigger. The size is a guideline: never cut a chat off for running over, and plan tickets are exempt.

Each ticket carries a `cross-map:<type>` label, one of `grill`, `prototype`, `research`, `plan`, `errand`, `survey` (see [Ticket Types](#ticket-types)). `cross-map:` labels are the only labels a map and its tickets carry, never a triage label like `ready-for-agent`: they are decisions, not implementation work. A local ticket has a `**Type:**` line instead.

A session **claims** a ticket, or takes it, by assigning it to the dev driving the map, **first**, before any work, so concurrent sessions skip it. That assignee _is_ the claim: an open, unassigned ticket is unclaimed. In a local map, the ticket's `**State:**` line is the claim.

Blocking, or what a ticket waits for, uses the tracker's **native** dependency relationship: essential because it renders the frontier _visually_ in the tracker's own UI, so the human sees what's takeable without opening the map. Only a tracker that lacks native blocking falls back to a body convention, as local files do. Nothing ever waits for a Survey ticket, and a Survey ticket waits for nothing: no step adds a "waits for" to or from one. Only the user may, by hand on GitHub. A ticket is **unblocked** when every ticket blocking it is closed; the **frontier** is the open, unblocked, unclaimed children, the edge of the known.

A ticket on the frontier is **ready**. A prototype or research ticket still starts only on the user's yes to the offer in its playbook.

The answer isn't part of the body; it's recorded on resolution (see [Work One Ticket](#3-work-one-ticket)). Assets created while resolving a ticket are linked from the ticket, not pasted in.

### The user's words

What the user says goes on the ticket it is about, so that the next chat understands it as well as this one. Lean towards putting in more, never less.

* **What goes in.** Their whole message, word for word, never only the part with the reason. Put it in when they ask ("add what I just said", or anything like it), however long it is, even if part of it is about something else. Put it in without being asked whenever it explains why, says what they love or hate, or gives an example. When it is unclear whether it matters, put it in.
* **What does not.** A short reply with no reason and no example, such as "yes", "2" or "that was garbage", is never copied as a message of its own, even when it says what they love or hate. It counts only as their answer. This rule wins when you are unsure.
* **Where.** Every ticket the message is about gets all of it. The message that starts a map goes in the map's Notes. When a ticket is made, the words go in its text after the question. Words said later go in a comment of their own, right away, because earlier text is never edited. Write them as `templates/ticket.md` says.
* **Nothing is cut, changed or moved.** A dictation mistake stays as it is, with a guess at what was meant beside the words, never in their place. A summary may sit beside them, never replace them.
* **Passwords and keys never go in.** Leave each out as `[left out: password or key]`, and do not ask about it.
* **Private parts.** On a tracker strangers can read, ask once before posting a message that holds the user's own life (such as being ill), a person strangers could identify (a full name with a phone number), or real money or someone else's business (what the gym pays). Blunt opinions about the work, people nobody could identify and ideas for the project go straight in. On a no, put the message in with only that part replaced by `[left out: private]`. On any other tracker, do not ask.

## Ticket Types

Every ticket is either **HITL** (human in the loop, worked _with_ a human who speaks for themselves) or **AFK**, driven by the agent alone. A HITL ticket only resolves through that live exchange; the agent never stands in for the human's side of it (a grilling agent that answers its own questions has broken this).

Each type has its own playbook, which says how to resolve it. Read only the one you need.

- **Grill** (HITL), `playbooks/grill.md`: Conversation. The default case. Always open the interview's `SKILL.md` and follow it, and call the Skill tool for "domain-modeling".
- **Prototype** (HITL), `playbooks/prototype.md`: Raise the fidelity of the discussion by making a cheap, rough, concrete artifact to react to (an outline, a rough take, a stub, or UI/logic code) by offering `/cross-prototype` and, on the user's yes, opening its `SKILL.md` and following it. Links the prototype as an asset. Use when "how should it look" or "how should it behave" is the key question.
- **Research** (AFK), `playbooks/research.md`: Reading documentation, third-party APIs, or local resources like knowledge bases to surface a fact a decision waits on. Offered to the user first, then, on their yes, resolved in the background by opening `cross-research`'s `SKILL.md` and following it. Use when knowledge outside the current working directory is required.
- **Plan** (HITL), `playbooks/plan.md`: Write one plan with the user by following `/cross-plan`. Use when a part of the map is ready to plan. Resolved when the user approves the plan.
- **Errand** (HITL or AFK), `playbooks/errand.md`: Manual work that must happen before a _decision_ can be made: nothing to decide, prototype, or research, but the discussion is blocked until it's done. Signing up for a service so its API can be judged, provisioning access, moving data so its shape can be seen. This is the one type that _does_ rather than decides, and it earns its place by unblocking a decision, not by delivering the destination. The agent drives it alone where it can (AFK); otherwise it hands the human a precise checklist (HITL). Resolved when the work is done; the answer records what was done and any resulting facts (credentials location, new URLs, row counts) later tickets depend on.
- **Survey** (HITL), `playbooks/survey.md`: A survey the user sends to people for their views, written by opening `/cross-survey`'s `SKILL.md` and following it. Made only when the user asks for one, never while charting. Worked only when the user names it, and nothing waits for it. Resolved when its survey is saved.

## Fog of war

The map is _deliberately_ incomplete: don't chart what you can't yet see. Beyond the live tickets lies the **fog of war**: the dim view of decisions and investigations you can tell are coming but can't yet pin down, because they hang on questions still open. Resolving a ticket clears the fog ahead of it, graduating whatever's now specifiable into fresh tickets, one at a time, until the way to the destination is clear and no tickets remain.

The map's **Not yet specified** section is where that dim view is written down: the suspected question, the area to revisit later. It's the undiscovered frontier _toward_ the destination: everything here is in scope, just not sharp enough to ticket. Write as loosely or as fully as the view allows; it doubles as a signpost for collaborators reading where the effort is headed.

**Fog or ticket?** The test is whether you can state the question precisely now, _not_ whether you can answer it now.

- **Ticket when** the question is already sharp, even if it's blocked and you can't act on it yet. There is no limit on tickets.
- **Not yet specified when** you can't yet phrase it that sharply. Don't pre-slice the fog into ticket-sized pieces: it's coarser than a ticket, and one patch may graduate into several tickets, or none, once the frontier reaches it.

Use this test whenever a question comes up, while charting or later, and do not ask the user first. When a patch graduates, clear it from **Not yet specified**, so it lives only as its new tickets.

**Not yet specified** excludes what's already decided (Decisions so far), what's already a live ticket, and what's out of scope (the next section).

## Out of scope

Fog only ever gathers _toward_ the destination. The destination fixes the scope, so work beyond it is **out of scope**: it isn't fog, and it doesn't belong in **Not yet specified**. It gets its own **Out of scope** section on the map: work you've consciously ruled out of _this_ effort. Scope, not sharpness, lands it here. A new question past the destination goes here with the reason, without asking the user first.

Out-of-scope work never graduates (the frontier stops at the destination), so it returns only if the destination is redrawn, and then as a fresh effort, not a resumption. If the user wants it back, do not add it to this map: tell them to open a new chat and chart a new map for it.

Ruling something out of scope is a scoping act, not a step on the route. When a ticket that already exists turns out to sit past the destination (mis-scoped in while charting, or exposed by a resolution), **close it** once the user agrees (a closed ticket is unambiguously off the frontier) and leave one line in the **Out of scope** section: the gist plus why it's out of scope, linking the closed ticket. It stays out of **Decisions so far**, which records the route actually walked; a scope boundary isn't a step on it.

## 1. Read The Input

| Input | Go to |
|---|---|
| A rough idea | Step 2 |
| One existing plan from `plan/` | Step 2 |
| A map, and the user asks for a Survey ticket | Step 3.1, then "Make One" in `playbooks/survey.md`, then stop |
| A map, with or without one of its tickets | Step 3 |
| A map, and the user says a decision on it was wrong | Steps 3.1 and 3.2, then [When a decision was wrong](#when-a-decision-was-wrong), then stop |
| Nothing | Ask for an idea or a map, and do nothing else |

## 2. Chart the map

GOALS:
* Know the destination and what is undecided, and make a map only if one is needed.

STEPS:
1. First, catch up on Map PRs as `playbooks/map-pr.md` "Catching Up" says. **Name the destination.** It fixes the scope, so it's settled first. Open `grilling`'s `SKILL.md` and follow it, and call the Skill tool for `domain-modeling`, and ask what the user wants to have at the end: plans, a decision, an ADR or a change. Keep it short, but always ask and wait for the answer, even when it looks obvious. For an existing plan, start from its goal.
2. **Map the frontier.** Grill again, **breadth-first** this time: fan out across the whole space rather than deep on any one thread, surfacing the open decisions, what each has to wait for, and the first steps takeable now. Do not settle them here.
3. **Decide whether a map is needed.** You decide this, only now, and the same way for an idea and for a plan. Until then, do not say that a map is or is not needed. Never take the user's word, or the fact that a plan exists, as proof of size. A map is needed when too much is undecided for one chat. A lot of work with nothing left to decide needs no map.
   * **Not needed:** say so and why, and ask how the user wants to proceed. Make nothing, leave an existing plan unchanged, and stop.
4. **Make the map:** Destination and Notes filled in, with the message that started the map in full in the Notes ([The user's words](#the-users-words)), Decisions so far empty, the fog sketched into **Not yet specified**, and anything ruled out under **Out of scope**.
5. **Make the tickets:** one for every question you can state exactly. Everything you can't yet specify stays in the fog. Never make a Survey ticket here: only the user asks for one. Then, in a **second pass**, add what each waits for, and any link from one ticket to another, because a ticket needs to exist before others can point to it. A decision that needs an outside fact is two tickets: the research, and the decision that waits for it.
6. **An existing plan** is replaced by the map: set its status to `discarded`, only now that the map and its tickets exist. Change nothing else in it.
7. **Start the research** that waits for nothing, following `playbooks/research.md`.
8. **Stop.** Work no other ticket. Give the map's link, name the tickets that are ready, and say to open a new chat with `/cross-map <map>` for each. If research is running, ask the user to keep this chat open until it is done.

## 3. Work One Ticket

GOALS:
* Settle one ticket with the user, record how it ended, and stop.

STEPS:
1. First, catch up on Map PRs as `playbooks/map-pr.md` "Catching Up" says. **Read the map** and the list of its tickets. Read a ticket in full only when you need it. Follow the map's Notes, including the skills they name.
2. **Taken tickets.** If any open tickets are taken, list them by name and ask which to free up. Wait for the answer. Never free one without it: another chat may be working on it.
3. **Offer research** that is ready, following `playbooks/research.md`.
4. **Choose the ticket:** the one the user named, or the first ready one in map order that is not research or survey. If none is ready, or the named one is not, say what it is waiting for and stop. If no open ticket other than Survey tickets is left, go to step 4.
5. **Take it** before any other work on it.
6. **Work on it** with the user, following the playbook for its type (see [Ticket Types](#ticket-types)). Read the whole ticket first, its text and every comment, before you ask anything. Open with a few lines on what the user wants and why, in the reasons they gave, together with your first questions in the same message, so they can correct you right away. Keep their words as [The user's words](#the-users-words) says.
7. **Record how it ended:**

   | How it ended | What to do |
   |---|---|
   | Settled | Add the answer to the ticket, close it, and add one line to Decisions so far |
   | The user stops or does not decide | Add notes to the ticket and free it |
   | It cannot be decided until a new question is answered | Make that question a ticket, make this one wait for it, add notes and free it |
   | It is past the destination | Close it with the reason, and list it under Out of scope, not under Decisions so far |
   | It no longer matters | Close it with the reason |

8. **Re-check, if this ticket was a reopened decision.** Once it is decided again, ask about each closed decision that relied on it, directly or through another one, whether it still holds. On yes, add the re-check to that ticket. On no, reopen it.
9. **Update the rest of the map.** Place every new question, and graduate any fog that is now exact (see [Fog of war](#fog-of-war) and [Out of scope](#out-of-scope)). Name any ticket that the answer made pointless, and close it with the reason if the user agrees. Offer research that is now ready.
10. **If no open ticket other than Survey tickets is left, go to step 4. Otherwise stop.** Say what was recorded, name the tickets that are ready, and say to open a new chat with `/cross-map <map>` for the next one. If research is running, ask the user to keep this chat open until it is done.

## 4. Finish The Map

GOALS:
* End with what the destination asked for, and nothing undecided.

STEPS:
1. **Check that everything is decided.** Fog that is left becomes tickets, or goes to Out of scope if it is past the destination. A closed decision still needs a re-check when one it relied on, directly or through another one, has a newer answer, and neither an answer nor a re-check was added to it since. Ask about each of these now. If anything other than a Survey ticket is open after this, stop as in step 3.10. Open Survey tickets never hold up the map.
2. **Plans still to write.** If the destination is one or more plans, or a change, add one plan ticket for each plan the map still needs, named after what it plans, and stop. Each is written in a new chat.
3. **Otherwise the map is done.** Sum it up with links: the plans, or the decision or ADR it was for. List each open Survey ticket as still open, for the user to use any time. If the map is an issue, close it with the summary as a comment.
4. **If the map made plans,** remind the user to open a new chat for `/cross-execute`. It cannot build from this one, and you never start it.

## When A Decision Was Wrong

The user can say this in any cross-map chat.

1. **Find the decision.** If it is unclear which one they mean, ask.
2. **Reopen it.** Keep its old answer. On the map, strike its line through and mark it `(reopened)`. If the map was closed, reopen it too.
3. **Show what relied on it:** every decision that did, directly or through another one. Leave those closed. They are asked about once this one is decided again.
4. **Do not decide it again here.** It gets its own chat.
5. **If you are working on another ticket,** carry on, unless it relied on the reopened decision. Then make it wait for that decision, add notes, free it and stop.

## Its Job PR

Every chat that ends with glossary entries or decision records the user said yes to adds them to the map's one open **Map PR**, a Job PR titled `docs(map): <map short title>`, or opens it if there is none. Plan tickets are the exception: their words wait in the plan. Do this right after `domain-modeling`'s "all, none or some" and before the ticket's answer is posted. Read `../job-pr/SKILL.md`, then follow `playbooks/map-pr.md`. Only the user merges it, and the next chat after a merge starts a new one.
