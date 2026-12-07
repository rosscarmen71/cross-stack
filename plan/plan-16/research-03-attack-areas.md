# Research 03: Attack areas (lenses) for `/cross-critique`

Question: which attack areas should `/cross-critique`'s attackers cover, so that "every reason it is not bulletproof" maps to a concrete checklist, and the report can show which areas were tried on which part of the scope?

## 1. What the sources name

| Source | Lenses it names |
|---|---|
| OWASP Top 10:2025 (https://top10.owasp.org/2025) | A01 Broken Access Control, A02 Security Misconfiguration, A03 Software Supply Chain Failures, A04 Cryptographic Failures, A05 Injection, A06 Insecure Design, A07 Authentication Failures, A08 Software or Data Integrity Failures, A09 Logging and Alerting Failures, **A10 Mishandling of Exceptional Conditions** (new: error handling is now a security category) |
| OWASP ASVS 5.0 (https://github.com/OWASP/ASVS) | 17 chapters. V1 Encoding and Sanitization, V2 Validation and **Business Logic**, V3 Frontend, V4 API, V5 File Handling, ... V16 Logging and Error Handling |
| CWE Top 25 2024 (https://cwe.mitre.org/top25/archive/2024/2024_top25_list.html) | Grouped: injection (79, 89, 78, 77, 94), path traversal (22), file upload (434), authn/authz (862, 863, 287, 306, 269), deserialization (502), info exposure (200), hard-coded secrets (798), memory (787, 125, 416, 119, 476), integer overflow (190), **uncontrolled resource consumption (400)**, input validation (20) |
| OWASP Code Review Guide (https://owasp.org/www-project-code-review-guide/) | Input validation, authn, authz, session, crypto, error handling, logging, data validation, race conditions, buffer overruns |
| SEI CERT coding standards (https://wiki.sei.cmu.edu/confluence/display/seccode) | Per-language chapters: input validation and data sanitization, expressions, integers, strings, memory, file I/O, **concurrency / thread APIs**, error handling, environment, serialization |
| STRIDE (https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats) | Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege |
| Google eng-practices (https://google.github.io/eng-practices/review/reviewer/looking-for.html) | Design, Functionality (incl. edge cases, concurrency/races, "think like a user"), Complexity, Tests, Naming, Comments, Style, Consistency, Documentation, Every line, Context |
| Google SRE launch checklist / PRR (https://sre.google/sre-book/launch-checklist/, https://sre.google/sre-book/evolving-sre-engagement-model/) | Architecture, capacity and load, failure modes and redundancy, client behaviour (retries, thundering herd), dependencies, monitoring, rollout and rollback, data integrity and backup, security |
| Chaos engineering (https://principlesofchaos.org/) | Inject real-world failures: process kill, dependency down, latency, disk full, clock skew; prove the steady state holds |
| Lu et al., ASPLOS 2008 concurrency study (https://www.cs.columbia.edu/~junfeng/08fa-e6998/sched/readings/concurrency-bugs.pdf) | Atomicity violation, order violation, deadlock. Secondary summaries put ~97% of non-deadlock bugs in the first two |
| Anthropic `/security-review` prompt (https://github.com/anthropics/claude-code-security-review, `claudecode/prompts.py`) | Input validation/injection (SQL, command, XXE, template, path traversal), authn/authz, crypto and secrets, code execution (deserialization, eval, XSS), data exposure. **Excludes DoS/resource exhaustion and rate limiting** |
| Anthropic `/code-review` plugin (https://claude.com/marketplace/plugins/code-review) | Five parallel angles: CLAUDE.md compliance, bug detection, git-history context, previous PR comments, code-comment compliance; confidence filter (secondary sources say 80/100) |
| Cursor Bugbot (https://cursor.com/bugbot, https://cursor.com/docs/bugbot) | Logic bugs, edge cases, null derefs, race conditions, missing error handling, security; style excluded; `.cursor/BUGBOT.md` adds project rules |
| OpenAI Codex review (https://developers.openai.com/codex/integrations/github) | Posts only P0/P1. P0: security regressions, auth bypass, data loss. P1: performance, concurrency, sensitive logging. AGENTS.md steers it |
| CodeRabbit (https://docs.coderabbit.ai/pr-reviews/review-instructions) | Built-in review plus per-glob `path_instructions` (e.g. "check input validation and authorization" for `src/controllers/**`) |
| Greptile (https://greptile.com/docs/code-review/greptile-config-reference) | `commentTypes`: syntax, logic, style, info; strictness 1-3; custom rules file |

Local pstack:
- `interrogate` names **no lenses**. Its one brief is "Break this change. Prove each finding with a run..." and it excludes "style, naming, structure, and risks that need a future change to matter" (`~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/skills/interrogate/SKILL.md:21`). Variety comes from different models, not from different areas (`:19`, `:27`).
- `blast-radius` adds one lens the others lack: breakage **outside the diff**, "where grep stops": library source and pinned version, timing (teardown, microtasks), wire formats, DB columns, other languages reading the same bytes, feature flags, code three hops downstream (`.../skills/blast-radius/SKILL.md:35`). It also gives a proof ladder, said-so -> file:line -> walked -> ran -> reproduced in app (`:23-27`), which fits the proven / suspected split.

## 2. Candidate attack areas (12)

U = universal (run on every scope). C = conditional (run only when the trigger is present).

| # | Area | One-line definition | Two example breaks | How a break is proven | Sources | U/C |
|---|---|---|---|---|---|---|
| 1 | **Intent and logic** | Code does not do what its docs, names or spec say | off-by-one drops the last item; a documented flag is ignored | a test or CLI call whose output differs from the documented output | Google Functionality, Bugbot, Codex, `/code-review` | U |
| 2 | **Edge and boundary inputs** | Valid but unusual inputs: empty, huge, unicode, spaces in paths, missing optional fields | empty plan file crashes the parser; a filename with a space splits into two args | table test or property-based fuzz (Hypothesis) that prints the failing input | CWE-20, ASVS V2, Bugbot "edge cases", CERT | U |
| 3 | **Error handling and failure paths** | What happens when a call fails: swallowed errors, wrong exit code, partial output, fail-open | a hook crashes on bad JSON and exits 1, which lets the tool call through; `except: pass` hides a missing file | feed bad input or delete a dependency, show the exit code / traceback / missing message | OWASP A10:2025, ASVS V16, CERT ERR, Bugbot | U |
| 4 | **State, persistence and idempotency** | Crash or rerun mid-operation leaves corrupt, partial or duplicated state | `kill -9` mid-write leaves a truncated status file; running a step twice appends duplicates | kill-at-random-point loop, then validate files; run twice and diff | SRE PRR (data integrity), chaos, pstack `make-operations-idempotent` | C: writes files/DB/git |
| 5 | **Concurrency and shared state** | Atomicity / order violations and deadlock between threads, processes or parallel agents | two agents write the same file, so one update is lost; check-then-act on a path (TOCTOU) | script that starts N writers at once and counts the lost updates; repeat-until-fail loop | Lu et al., CERT CON, Google, Bugbot, Codex P1, CWE-367 | C: shared state or parallel actors |
| 6 | **Injection and untrusted input** | Data becomes code or a path: shell, SQL, template, path traversal, deserialization, prompt injection | `../` in a URL reads a file outside the root; a branch name with `;` runs in a shell | crafted request or argument, show the leaked file or the marker file it created | OWASP A05, CWE 22/78/89/94/502, `/security-review`, ASVS V1/V5 | C: untrusted input crosses a boundary |
| 7 | **Access control and guard bypass** | A rule that should refuse an action can be routed around | a write blocked by path is allowed through a relative path or a symlink; an unauthenticated endpoint changes state | perform the forbidden action and show it succeeded | OWASP A01/A07, CWE 862/863/287/306, STRIDE E/S | C: there is a guard, permission or auth |
| 8 | **Secrets and data exposure** | Sensitive data leaks through logs, errors, URLs, committed files, network binds | a server binds 0.0.0.0 and serves private files to the LAN; a token printed in a traceback | grep the output or log for the secret; curl from another interface | CWE-200/798, ASVS, `/security-review`, Codex P1, STRIDE I | C: secrets/PII or a network listener |
| 9 | **Resource exhaustion and performance** | Unbounded time, memory, disk, handles or retries | a 1 GB request body read into memory; a retry loop with no limit | time/memory measurement against a stated limit; oversized-input script | CWE-400, STRIDE D, SRE capacity, Codex P1 (note: `/security-review` excludes it) | C: loops on external input, long-running processes |
| 10 | **Environment and dependencies** | Breaks under a different OS, Python version, cwd, locale, missing tool, or a changed library | `python3.9` lacks a `3.10+` feature; a script works only when started from the repo root | run in a clean venv / another cwd / with PATH stripped, show the failure | SRE dependencies, OWASP A03 supply chain, CERT ENV, blast-radius "pinned version" | U |
| 11 | **Integration and blast radius** | A change breaks a caller, consumer or contract outside the scope | renaming a heading breaks a test or skill that parses it; a changed file format breaks the viewer | run the downstream consumer (other tests, the viewer) and show it fail | pstack blast-radius, `/code-review` git-history angle, Google Context | U (on branch scope); C on whole repo |
| 12 | **Verification gaps** | Tests or checks that pass while the behaviour is broken | a test asserts a string exists, not that it is used; a check is skipped on CI | mutate the code (flip a condition), show the test suite still passes | Google Tests, mutation testing practice, pstack `never-weaken-a-check` | U |

Optional 13th, for an AI-skills repo: **Instruction and doc consistency.** Two skill files or docs contradict each other, or a doc claims something the code does not do. Proof: quote both lines, and run the tool to show which one is true. Sources: `/code-review` CLAUDE.md compliance and code-comment angles, Google Documentation. This is the nearest thing these sources have to a "logic bug" in markdown.

Left out as lenses: style, naming and complexity. `interrogate` (`SKILL.md:21`), Bugbot and Codex all exclude them, and none of them can be shown as a break by running something. They can go in the "weak spots" list.

## 3. How tools pick areas and show coverage

- **Fixed area list in the prompt**: `/security-review` uses one fixed category list, applied to every diff. `/code-review` uses a fixed set of 5 angles, one agent per angle. Coverage is implicit: every angle runs on the whole diff.
- **Config picks areas per path**: CodeRabbit `path_instructions` and Greptile rules / `commentTypes` attach lenses to globs. Bugbot uses `BUGBOT.md`, and Codex uses AGENTS.md. The area choice is a human decision, made once in config.
- **No areas at all**: `interrogate` (pstack) spreads its effort by model, not by area, so nothing records which areas were tried.
- **Severity gating instead of coverage**: Codex posts only P0/P1, and `/code-review` drops low-confidence findings. None of the AI tools surveyed shows an "areas x files tried" matrix. Mature security programs do (for example, ASVS reports list each requirement as pass, fail or not applicable), and SRE PRRs record each checklist item as done or waived.
- Recommended for `/cross-critique`: a triage step marks each area **applies / not applicable (with a one-line reason, e.g. "no shared state")** for each part of the scope, using the triggers in column U/C. Attackers then get area assignments, and the report ends with a matrix of parts x areas, where each cell is proven-break / suspected / tried-clean / N/A. That makes "not bulletproof" auditable, and it matches the ASVS "N/A with reason" convention.

## 4. Target repo: Cross_Skills

This repo is mostly markdown skills, plus `skills/cross-plan/tools/serve-plan.py`, `agents/hooks/guard-verification-layer.py`, `docs/images/build.py` and Python tests. `skills/cross-critique/` exists but is empty. The areas that matter most:

1. **Access control / guard bypass (7)**. The guard hook is a security boundary for sub-agents. It finds Bash paths by splitting on punctuation and skips tokens that have no `/` and do not start with `~` (`agents/hooks/guard-verification-layer.py:230-232`). So `cd test/plan_4 && cat x.py` hides `x.py`, and so do paths built from variables or `$(...)`. That is a *suspected* bypass to prove by sending the hook JSON on stdin.
2. **Error handling (3)**. The hook reads `json.load(sys.stdin)` (`:197`), and a crash there may fail open. Exit code 2 means "refuse" (`:30`, `:50`).
3. **Injection / path traversal (6) and exposure (8)**. `serve-plan.py` serves `/plan/...` behind a `realpath` + `startswith(plan_root + os.sep)` check (`skills/cross-plan/tools/serve-plan.py:71-74`). It binds `127.0.0.1` (`:26`) and uses `ThreadingHTTPServer` (`:137`). Try encoded `..`, symlinks inside `plan/`, and DNS rebinding (no Host check).
4. **Concurrency and state (4, 5)**. Parallel sub-agents, worktrees under `.cross-worktrees/`, and status files written by several agents. Recent commits (`54ba019`, `ebc986d`) fix exactly this kind of state handoff.
5. **Instruction consistency (13), integration (11) and verification gaps (12)**. Most of the repo is skills that other skills and tests parse. Contradictions between skills, or tests that only grep for strings, are the most likely breaks.
6. **Environment (10)**. The tests run on Python 3.9 (the `cpython-39` pyc files), so 3.10+ syntax is a real break.

Less relevant: auth/crypto, SQL, and memory safety (no listener beyond localhost, no DB).
