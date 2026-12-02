---
status: accepted
---

# The Decision Tree playbook ships a tested template

Every other demo playbook in `/cross-plan` is instructions only: the agent hand-builds a fresh HTML file each time. The Decision Tree playbook instead ships one tested file, `skills/cross-plan/templates/decision-tree-demo.html`, which the agent copies and fills in with only the tree data and its behaviors. We chose this because walking a case through a tree, and especially ticking a behavior tree (sequence, fallback, parallel and repeat nodes returning success or failure), is easy to get subtly wrong. Two such bugs appeared while building the first prototype, and rebuilding that logic for every demo is where tree demos would break.

## Considered Options

- **Hand-built each time, like the other playbooks.** Keeps every playbook instructions-only, but each agent re-solves the walk and tick logic and can reintroduce the same bugs.

## Consequences

- A "Demo Playbook" may now include a template it tells the agent to use (see `GLOSSARY.md`).
- Fixing a bug in tree demos means fixing the template once. Demos already made from an older copy keep their own copy.
