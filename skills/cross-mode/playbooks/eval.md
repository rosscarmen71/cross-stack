### Eval

**You own the experiment design. Plan, blind, run, synthesize.**

**Non-negotiables for blinding:**

- No `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, or `arena` in any directory, file, or prompt the candidate sees.
- The candidate prompt looks like an organic user request. State the goal, not the meta.
- No chain-eliciting cues. Don't ask the candidate to list which skills, principles, or files they applied. Ask for design notes generally and grade chain-following from code shape, not self-report.
- Sanitize directory and slug names. Use project-shaped names a user might pick.
- Don't tell the candidate other candidates exist.
- The judge can know it's judging but sees outputs by sanitized label only, never by model name.
- Comparing two variants: one judge scores both sets in a single pass on one scale, blind to which set each came from.

**Steps:**

1. **Frame.** State what variant is under test and what behavior counts as success. Write the rubric (3-6 concrete criteria) for the judge only. Hold it back from candidates.
2. **Set up sanitized environments.** Each version runs through `../../cross-verification/tools/skill-runs run <skill folder> --case <case.md> --as <project-shaped name> --out <scratch folder>`, which gives it its own sealed test home with a Stand-in User. A version that lives in a project runs from a worktree of the project at that version. Plant any context an organic task would have: a project skeleton, the skills the candidate would naturally read.
3. **Author one organic prompt.** What a user would type. No leakage of what's being measured.
4. **Run N candidates in parallel** with `skill-runs run --model`, on different models per the **arena** skill's Phase B. Each runs in its own sealed test home. Same prompt to each. Pick each helper's model and effort for the job, per the Subagents section of `../../third-party/pstack/claude-code.md`.
5. **Spawn one blinded judge** on a different model family (Opus, Sonnet and Haiku each count as different) per the **arena** skill's Phase C. Judge sees outputs by sanitized label and the rubric, never a model name (principle-maker-never-has-the-last-word).
6. **Verify the chain from transcripts, not self-report.** Read each candidate's transcript from its Saved Result in the scratch folder. Look at which files each candidate actually opened. Grade chain-following from the files it really read plus the shape of the code, never from the candidate's own claims.
7. **Read every candidate output yourself** end to end. Compare to the judge's verdict. Disagreement means a model is biased or the rubric is ambiguous. Synthesize (principle-maker-never-has-the-last-word).
8. **Change nothing in the project.** If the user says to keep the variant, run `playbooks/opening-a-pr.md` with it.

**Reply:** variant under test, rubric, per-candidate notes, judge's verdict, your synthesis, and a recommendation for whether to promote the variant.
