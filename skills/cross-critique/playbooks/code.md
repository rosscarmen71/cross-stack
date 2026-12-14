# Attacking code

Opened by step 3 of `SKILL.md`. Everything here runs in the throwaway copy.

## The 12 kinds of attack

Each is an `Attack Area`. Try the first six on every part. Try the other six on a part where they make sense, and write why when one is skipped.

| Kind | What breaks | How a break is shown |
|---|---|---|
| **Always** | | |
| Wrong result | It does not do what its names, docs or spec say. | A call or test whose output differs from the promised one. |
| Odd input | Allowed but unusual input: empty, huge, negative, letters from other alphabets, spaces in paths, a missing optional field. | The exact input and what it did. |
| Something failing | Something it relies on fails: errors hidden, wrong exit code, half-written output, or letting things through that it should stop. | Break the dependency or feed bad input, and show the result. |
| Another computer | Another operating system, language version, folder, language setting, or a missing tool. | Run it on another operating system or language version. Trying only another folder or a stripped `PATH` does not count: without a really different computer it stays "couldn't check". |
| Knock-on damage | Something outside the part that relies on it breaks. | Run the thing downstream and show it fail. |
| Weak tests | Tests pass while the behavior is broken. | Break the code on purpose, such as flipping a condition, and show the tests still pass. |
| **Where it makes sense** | | |
| Interrupted or done twice | A crash or a rerun halfway leaves state broken, half-done or doubled. Makes sense when it writes files, a database or git. | Kill it at a random point, or run it twice, then compare. |
| Two at once | Two threads, processes or agents lose or mix up each other's work. Makes sense with shared state. | Start several at once and count what was lost. |
| Harmful input | Input becomes a command or a path: shell, SQL, templates, `../`, or text that tells an AI what to do. Makes sense when outside input comes in. | A crafted input, and the file it read or made. |
| Getting past a block | A rule that should refuse something can be routed around. Makes sense when there is a guard, a permission or a login. | Do the forbidden thing and show it worked. |
| Leaks | Private data shows in logs, errors, links, committed files or a server anyone can reach. Makes sense with secrets, personal data or a server. | The secret found in the output. |
| Overload | Time, memory, disk or retries without a limit. Makes sense with loops on outside input or long-running work. | A measurement against a stated limit. |

A break that fits none of them goes under `Other`.

## Steps

1. **Split the target into parts**, such as one folder, module or screen each, for the Coverage Grid. When the project has an Understand-Anything graph, use its layers to split it and what it says uses each part to aim **Knock-on damage**, as the `Understand-Anything` section of `cross-doors.md` says.
2. **Decide which kinds apply** to each part. The first six apply everywhere. For the rest, write applies or skipped, with a one-line reason, such as "no shared state".
3. **One round or a test team.** Name `principle-use-helpers-on-purpose` here and follow it. One round of `interrogate` covers the target when one attacker can hold all its parts and kinds in one go. When it can't, the target needs a test team (`swarm`), with each tester given its own parts and kinds. Ask first, as step 3 of `SKILL.md` says.
4. **Attack with `interrogate`.** Run it from inside the copy, with the target as its scope, and each adversary in its own copy as step 2 of `SKILL.md` says. Every adversary gets all the parts and the kinds that apply, added to interrogate's own brief. The intent it attacks is what the target's own docs, names and README promise, so it asks the user nothing. Its "Dropped" findings are not thrown away: each one becomes a hunch. With a test team, run `swarm` from inside the copy the same way, each tester with its own slice of parts.
5. **Compare with an expert.** Picture an expert building something of the same size and purpose, not a huge company. Pick only the few biggest choices the target makes, such as how passwords are stored or where shared data lives. For each, take a quick look at the tool maker's own guide or another trusted source, and say which choices you looked up. A gap backed by a named source is a 💡 problem. A gap without one is a hunch. Never open `/cross-research`.
6. **Look for organization trouble.** One rule copied into several places, a change that keeps touching many files, parts tangled together. Find the exact places and the real trouble they cause, such as commits that fixed a missed copy. Then ask `/cross-design` as step 4 of `SKILL.md` says.
7. **Repeat each break with a second agent.** Name `principle-maker-never-has-the-last-word` here and follow it. Write the break's steps first, as the ticket will show them. Then a fresh agent that did not find it, on a fresh copy, follows only those steps.
   * Same break: proven.
   * Never breaks: a hunch.
   * Breaks only some of the time: run it more times, with different fresh agents, until it is clear whether two different agents hit it. At least two did: proven, and the ticket says how often, such as "broke in 2 of 5 runs". Fewer: a hunch.
8. **Merge by cause.** Problems with the same cause share one sub-issue.
9. **Ticket at once.** Each proven problem worth fixing goes to `playbooks/tickets.md` as soon as it is proven.

## Fill the Coverage Grid

For each part and each kind, record one mark as you go: ✔ tried and held, ❌ broke (with the ticket), 💭 a hunch, ? couldn't check (with why), — skipped (with why). A kind it never reached stays blank, and the run is then unfinished.
