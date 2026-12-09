---
status: accepted
---

# Output Templates are separate files that the brief lists

Each research `Output Type` lays out its section from its own `Output Template` at `skills/cross-research/playbooks/templates/<type>.md`. The type's `conjure-<type>.md` keeps its search method, and its `## Output Shape` becomes a one-line pointer to the template. The brief's fifth item lists the template of every type that runs, beside the playbooks. We chose separate files so that the user can open and read each layout on its own. ADR 0009 worried about files outside the brief, and listing the templates in the brief answers that worry.

Changed on 2026-12-09: the templates of `answer`, `principles`, `explanation` and `examples` now live in `skills/cross-research/playbooks/templates/<type>.md`, and each of their `conjure-<type>.md` points to its template.

## Considered Options

- **The template inside each conjure playbook's `## Output Shape`.** No new files, but the layout stays mixed in with the search method, and there is no file to open and read on its own.

## Consequences

- Adding an Output Type means adding a conjure playbook and a template.
- `best-practices` and `standards` are one kind of research ([ADR 0037](0037-best-and-standard-practice-are-one-kind-of-research.md)), so they share one template.
- `find-best-practice` and `research-options` take over their playbooks from `/cross-research`. The plan that builds them decides where their templates are kept.
- `prototypes` gets no template: ADR 0010 removes it from research.
