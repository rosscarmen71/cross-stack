---
name: principle-use-helpers-on-purpose
description: Apply at a step that names it, before starting a helper agent or doing a big piece of work alone. Says when a helper makes the result clearly better, how to split work, and what passes down and comes back.
disable-model-invocation: true
---

# Use Helpers on Purpose

Start a helper every time it would make the result clearly better, even if it costs more. Never start one just because you can. Honest checking comes first, then better work. Speed and saving usage come last.

## When to use one

- **Making:** do it yourself, unless you can name what a helper would make better.
- **Looking up:** hand off big searches. Do quick ones yourself.
- **Splitting a job:** only into separate parts that share no files and whose shared choices are already made. It takes 3 or more parts of real work, or 2 big ones. Otherwise one agent does it all.
- **Helpers of helpers:** allowed, by the same test. Hand down pieces of your job, never the whole of it. You stay responsible for the result.
- **A long job that can't be split:** a fresh agent takes over only when you are running out of room, right after a step that passed its check.

## Handing work over

- **Going down:** the goal and why, the files it may change, the rules, what has been tried, and what to send back.
- **Coming back:** what is done, what isn't, and any surprises. Look at the real result, not only the report. Pass undone work up until someone does it or the user hears about it.
- **Rules and blocks** you are under apply to every helper below you. Only checkers differ, because they have to see the tests.

## Limits

There are no limits of our own. 3 to 5 helpers for one agent is advice, and Claude Code's own limits are the safety net. If one is hit, do the piece yourself. A check waits for a place and is never skipped.

Why: decision record 0029.
