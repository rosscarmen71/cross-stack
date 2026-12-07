# Research 01: organizing and maintaining a long-lived acceptance-test layer

Web research by a general-purpose sub-agent, 2026-12-03, for plan 14. Every claim cites its source.

## Bottom line
Sources broadly agree, and none support per-ticket folders: organize tests and specs by the capability or behavior they cover, and keep the ticket ID as metadata (a tag or a trace link). A later change that alters behavior edits the existing test or spec in that same change, so the suite always describes current behavior. History lives in version control and in archived change records.

## Findings
| Practice | What it says | Sources | How mainstream |
|---|---|---|---|
| Organize by capability, not by ticket | Stories are for planning; specs describe current behavior by functional area | Adzic 2014 https://gojko.net/2014/03/25/throw-user-stories-away-after-they-are-delivered/ ; Effective BDD ch.10 https://www.manning.com/preview/effective-behavior-driven-development/chapter-10 ; SpecFlow https://specflow.org/challenges/organise-feature-files/ | Broad consensus in BDD/SbE |
| A 1:1 story-to-test file is an anti-pattern | Old tests freeze, duplicates pile up, tests get brittle | Schwab 2011 https://www.stephan-schwab.com/2011/03/11/dont-tie-cucumber-features-11-to-stories.html | One explicit source; others imply it |
| Test behaviors; a test changes only when behavior changes | Refactors, features and bug fixes don't edit old tests; a behavior change edits them in the same change | Software Engineering at Google ch.12 https://abseil.io/resources/swe-book/html/ch12.html | Mainstream, authoritative |
| Ticket ID as a tag or trace link | `@issue:X` tags or requirements-tool links, not folders | Serenity/JS https://serenity-js.org/handbook/integration/jira-and-other-issue-trackers/ ; IBM ELM / Jama | Common |
| Suspect-link review when a requirement changes | The changed requirement flags its linked tests; each is reviewed (keep / update / invalidate) | IBM https://www.ibm.com/docs/SSYMRC_7.0.3/com.ibm.jazz.vvc.doc/topics/c_linkval.html ; NASA SWEHB https://swehb.nasa.gov/x/qYGZD | Standard in regulated tooling |
| Delete obsolete tests; quarantine only flaky ones | Delete tests whose behavior is gone; quarantine non-determinism with a cap and a deadline | Fowler https://www.martinfowler.com/articles/nonDeterminism.html ; arXiv https://arxiv.org/pdf/2409.06416 | Quarantine mainstream; pruning mostly opinion |
| Change deltas merge into one living spec | A per-change folder exists only while the change is in flight (ADDED/MODIFIED/REMOVED), then merges in and is archived | OpenSpec https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/concepts.md ; Kiro https://kiro.dev/docs/specs/best-practices/ ; Böckeler https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html | Emerging (2025–26) |
| Capability evals graduate into a regression suite | New checks join one permanent suite once they pass | Anthropic https://www.anthropic.com/research/demystifying-evals-for-ai-agents | Emerging, one authoritative source |
| Impact analysis before changing | Find the affected tests via trace links, update them, then run regression | ISTQB CTFL v4 https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf | Mainstream |

## Recommendations for the `test/plan_N/` setup
1. Replace `test/plan_N/` with a capability-organized tree; a plan's new Checks go into the capability they cover.
2. Put plan and requirement IDs in metadata on each Check; generate the coverage report from them instead of a hand-kept `plan-N-coverage.md` per plan.
3. A behavior change edits the existing Check in the same plan; delete Checks whose behavior is gone, and record why.
4. If a per-plan staging area is still wanted, use the OpenSpec lifecycle: ADDED/MODIFIED/REMOVED while the plan is in flight, then merge and archive.
5. Add a light "suspect" step: when a plan changes a requirement, list every Check tagged with it and record keep, update or delete for each.

## Caveats
- The normative texts of ISO 29119, IEEE 829 and DO-178C could not be read.
- No Beck or Farley source on folder layout was found.
- The AI spec-driven tooling is young.
