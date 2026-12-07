# Adversarial code review ("/cross-critique"): industry practice and options

## 1. Standard human practices

| Practice | What it looks for | How findings are rated |
|---|---|---|
| **Code review (Google eng-practices)** | Design first, then functionality (incl. concurrency, races, deadlocks), complexity/over-engineering, tests (would they fail if the code broke?), naming, comments, style. Bar: approve once the change makes code health better, even if it isn't perfect. | Labels like "Nit:", "Optional", "FYI". Anything else blocks. No numeric severity. [google.github.io/eng-practices/review/reviewer/looking-for](https://google.github.io/eng-practices/review/reviewer/looking-for.html) |
| **Threat modeling (STRIDE)** | Four questions: what are we building, what can go wrong, what will we do about it, did we do a good job? Each component/data flow is checked against Spoofing, Tampering, Repudiation, Info disclosure, DoS, Elevation of privilege. | Likelihood x impact (OWASP Risk Rating) or CVSS. [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling), [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/), [OWASP Risk Rating](https://owasp.org/www-community/OWASP_Risk_Rating_Methodology) |
| **Security audit** | Known vulnerability classes (OWASP Top 10, CWE), auth, input handling, secrets, dependencies. | Severity: Critical/High/Medium/Low/Info (CVSS 0–10), often with a separate confidence or exploitability rating. [FIRST CVSS](https://www.first.org/cvss/) |
| **Red teaming / adversarial review** | An independent team acts as the attacker and tries to reach a goal, such as breaking an invariant or stealing data. It must show the attack works, not just argue that it could. | Severity plus a proof-of-concept. Unproven issues are "observations". |
| **Pre-mortem** (Klein) | "Assume it has failed. Why did it fail?" This lets reviewers name risks they would otherwise keep quiet about. | Rough top-N risk list, usually no formal scale. [HBR 2007](https://hbr.org/2007/09/performing-a-project-premortem) |
| **"Break it" / exploratory testing** | Edge inputs, boundaries, bad states, concurrency, resource exhaustion. | Bug severity (S1–S4) plus repro steps. |

The common pattern: a finding is **severity x confidence**, and the most trusted findings come with a **reproduction**.

## 2. Automated ways to prove a break

| Technique | Proves | Fits when |
|---|---|---|
| **Failing-test-first reproduction** | One concrete break that a regression test then locks in | Almost always. This is the default "proof" for a finding. |
| **Property-based testing** (Hypothesis, QuickCheck, fast-check) | An invariant is false. The tool also shrinks the input to a minimal counterexample. | Pure logic, parsers, serializers (round-trips), data structures. [hypothesis.readthedocs.io](https://hypothesis.readthedocs.io/) |
| **Fuzzing** (libFuzzer, AFL++, OSS-Fuzz) | Crashes, hangs, memory bugs on unexpected input | Parsers, file formats, protocol handlers, native code. [OSS-Fuzz](https://google.github.io/oss-fuzz/) |
| **Mutation testing** | The *tests* are weak: a mutant survives | Judging whether "tests pass" means anything. Google runs it only on changed lines and shows surviving mutants as review comments with "Please fix / Not useful" buttons. [Google TSE 2021](https://research.google/pubs/practical-mutation-testing-at-scale-a-view-from-google/) |
| **Chaos / fault injection** | Resilience failures (timeouts, partial failure, retries) | Distributed systems, I/O, external dependencies. [principlesofchaos.org](https://principlesofchaos.org/) |
| **Static analysis** (CodeQL, Semgrep, type checkers, linters) | Known patterns (taint flow, null deref) across the whole repo | Cheap whole-codebase sweeps. Produces candidates, not proofs. Precision varies. [CodeQL](https://codeql.github.com/), [Semgrep](https://semgrep.dev/) |

## 3. AI code review tools and research (2025–2026)

- **Anthropic Code Review (managed, PR-triggered).** It runs four stages. Several agents search the diff plus surrounding code in parallel. A verification step drops false positives. The rest are deduplicated and ranked by severity, then posted inline. It focuses on correctness by default ("bugs that would break production") and is tuned through `REVIEW.md`/`CLAUDE.md`. Review levels are Quick, Standard and Deep. Access is read-only: it reads code, does not build or run it, and does not push fixes. [docs](https://code.claude.com/docs/en/code-review.md), [launch blog](https://claude.com/blog/code-review). Anthropic reports that fewer than 1% of findings were marked incorrect internally. The narrow focus on logic errors is deliberate, to cut false positives. [The New Stack](https://thenewstack.io/?p=22816662), [InfoQ](https://infoq.com/news/2026/04/claude-code-review)
- **/code-review (local), /ultrareview (cloud fleet), /security-review.** Ultrareview runs a fleet of reviewer agents in a sandbox. Its non-English docs and marketing copy say each finding is independently reproduced. [ultrareview](https://code.claude.com/docs/en/ultrareview). The security-review action adds a findings filter for "low-impact and false-positive-prone" categories, plus custom filtering instructions. [github.com/anthropics/claude-code-security-review](https://github.com/anthropics/claude-code-security-review)
- **Cursor Bugbot.** The launch design ran 8 parallel passes with randomized diff order. It used majority voting to drop bugs seen only once, then a validator model, then dedupe against earlier runs. Its main metric is **resolution rate**: was the flagged bug actually fixed by merge time? (52% at GA.) Moving to an agentic design brought the biggest gains, but the agent then became too cautious and needed aggressive prompting. **Autofix** spawns a cloud agent in a VM to test and push a fix. Over 35% of those fixes are merged. [building-bugbot](https://cursor.com/blog/building-bugbot), [autofix](https://cursor.com/blog/bugbot-autofix)
- **OpenAI Codex review.** Giving the reviewer repo access and code execution caught more critical issues *and* gave fewer false alarms than a diff-only reviewer. OpenAI explicitly trades some recall for precision, because "signal-to-noise first" builds developer trust. Rules live in `AGENTS.md`. [OpenAI alignment blog](https://alignment.openai.com/scaling-code-verification/), [custom rules](https://developers.openai.com/blog/custom-code-review-rules-for-codex)
- **GitHub Copilot.** PR review gives suggestion comments. **Copilot Autofix** turns CodeQL alerts into fixes. Its agentic mode explores the repo, proposes a fix, **re-runs CodeQL to validate**, iterates, then opens a draft PR. [docs](https://docs.github.com/en/code-security/concepts/code-scanning/copilot-autofix-for-code-scanning)
- **CodeRabbit / Greptile / Graphite.** Greptile indexes the whole codebase for context. CodeRabbit and Copilot are mostly diff-centric. Graphite (formerly Diamond) aims for low noise on small stacked PRs and can edit inside the PR. Benchmarks are mostly vendor-run, so rankings are unreliable. [comparison](https://dev.to/pickuma/ai-code-review-tools-compared-coderabbit-greptile-and-diamond-in-2026-h74), [Greptile eval](https://www.greptile.com/ai-code-review-evaluation)
- **Research.**
  - *Refute-or-Promote* (2026) is a staged multi-agent pipeline. Adversarial agents try to *disprove* each candidate at every gate. It uses cold-start reviewers to avoid anchoring and a cross-model-family critic. It rejected ~79% of 171 candidates and produced 4 CVEs. Its key lesson: 10 reviewers unanimously endorsed a non-existent OpenSSL padding oracle, and only an empirical test killed it. So an **empirical gate became mandatory**. [arXiv 2604.19049](https://arxiv.org/abs/2604.19049)
  - LLM verifiers show an "over-correction bias": they flag correct code as faulty. [arXiv 2508.12358](https://arxiv.org/html/2508.12358v1)
  - Most review false positives come from missing context or ignored project conventions. [arXiv 2505.17928](https://arxiv.org/pdf/2505.17928)
  - CodeCureAgent splits the work into a triage agent (true vs false positive) and a fix agent. [arXiv 2509.11787](https://arxiv.org/html/2509.11787v1)

**Scope across tools:** the default is the **diff plus surrounding/related code**. Whole-repo context is used to *understand* a change, not to review everything. Whole-codebase sweeps are mostly done by static analysis and security audits. **Noise control:** parallel passes with voting, a separate verifier, category exclusions, confidence thresholds, repo rule files, dedupe against earlier runs, and preferring precision over recall.

## 4. Find-and-fix loops

- **How fixes happen.** Options range from suggestion comments a human applies (Copilot, CodeRabbit) to an agent that writes and tests a fix in a sandbox and opens a PR or commit (Bugbot Autofix, Copilot agentic autofix). Most tools validate a fix by **re-running the detector** (CodeQL) plus the test suite. GitHub's earlier evaluation counted a fix as a success only if the alert disappeared *and* the tests passed. [GitHub blog](https://github.blog/engineering/platform-security/fixing-security-vulnerabilities-with-ai/)
- **Red/blue loops.** One agent attacks, another fixes, and the attacker re-attacks the fix. In practice, mature tools keep the reviewer read-only and run the fixer as a separate agent.
- **Stop conditions.** Common ones are:
  - no new findings above a severity threshold
  - a fixed iteration cap, typically 2–5 rounds
  - a budget
  - human sign-off

  Evidence on repair loops: 2 rounds capture 76–95% of the achievable gain, and 53% of the gain comes on the first attempt. Feeding the full history back in can *hurt*. [arXiv 2604.10508](https://arxiv.org/pdf/2604.10508), [repair-loop limits 2607.05197](https://arxiv.org/pdf/2607.05197)
- **Known risks.**
  - **Fixes add bugs.** Weaker models introduce new errors during repair (Olausson et al., "not a silver bullet").
  - **Overfitting to the critic.** Critics hallucinate flaws in correct code, and the fixer then breaks working code. Small critics also cause excessive loops. [ICLR 2026](https://iclr.cc/virtual/2026/10014641)
  - **Oscillation / endless loops.** One fix re-breaks something else. This is why fixed caps exist.
  - **Scope creep.** "Fixes" drift into redesign or style changes. Tools counter this by focusing on correctness and excluding style categories.
  - **False "resolved".** Bugbot has been reported marking findings resolved when the code didn't change. [forum](https://forum.cursor.com/t/bugbot-appears-to-resolve-prior-inline-findings-after-an-unrelated-commit/154401)
  - **Prompt injection** from the reviewed code. [security-review README](https://github.com/anthropics/claude-code-security-review)

## 5. Options menu for /cross-critique

| Design choice | Options | Standard / most common answer |
|---|---|---|
| **Scope modes** | diff only; diff plus related code; named section; whole repo; whole repo with focus on recent changes | Diff plus surrounding code is the norm. Whole-repo sweeps are rarer and usually split per module. "Focus on recent" fits the evidence that new code is where bugs are, and is how Google's mutation testing scopes its work. |
| **Lenses / checklists** | correctness, security (STRIDE/OWASP), concurrency, error handling/resilience, performance, tests (mutation-style), design/complexity, pre-mortem | Correctness first (Anthropic, Bugbot). Security as a separate lens. One agent per lens, run in parallel, is common. |
| **Proof requirement** | none (argument only); trace through the code; failing test/repro; property, fuzz or mutation evidence | Leading tools *verify* every finding. The strongest practice is an **empirical gate**: a failing test or repro, or else the finding is dropped or downgraded to "unproven". |
| **Severity rating** | Critical/High/Med/Low/Nit; CVSS; likelihood x impact; plus confidence | Severity scale plus a separate confidence score. Report only above a threshold. Nits are optional or dropped. |
| **Critic vs fixer** | same agent; separate agents; human fixes | Separate. The critic is read-only (Anthropic Code Review). A separate fixer runs in a sandbox (Bugbot Autofix). A cold-start or cross-model verifier counters anchoring. |
| **Noise control** | voting across parallel passes; verifier agent; dedupe; exclusions; precision over recall | All of the above. Teams measure "was it actually fixed" (resolution rate). |
| **Fix validation** | re-run the failing test, the full suite and the detector | The repro test must now pass, existing tests must stay green, and the critic re-attacks only the fixed area. |
| **Stop conditions** | zero findings; no new findings at or above a severity; round cap; budget; human sign-off | No new High+ *proven* findings **or** a 2–3 round cap, whichever comes first. Then report what remains. Never "until zero". |
| **Output** | inline comments; report; PR per fix | Ranked findings list with location, severity, confidence, repro and suggested fix. |
