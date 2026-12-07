# Research: pstack review/fix machinery, for /cross-critique

Paths. `P` = `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36`. `U` = `~/.claude/skills`. `R` = the repo.

## 1. How each skill works

**interrogate** (`P/skills/interrogate/SKILL.md`; the repo copy `R/skills/interrogate/SKILL.md` is the same text minus the adapter line and the `disable-model-invocation` flag)
- Purpose. "Adversaries try to break a change or a design. A finding survives only when a run proves it. Report the findings. Do not apply fixes." (:11)
- Scope. "what the user names. Otherwise it is the branch diff from its merge base" (:15). Intent is restated with in-your-own-words.
- Attackers. It reuses arena Phase A steps 3–4 and B. One adversary per entry on the `interrogate reviewers` line. In your rules that is opus, sonnet and haiku, so 3 models, each in its own worktree (:19).
- Lenses. None. Every adversary gets the same generic brief, "Break this change" (:21). The diversity comes from the models, not from assigned angles.
- Proof. "Prove each finding with a run … failing test, a repro script, or command output." It excludes "style, naming, structure, and risks that need a future change to matter" (:21). The lead reruns each command and keeps a finding only if "the output shows the failure and the failure breaks the intent". Findings with the same root cause are merged (:25).
- Fix or loop. No fix and no loop. It skips arena's pick and graft phases because "the verdict keeps every verified finding" (:27).
- Output. Intent, the verified findings (command, output, how it breaks the intent, who found it), and the dropped findings with reasons (:31-33).

**arena** (`P/skills/arena/SKILL.md`; the repo copy differs only in two path/reference lines)
- Purpose. N candidates build the same artifact. Then it picks a base and grafts in parts of the others. It builds things. It does not attack them.
- Steps. A rubric of 3–6 criteria (:18). Runners on a multi-model line (:19), each in its own worktree. A cross-judge from a different model family (:30). A base picked "criterion by criterion" (:34). Grafts folded in by hand (:40). Then it verifies per prove-it-works (:46).
- Relevance. It is the fan-out engine that interrogate borrows. It could also produce competing fixes for one hard finding.

**swarm** (`P/skills/swarm/SKILL.md`)
- Purpose. N workers, either partitioned into slices or raced on identical briefs. Workers report `PASS`/`ISSUES`/`BLOCKED`. "A worker that can prove a defect reports ISSUES and lists every issue it can prove, not only the first" (:33).
- Coverage. "every required slice needs a result" (:39). A missing result is "a gap … does not count as a pass".
- Relevance. This is the tool for partitioning a big scope, such as a whole codebase, into slices. Interrogate has no partitioning.

**blast-radius** (`P/skills/blast-radius/SKILL.md`). Finds what a change breaks outside its diff. It rates proof on a 5-level ladder: "You said so. Worthless" up to "reproduced it in the running app" (:21-27). Its central idea is "Find the one fact it's safe because of" and prove that fact (:34). For big changes it runs as an arena (:38).

**correct** (`P/skills/correct/SKILL.md`). Takes a class of mistake (one that "counts once it has happened twice", :15) and makes it impossible to repeat. It works through a ladder: architecture, then types, then lint, then test, with docs last (:19-22). "Prove each new check fails on a real past mistake" (:26). This is the "fix the class, not the instance" step.

**figure-it-out** (`P/skills/figure-it-out/SKILL.md`). Designs a playbook when none fits. It needs a falsifiable definition of done (:21). It runs a hypothesis loop: "keep it if it advanced, revert it if it didn't" (:40). Verdicts are VERIFIED, NOT VERIFIED or INCONCLUSIVE, and "Inconclusive is not a pass" (:44). Delegated work is paired with a judge (:43).

**how / why** (`P/skills/how`, `P/skills/why`). Read-only explainers. how uses 2–4 explorers and one explainer (:26-30). why runs one investigator per evidence source plus a synthesizer, with confidence labels (:51, :81). Both are inputs to finding root causes, not attack tools.

**tdd** (`P/skills/tdd/SKILL.md`). Write a failing test, "Confirm it fails for the intended reason" (:18), fix the bug, then rerun. "Prefer no new test over a bad test" (:26).

**benchmark-checklist**. Seven questions for any performance claim, such as "Did it even happen?" (:27). It only matters for performance findings.

**Principles**
- attack-the-premise. After 2 or more failed fixes that share a premise, "Do not start the next fix before the premise is written down and tested" (:19).
- prove-it-works. Check "the real thing, not a proxy". The strongest proof is a rerunnable script (:22).
- fix-root-causes. "Reproduce first". "A guard is a fix only when the state it handles is legitimate". "Check for the pattern, not just the instance" (:14-19).
- encode-lessons-in-structure. Turn a lesson into a lint or check instead of more text (:11).
- laziness-protocol. "Make the smallest change that solves the problem" (:10).

