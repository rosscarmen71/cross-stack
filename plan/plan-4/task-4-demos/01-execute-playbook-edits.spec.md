# Spec: /cross-execute reuses saved prototypes

## Behaviors
- **Given** an open decision during execution, **when** a `plan/plan-<id>/prototypes/*/README.md` verdict answers that decision, **then** the playbook uses that verdict, builds nothing, and goes to Report.
- **Given** no saved verdict answers it in a `hands-on` run, **when** the playbook reaches step 1c, **then** it builds nothing and reports `needs-human` with a ready `/cross-prototype` call, which the main agent offers to the user.
- **Given** no saved verdict answers it in a `hands-off` run, **when** the playbook builds variants, **then** each part is marked REAL or DUMMY and the verdict is written in the format of `skills/cross-prototype/templates/prototype-readme.md`.
- **Given** a `hands-off` run, **when** the playbook runs, **then** it never calls `/cross-prototype`.
- **Given** the user says no to the prototype in a `hands-on` run, **when** the main agent replies, **then** the user decides from the alternatives in the report.

## Rules
- Exactly three additions to `skills/cross-execute/playbooks/prototype.md`, and no line removed:
  1. After step 1, a new step: `1b. Check \`plan/plan-<id>/prototypes/*/README.md\`. If one already answers this decision, use its verdict and skip to Report.`
  2. After step 1b, a new step: `1c. No saved answer: check the Run Settings' rule for undecided choices. With \`hands-on\`, build nothing and report \`needs-human\` with the alternatives and a ready \`/cross-prototype\` call (\`Caller: cross-execute\`, \`Request:\`, \`Demo:\`, \`Context:\`). The main agent offers it to the user and runs it with them, and the run continues with the verdict. With \`hands-off\`, never call \`/cross-prototype\`: carry on with step 2.`
  3. At the end of step 3: `Mark every part REAL or DUMMY, and write the verdict in the format of \`skills/cross-prototype/templates/prototype-readme.md\`.`
- No other `/cross-execute` file changes.

## Examples
| Input | Expected output |
|-------|-----------------|
| Open decision "polling or SSE?" with `plan/plan-5/prototypes/01-plan-view-refresh/README.md` picking B | SSE is used and nothing is built |
| Open decision "card or table layout?" with no saved prototype, `hands-on` | The run pauses, and the main chat asks: "Card or table? Want to see both?" |
| The same decision, `hands-off` | Throwaway variants, REAL/DUMMY marked, verdict in the template's format |

## Not shown in the demo
n/a
