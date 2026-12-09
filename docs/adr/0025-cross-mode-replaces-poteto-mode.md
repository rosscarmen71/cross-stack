---
status: accepted
---

# /cross-mode replaces poteto-mode instead of sitting beside it

`/cross-mode` is to this stack what poteto-mode is to pstack: one command that does any task in the user's working style, with its own always-on rules and playbooks. It takes in poteto-mode's working rules and the playbooks the user wants, and poteto-mode does not become a skill here. We chose this because the user wants one "everything interface" for their skills. Nothing poteto-mode does is dropped without the user's yes.

## Considered Options

- **Keep both, and let the user choose which to type.** It keeps pstack's text whole, but the user has to pick between two front doors for every task.
- **Keep both, with `/cross-mode` calling poteto-mode for problem-solving.** The user types one command, but two sets of always-on rules apply at once and can contradict each other.

## Consequences

- `/cross-mode` does most jobs itself, new features included, and follows pstack unless the user has decided otherwise. It can open `/cross-execute`, `/cross-critique`, `/cross-design`, `/cross-prototype` and `/cross-research`.
- It never opens `/cross-plan` or `/cross-map`. Only the user starts `/cross-map`, and only the user and `/cross-map` start `/cross-plan`.
- Two things poteto-mode does are left out, with the user's yes: merging into the project by itself, and writing plans.
- Newer versions of poteto-mode have to be brought into `/cross-mode` by hand.
- The pstack plugin can only be uninstalled without losing anything once `/cross-mode` holds what the user wants from poteto-mode.