**poteto-mode** (`P/skills/poteto-mode/SKILL.md`). The router. It sends a "Contested design" to interrogate (:27). Its Bug fix playbook goes: reproduce, binary-search the cause with how/why, architect, delegate, verify on the same surface, failing repro before the fix in git (`playbooks/bug-fix.md:7-12`). Every shipped line must trace "to runtime evidence" (:5). The Autonomous run playbook stops only "when the predicate is met. A plateau is not a stop … never relax the predicate" (`autonomous-run.md:11`). The Shipping playbook adds: "Only a verdict from an agent that did not write the code counts" (`shipping.md:5`). Diversity: "A second opinion is the same prompt against a different model. Agreement is high-signal" (:102).

**agents.** poteto-agent is the delegate that loads poteto-mode before any work. comment-sicko is a single-lens attacker that reports only: it marks bad comments and workarounds as `MUST KILL` and states "I do not touch the code" (:28).

**Your factory skills** (`U/`)
- taste_test. Reviews a PR through cook_poteto. It is read-only: "Try to break the change with the **interrogate** skill. Keep only findings a run proves", plus blast-radius and an acceptance-criteria check (:34-36). It posts one review and sets the `changes-requested` label (:59-63).
- remake. Fixes the PR through cook_poteto. It triages each item as fixed, "declined … with a concrete disproof", or escalated (:55-57). "Never weaken, skip or delete a test" (:58). A fresh subagent judges whether any test was weakened, with at most 2 rounds (:76-91). Then it pushes and removes the label, and "taste_test puts the label back if problems remain" (:98). The attempt limit "belongs to the loop" (:111).
- cook. Implements a task. A fresh verifier gets "Never give it your reasoning" (:64). Fix-and-reverify happens at most 2 times (:90-93).
- take_order. Design, then tasks, then human approval, then the queue. It is not a review tool.
- cook_poteto. A copy of poteto-mode adapted for the factory: it never pushes, and briefs come from cook, taste_test or remake.
- Taken together, **taste_test → remake → taste_test is already an attack → fix → re-attack loop**, driven by the PR label and the external loop. It is limited to one PR.

**In the repo**
- `R/skills/cross-mode/SKILL.md`, `playbooks/find-problems.md` and `playbooks/fix.md` are **all 0 bytes**. So are the 8 other cross-mode playbooks.
- `R/skills/cross-critique/` is an **empty directory**.
- cross-execute is tied to plan execution. Its goals are a Verification Layer for "a cross style plan or individual task" (:11). It needs a queue file, Run Settings, a Plan Branch, file scopes and fresh judges. Rule 8 forbids changing the plan (:26). Its fix loop is driven by a judge's verdict on plan Checks, "up to the fix attempts in the Run Settings" (`playbooks/handle-verification.md:53-55`). Its `bug-fix.md` does reuse pstack's bug-fix steps and forbids writing tests (:16). The loop shape is reusable, but its inputs (a plan and Checks) do not exist in a critique run.

## 2. pstack's philosophy on finding and fixing

1. **Proof by a run, or it does not exist.** A finding needs an exact command, its output and the expected output. Anything not run is dropped (interrogate:21, blast-radius:23).
2. **The lead reruns every claim.** Subagent self-reports are not trusted (interrogate:25, prove-it-works:11, poteto-mode:102).
3. **Diversity comes from different models given the same brief.** It does not come from assigned personas (interrogate:19, poteto-mode:102, blast-radius:38).
4. **The judge must not be the author.** Applies to verdicts (shipping:5), verifiers who get none of the author's reasoning (cook:64), and the cross-family judge (arena:30).
5. **Fix root causes, and fix the pattern, not just the instance** (fix-root-causes:15-19). Guards are suspect.
6. **Reproduce first, and land the failing repro before the fix** (bug-fix:7,11; tdd:18).
7. **Never weaken a check to get green** (remake:58, cook:50, tdd guardrails).
8. **Smallest change the evidence justifies.** "Belt-and-suspenders" is reverted (bug-fix:5, laziness:10).
9. **Repeated failures lead somewhere.** Two failed fixes mean attacking the premise. A mistake that happens twice gets a structural guard (correct, encode-lessons).
10. **Stop on a falsifiable predicate**, never on a plateau, and "Inconclusive is not a pass" (autonomous-run:11, figure-it-out:44).

