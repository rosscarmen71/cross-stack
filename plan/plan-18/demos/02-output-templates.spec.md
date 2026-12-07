# Spec: Output templates for 6 Output Types

## Behaviors
- **Given** any of 6 Output Types (answer, options, best-practices, principles, explanation, examples), **when** its conjure playbook runs, **then** it writes its section from that type's own output template file at `skills/cross-research/playbooks/templates/<type>.md`, which the playbook's `## Output Shape` points to and the brief lists.
- **Given** any Output Type section, **when** it is written, **then** it opens with a `Kind:` line whose value is one of SCHOOLS OF THOUGHT (with the number of camps), CONSENSUS, EMERGING or THIN EVIDENCE.
- **Given** Kind is SCHOOLS OF THOUGHT, **when** the section is written, **then** its items are grouped by or tagged with their camp, as each template shows:
  - answer: "Where camps differ", with each camp's answer.
  - options: a Camp column.
  - best-practices: camp blocks.
  - principles: grouped by school.
  - explanation: one causal chain per explanation, plus "Where they disagree" and "Best supported".
  - examples: cases grouped by camp, at least one per camp.
- **Given** Kind is CONSENSUS, **when** the section is written, **then** it has no camps and keeps today's single-item shape for that type.
- **Given** any item a reader must judge (a camp, option, principle, explanation or case), **when** the section is written, **then** the item has explanation text of 2–4 sentences: "How it works" and "The case for it", "In plain words", or "What happened", as its template says.
- **Given** a research run, **when** the scope playbook (`scope-broad.md` or `scope-narrow.md`) runs any Output Type, **then** it applies the shared rule: look for schools of thought and set the Kind line.

## Rules
- Today's Finding format (`F<n>`), confidence labels (`high / medium / low`) and source kinds (`primary / practitioner / forum`) are kept, not replaced.
- Every template keeps today's required parts for its type, such as one recommendation in options, "So what" in explanation, and "Pattern" in examples.
- A decision rule always comes with a Why of 1–3 sentences.
- `standards` is plan 11's: its playbook, template and layout. It gets the `Kind:` line and the Camp Challenger through the shared scope rules.

## Examples
| Input | Expected output |
|-------|-----------------|
| answer: "Should I squash-merge?" (camps disagree) | Kind: SCHOOLS OF THOUGHT (2 camps); Answer for your case + Why; Where camps differ: linear-history camp → squash, full-history camp → merge commits; Evidence; Confidence |
| explanation: "Why does HTTP/2 not fix head-of-line blocking fully?" (settled) | Kind: CONSENSUS; one causal chain, as today |
| examples: "How have teams done monorepo vs polyrepo?" | Kind: SCHOOLS OF THOUGHT (2 camps); ≥ 1 case per camp, each with a link and "What happened"; Pattern by camp |

## Not shown in the demo
- `prototypes` is not covered: ADR 0010 and plan 4 remove it from research.
- The exact wording of the shared rule in the scope playbooks.
