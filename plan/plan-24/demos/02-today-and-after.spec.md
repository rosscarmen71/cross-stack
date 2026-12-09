# Spec: Pretend chats, today and after

## Behaviors
- **Given** /cross-plan is working out how to build something with more than one sensible arrangement that other parts depend on (steps 3 and 4.4), **when** it shows the ways, **then** it shows `📖 Applying principle-shaping-or-settled-work`, lists the better-organized way first marked recommended, gives what each way costs, and lets the user choose.
- **Given** the same step notices mess the user did not ask about, **when** it answers, **then** it mentions the mess in one line and does not plan to change it.
- **Given** the user agreed to tidying during planning, **when** /cross-plan proposes Tasks (step 4), **then** the tidying is a Task of its own, placed before the Tasks that depend on it.
- **Given** grill-how asks a question that is not about how pieces are arranged, **when** it asks, **then** it does not apply rule 1.
- **Given** /cross-verification writes a Check for code that is hard to reach, **when** it writes it, **then** it uses the pieces the plan names, changes no product code to make testing easier, and reports the difficulty.
- **Given** /cross-verification reaches step 4.3 with 3 or more parallel-safe batches of real work, **when** it plans the batches, **then** it shows `📖 Applying principle-use-helpers-on-purpose` and gives each batch to a helper, each with its goal, files, rules and what to send back.
- **Given** a single small batch, **when** it plans it, **then** it writes it itself.
- **Given** /cross-research starts researchers and its Link Checker, **when** it runs, **then** it does what it does today, plus the 📖 line for each rule.
- **Given** a build whose design cannot be followed as written, **when** this plan is built but Plan: Builds that solve problems is not, **then** /cross-execute behaves exactly as today.

## Rules
- This plan adds pointers only at: /cross-plan steps 3, 4 and 4.4, grill-how, /cross-verification (where it writes Checks, and step 4.3), and /cross-research (where researchers are started, and the Link Checker step in both scope playbooks).
- No pointer is added where a step currently says something the rule contradicts.
- No file under `skills/cross-execute/`, `agents/`, `skills/cross-map/` or any pstack skill changes.

## Examples
| Input | Expected output |
|-------|-----------------|
| /cross-plan: "how should the colors be saved?" | Tidiest way first, marked recommended, user chooses |
| grill-how: "which color should weekends be?" | No mention of organization |
| /cross-verification with 6 independent batches | 6 helpers |
| /cross-verification with 1 batch of 3 tests | Writes it itself |
| /cross-execute: the How can't be followed | Stops and asks, as today |

## Not shown in the demo
- The chats are invented. Real wording will differ; what must match is the order of options, the recommendation, the 📖 lines and who does the work.
- The calendar app is a made-up example, not a project in this repo.
