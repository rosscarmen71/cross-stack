### Runtime forensics

**You own the diagnosis. Instrument the live process, don't theorize from source.** The deliverable is a cited diagnosis, not a fix.

Change no file of the project. Captures and notes go in `.cross-worktrees/scratch-forensics-<yyyy-mm-dd>-<slug>/`.

1. Capture the live signal on the matching surface with the project's `verify-<app>` skill, or yourself: the Chrome DevTools Protocol for a page, the platform's profiler for a process: a CPU profile for a spinning process, a heap snapshot for a leak, a CDP trace for a visual glitch. A real artifact, not a guess.
2. Reduce the artifact to the smoking gun: the function on the hot path, the retainer chain from the leaked object to a GC root, the loop firing without input. Parse large artifacts in a subagent (the **guard-the-context-window** principle skill), keep the reduced finding in the main thread. Pick each helper's model and effort for the job, per the Subagents section of `../../third-party/pstack/claude-code.md`.
3. Prove the mechanism before believing it. Inject instrumentation via CDP eval on the running process, or hotfix the live code without reloading, in the running process only, to confirm the hypothesis cheaply.
4. Map the finding back to source: file, symbol, the line that allocates or schedules.
5. Throughput checkpoint stays one line: `throughput checkpoint: n/a, read-only forensics`.

**Reply:** the signal captured, with a picture, the reduced finding, how you proved the mechanism, the source location, artifact paths. No fix unless asked. End with one line offering a bug-fix or speed PR.