## 3. What exists vs. gaps for "break scope X, fix every break"

**Covered already**
- Proven multi-model breaking of a **diff**: interrogate.
- Breakage outside the diff: blast-radius.
- Fixing one proven finding properly: poteto-mode Bug fix plus tdd, or cross-execute's bug-fix.
- Triage of findings into fix, decline-with-disproof and escalate: remake:55.
- Anti-weakening judge: remake:76.
- A re-review loop: taste_test plus remake plus the label.
- Partitioning big scopes into slices: swarm.

**Gaps**
1. **Scope.** Interrogate's default scope is the branch diff. Nothing turns "whole codebase", "section Y" or "everything, focusing on what I just built" into slices. Interrogate has no partitioning. Swarm does, but has no attack brief.
2. **No lenses.** "Not bulletproof" covers concurrency, bad input, crash or restart, idempotency, security and the boundaries between parts. Interrogate gives one generic brief to 3 models, so on a large scope coverage is luck. Nothing can show that every lens was tried on every slice.
3. **Excluded categories.** Interrogate drops "structure, and risks that need a future change to matter" (:21). A "bulletproof" review may want those as a separate, labelled tier (for example via blast-radius proof levels or comment-sicko-style flags). Otherwise they disappear silently.
4. **No fix at all in interrogate.** The only loop that exists (taste_test and remake) is tied to a PR: `gh`, labels, the factory `tasks.json` and the external loop that counts attempts.
5. **No stop rule for "every break".** Nothing says when critique is done: for example, N fresh adversaries find nothing new on a re-attack, or every lens-by-slice cell has a result.
6. **No escalation by class.** Nothing hands repeated breaks of one kind to correct or encode-lessons.
7. **cross-mode find-problems/fix are empty**, so the repo has no local design to build on.

## 4. Options for how /cross-critique relates to fixing

**(A) Critique only, plus a separate /cross-improve.** Critique works like interrogate scaled up with slices and lenses. It writes a findings file (command, output, expected, root-cause group). Improve takes that file and fixes each finding.
- Pros. Matches pstack's split: interrogate "Do not apply fixes", like taste_test and remake. The finder never judges its own fixes. Critique can run read-only on any scope. The findings file is a clean contract that a human can triage.
- Cons. Two skills to build. Re-attack happens only if improve calls critique again, so the loop ends up in improve anyway.

**(B) One skill with an attack → fix → re-attack loop.**
- Pros. One command gets to "bulletproof". The stop predicate can be explicit (for example, "a fresh round with new adversaries finds no new verified break"), matching Autonomous run.
- Cons. The skill both attacks and fixes. It needs pstack's guardrails inside it: fresh judges, an anti-weakening check, and attack-the-premise after 2 failures. Runs are long and costly. Rule 2 of cross-execute shows how much machinery independence needs. It is also harder to stop for human triage on findings about security, data or product choices (remake:57).

**(C) Critique, then hand fixes to existing skills.**
- Option 1, poteto-mode or cook_poteto per finding. Each verified finding becomes a brief for the **Bug fix** playbook (reproduce, root cause, failing repro first, minimal fix), with the finding's command as the repro. Then a fresh critique adversary reruns that command, plus a remake-style judge checks for weakened tests.
- Option 2, the factory. Each finding becomes a task (`take_order`-style) for `cook`. taste_test and remake then loop it with interrogate built in.
- Recurring classes go to **correct**.
- Pros. Reuses battle-tested fixing and verification. Least new code. Option 2 gives PRs and an attempt limit for free.
- Cons. Coupled to the factory (`tasks.json`, `gh`, labels) and to Cursor-named models and paths. pstack skills are `disable-model-invocation`, so they are loaded by reading files, not called. Little control over the stop rule for "every break".

**(D) Critique plus a findings file that cross-plan/cross-execute consumes.** Turn the verified findings into a cross plan. Each finding becomes a Task whose Check is the failing repro, created through cross-verification. Then cross-execute runs it with its fresh judges and fix loop.
- Pros. Uses the repo's own strongest machinery: a failing check proven first, independent judges, fix-attempt limits. A broken repro maps naturally onto a Check that must fail now.
- Cons. Heavy for small scopes. It needs the plan format and human approval steps in the middle.

**(E) Hybrid.** Critique only by default, with an optional fix mode that dispatches to (C1) per finding. The fix mode ends with a fresh re-attack round as the stop check. Hard findings (2 failed fixes, or a design-level root cause) escalate to architect, arena or correct. Security, data and product calls escalate to the human.
- Pros. Keeps interrogate's purity and still delivers "patched".
- Cons. Needs a clear rule for which mode runs.
