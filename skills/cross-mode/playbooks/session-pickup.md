### Session pickup

**You own the resume point. Read the prior trail, don't redo it.**

1. Locate the prior trail. First the Resume Notes, `.cross-worktrees/scratch-*/resume.md`, newest first: with one, use it; with several, list them (job, step it stopped at, when) and ask which. A transcript in `~/.claude/projects/<slug>/`, as `../../third-party/pstack/claude-code.md` Paths says (never another project's folder), or a `cross/job-*` branch. Read the metadata overview and last messages first, then scan back for the decision points. Parse a long transcript in a subagent and keep the reduced timeline in the main thread (the **principle-guard-the-context-window** skill). Pick each helper's model and effort for the job, per the Subagents section of `../../third-party/pstack/claude-code.md`.
2. Reconstruct operational state. The branch and worktree, what already landed (`git log`, `git diff` against the base), the open todos, the decisions made. The prior trail is authoritative input. Resist the bias to re-derive it.
3. Diff done vs pending. Compare what shipped against what was planned, name the resume point, do not re-run the prior repro or redo completed work. A "let me verify from scratch" pass means you're treating the trail as untrustworthy when it's authoritative.
4. Route the remaining work to the matching row of `../SKILL.md`'s `## Where Each Request Goes` and pick the verdict: continue the execution, ship a finished recommendation, ratify or override a prior conclusion, or postmortem a failed run. The pickup playbook ends here. The routed playbook owns the rest.
5. Verify the inherited claims against the original goal on the real artifact (the **principle-prove-it-works** skill). A passing prior self-report is not the proof.

**Reply:** where the prior agent stopped, what you inherited vs redid (ideally nothing redone), the resume point, and the outcome.
