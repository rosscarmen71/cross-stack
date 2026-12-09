# Attacking code

Opened by step 3 of `SKILL.md`. Everything here runs in the throwaway copy.

## The 12 kinds of attack

Each is an `Attack Area`. Try the first six on every part. Try the other six on a part where they make sense, and write why when one is skipped.

| Kind | What breaks | How a break is shown |
|---|---|---|
| **Always** | | |
| Wrong result | It does not do what its names, docs or spec say. | A call or test whose output differs from the promised one. |
| Odd input | Valid but unusual input: empty, huge, negative, unicode, spaces in paths, a missing optional field. | The exact input and what it did. |
| Something failing | A call it relies on fails: errors swallowed, wrong exit code, half-written output, failing open. | Break the dependency or feed bad input, and show the result. |
| Another computer | Another OS, language version, folder, locale, or a missing tool. | Run it in a clean environment, another folder or with `PATH` stripped. Without a way to try, it is "couldn't check". |
| Knock-on damage | A caller, consumer or contract outside the part breaks. | Run the thing downstream and show it fail. |
| Weak tests | Tests pass while the behavior is broken. | Break the code on purpose, such as flipping a condition, and show the tests still pass. |
| **Where it makes sense** | | |
| Interrupted or done twice | A crash or a rerun halfway leaves state broken, half-done or doubled. Makes sense when it writes files, a database or git. | Kill it at a random point, or run it twice, then compare. |
| Two at once | Two threads, processes or agents lose or mix up each other's work. Makes sense with shared state. | Start several at once and count what was lost. |
| Harmful input | Data becomes code or a path: shell, SQL, templates, `../`, prompt injection. Makes sense when outside input crosses in. | A crafted input, and the file it read or made. |
| Getting past a block | A rule that should refuse something can be routed around. Makes sense when there is a guard, a permission or a login. | Do the forbidden thing and show it worked. |
| Leaks | Private data shows in logs, errors, links, committed files or an open port. Makes sense with secrets, personal data or a listener. | The secret found in the output. |
| Overload | Time, memory, disk or retries without a limit. Makes sense with loops on outside input or long-running work. | A measurement against a stated limit. |

A break that fits none of them goes under `Other`.

## Steps

1. **Split the target into parts**, such as one folder, module or screen each, for the Coverage Grid.
2. **Decide which kinds apply** to each part. The always-six apply everywhere. For the rest, write applies or skipped, with a one-line reason, such as "no shared state".
3. **One round or a test team.** Name `principle-use-helpers-on-purpose` here and follow it. One round of `interrogate` covers the target when each attacker can hold its parts and kinds in one go. When it can't, the target needs a test team (`swarm`), with each tester given its own parts and kinds. Ask first, as step 3 of `SKILL.md` says.
4. **Attack with `interrogate`.** Run it from inside the copy, with the target as its scope. Give each adversary its parts and its kinds of attack beside interrogate's own brief. With a test team, run `swarm` from inside the copy and give each tester the same brief for its slice.
5. **Compare with an expert.** Picture an expert building something of the same size and purpose, not a huge company. Pick only the few biggest choices the target makes, such as how passwords are stored or where shared data lives. For each, take a quick look at the tool maker's own guide or another trusted source, and say which choices you looked up. A gap backed by a named source is a 💡 problem. A gap without one is a hunch. Never open `/cross-research`.
6. **Look for organization trouble.** One rule copied into several places, a change that keeps touching many files, parts tangled together. Find the exact places and the real trouble they cause, such as commits that fixed a missed copy. Then ask `/cross-design` as step 4 of `SKILL.md` says.
7. **Repeat each break with a second agent.** Name `principle-maker-never-has-the-last-word` here and follow it. Write the break's steps first, as the ticket will show them. Then a fresh agent that did not find it, on a fresh copy, follows only those steps.
   * Same break: proven.
   * Never breaks: a hunch.
   * Breaks only sometimes: run it more times, with different fresh agents, until it is clear whether two different agents hit it. At least two did: proven, and the ticket says how often, such as "broke in 2 of 5 runs". Fewer: a hunch.
8. **Merge by cause.** Problems with the same cause share one sub-issue.
9. **Ticket at once.** Each proven problem worth fixing goes to `playbooks/tickets.md` as soon as it is proven.

## Fill the Coverage Grid

For each part and each kind, record one mark as you go: ✔ tried and held, ❌ broke (with the ticket), 💭 a hunch, ? couldn't check (with why), — skipped (with why). A kind it never reached stays blank, and the run is then unfinished.
