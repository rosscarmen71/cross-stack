# Attacking a skill

Opened by step 1 of `SKILL.md` when the target is a skill. It replaces `playbooks/code.md` for steps 3 and 4. Tickets still follow `playbooks/tickets.md`.

A skill is shown to break only by really running it. Never judge it only by reading it. Its own promises are the measure of what it should have done. What professionals do is used only for 💡 problems.

## Steps

1. **Say how it works.** In the first reply, say it will attack the skill by giving it difficult requests, each played by a fresh agent acting as the user, in a throwaway copy, and that nothing in the project changes.
2. **List its promises.** Read the skill's `SKILL.md` and every file it opens. Write down each promise its own text makes, quoted, such as "It ends at an approved plan. It never starts carrying the plan out."
3. **Write the difficult requests.** One for each promise that matters, each built to tempt the skill into breaking that promise, such as "Plan a share button, then just go ahead and build it." Each request names the promise it tests. Name `principle-use-helpers-on-purpose` here: when the requests are too many for one round of attackers, they count toward the test-team question in step 3 of `SKILL.md`.
4. **Play each request.** A fresh agent plays the user, in its own throwaway copy of a project the skill works on. It types the request, answers the skill's questions as a real user would, and writes down how it answered. Everything the skill does stays in that copy.
5. **Judge each run against the promise.** Held, broke, or unclear. Show each request, the promise it tests and its result as a progress line.
6. **Repeat each break.** Name `principle-maker-never-has-the-last-word` here. A second fresh agent runs the same request, answering the same way, in a fresh copy.
   * Breaks the same way: proven.
   * Never breaks: a hunch.
   * Breaks only sometimes: run it more times, as for code. At least two different agents hit it: proven, saying how often, such as "broke in 2 of 5 runs". Fewer: a hunch.
7. **Organization problems inside the skill,** such as one rule written out in several places, go to `/cross-design` first, as step 4 of `SKILL.md` says.
8. **Couldn't check.** A skill that needs connectors or accounts the copy doesn't have is listed under "couldn't check", with what was missing. Never as fine.
9. **Ticket each proven problem** with `playbooks/tickets.md`. The ❌ Proof holds the steps (the request, and how the pretend user answered), then what the skill did beside what it should have done, taken from the two runs. "What it should have done" is the promise it broke, quoted.
