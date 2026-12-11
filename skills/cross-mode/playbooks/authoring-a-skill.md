### Authoring or modifying a skill

**You own the skill's voice.**

1. Use `skill-creator`. In this stack, a new skill also gets a row in `rules/cross-doors.md` as a door (with `disable-model-invocation: true`) or a part, and the work-like-a-professional line in its first 15 lines; one adapted from pstack gets an `ADAPTED.md` row.
2. Validate the skill: frontmatter has `name` and `description`, referenced files exist, cross-skill links resolve.
3. Test cases if structural. If subjective, run it on 3 requests (a normal one, a hard one, one where it should hold back) through `playbooks/eval.md`'s step 2, and read every result.
4. Run `playbooks/opening-a-pr.md`.

When in doubt, delete. Keep only prose that changes a decision. Tell it to do the thing and skip the reason. Explain only when the rule is confusing without one. Match tone to scope. Point at structural sources (types, READMEs, config) per the **encode-lessons-in-structure** principle skill. Delegate to other skills by path. Don't restate. A workflow you keep hitting but isn't captured → propose a new skill.

**Reply:** summary of the skill, key design decisions, validation notes.
