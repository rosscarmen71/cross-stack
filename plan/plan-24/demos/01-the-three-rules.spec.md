# Spec: The three rules

## Behaviors
- **Given** a skill step that names `principle-shaping-or-settled-work`, `principle-use-helpers-on-purpose` or `principle-maker-never-has-the-last-word`, **when** the agent reaches that step, **then** it reads `skills/principle-<name>/SKILL.md` in full and shows `📖 Applying principle-<name>` in the chat.
- **Given** Shaping Work (more than one sensible way to arrange the pieces, and other parts will depend on the choice), **when** the agent offers ways to build it, **then** the better-organized way is listed first and marked as recommended, and the user chooses.
- **Given** Settled Work, **when** the agent changes something, **then** it makes the smallest change that solves it and reorganizes nothing the user did not agree to.
- **Given** a step that names `principle-maker-never-has-the-last-word`, **when** the maker is done, **then** a fresh agent that has not seen the maker's reasoning decides whether it works.

## Rules
- Each of the three rules exists once, in `skills/principle-<name>/SKILL.md`, with the text shown in the deck, word for word unless the user changes it.
- No skill copies a rule's text. A skill names the rule at the step that uses it.
- Each rule file has `disable-model-invocation: true`, like every other principle.
- Each rule ends by naming the decision records it comes from: 0026 and 0040, 0029, and 0028.

## Examples
| Input | Expected output |
|-------|-----------------|
| "let show-plan hide finished plans" | Settled Work: one sensible place, so it is just done |
| "how should colors be saved for my calendar?" while planning | Shaping Work: the tidiest way first, recommended, the user chooses |
| A typo fix in a skill | No fresh agent checks it |
| A changed line telling a skill's agent to do something else | One fresh agent checks it |

## Not shown in the demo
- Which steps point to which rule. That is in round 1's table and demo 02.
- The decision records the rules come from (0026, 0028, 0029, 0040), which already exist in `docs/adr/`.
