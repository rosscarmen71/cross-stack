---
status: accepted
---

# /cross-critique finds problems and never fixes them

`/cross-critique` looks for three kinds of problem: what is broken, what is badly designed, and what a professional would do better. It writes each one up as a ticket and changes nothing in the project. The user wants it "purely for identifying things that could be improved", and wants it to cover design flaws and better ways as well as objective errors.

This supersedes [ADR 0022](0022-in-cross-critique-the-fixer-writes-the-failing-test-and-a-judge-guards-it.md), which is about how `/cross-critique` fixes what it finds.

## Considered Options

- **Find, then fix if asked.** This was the earlier decision. It mixes two jobs, and a redesign or a new feature needs choices from the user that do not belong in a quick fix.
- **Report only proven breaks, as `interrogate` does.** Nothing is ever a matter of opinion, but design flaws and better ways cannot be shown by a crash, so they would never be reported.
- **Choose with labels, or with tick boxes on one ticket.** The user turned down labels. Closing a sub-issue needs nothing extra, and what is still open is what they want done.

## Consequences

- Each kind has its own proof. A break happens for two different agents. A design flaw shows the place and the real trouble it causes. A better way shows what professionals do, a trusted source and what the user would gain.
- A problem gets a ticket only if it really hurts someone or keeps costing the user time, and fixing it is worth the work. This is a judgment, not a number.
- Both `/cross-critique` and `/cross-design` look for bad design. `/cross-critique` asks `/cross-design` about every architecture question it runs into, and its ticket gives one suggested better way. If the user keeps the ticket and the change is big, `/cross-design` works out the better shape with them.
- On a public project, a genuine security risk is kept in a private file, because anyone can read the tickets.
