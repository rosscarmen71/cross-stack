"""Plan 33's lines (move late plans into the one set), for the older guards that freeze the text of the files it changes.

plan/plan-33.md, road map evolution 2026-12-10, decision 1 ("Update them."): the older guards of plan 34's word-for-word
check and plan 37's README check allow the lines plan 33 added to `README.md` and `skills/cross-verification/SKILL.md`.

PLAN_33_EDITS maps each such file to plan 33's edits, as (lines before, lines after) blocks, each with one unchanged
line around it so it is found in one place only. These are the only lines allowed: `undo_plan_33` turns each block
found exactly once back into its lines before, so a guard then sees the file as if plan 33 had not touched it. A
block that is changed or moved later is not found, and the guard sees all of its lines as it did before.
"""

PLAN_33_EDITS = {
    # generated from the files as they were before plan 33's #135 (c303ea6) and as that merge left them (10984da)
    'README.md': [
        ((
            '    ├── cross-verification/         build the Verification Layer',
            '    │   └── playbooks/              from scratch, or from existing tests',
            '    ├── cross-execute/              run a plan',
        ), (
            '    ├── cross-verification/         build the Verification Layer',
            '    │   └── playbooks/              from scratch, from existing tests, or moving old tests',
            '    ├── cross-execute/              run a plan',
        )),
    ],
    'skills/cross-verification/SKILL.md': [
        ((
            "4. Pick the Evidence folder: the project's existing results folder if it has one, else `<verification home>/evidence/`. If it is not already ignored by git, put a `.gitignore` containing `*` inside the Evidence folder itself. Never edit the project's own `.gitignore`, since it is outside the Verification Layer and may be part of what the plan changes.",
            '5. **Tell the layout**, in the verification home: `coverage/layer.md` means the project uses the **one set**. `plan-<id>-coverage.md` files and no Layer File mean it is **filed by plan**. Both mean it is **half moved**: stop before writing anything, name the Layer File and every `plan-<id>-coverage.md`, and tell the user the project is half moved. Neither means it gets the one set from scratch.',
            '',
        ), (
            "4. Pick the Evidence folder: the project's existing results folder if it has one, else `<verification home>/evidence/`. If it is not already ignored by git, put a `.gitignore` containing `*` inside the Evidence folder itself. Never edit the project's own `.gitignore`, since it is outside the Verification Layer and may be part of what the plan changes.",
            "5. **Tell the layout**, in the verification home: `coverage/layer.md` means the project uses the **one set**. `plan-<id>-coverage.md` files and no Layer File mean it is **filed by plan**. A Layer File plus a `plan-<id>-coverage.md` whose Checks are only on the current branch, not in the project's main branch, mean **one late plan**, not a half move: a plan whose branch still files its Checks by plan in a project that has moved. Both mean it is **half moved**: stop before writing anything, name the Layer File and every `plan-<id>-coverage.md`, and tell the user the project is half moved. A per-plan map that is also in main (`git cat-file -e <main>:<path>` succeeds) always means half moved. Neither means it gets the one set from scratch.",
            '',
        )),
        ((
            '   * One set → `./playbooks/one-set.md`.',
            '   * Filed by plan → `./playbooks/from-existing.md`, exactly as before, even when the plan or Tasks say to start from scratch, so the project is never half moved.',
        ), (
            '   * One set → `./playbooks/one-set.md`.',
            "   * One late plan, a Layer File plus a per-plan map whose Checks are only on the current branch, not in main → `./playbooks/move.md`, One late plan, first: it moves that plan's Checks into the one set in a commit of its own and tells the user in one line. Then `./playbooks/one-set.md`.",
            '   * Filed by plan, for a plan that asks to move the whole project into the one set → `./playbooks/move.md`, The whole project, in place of `./playbooks/from-existing.md`.',
            '   * Filed by plan → `./playbooks/from-existing.md`, exactly as before, even when the plan or Tasks say to start from scratch, so the project is never half moved.',
        )),
    ],
}


def undo_plan_33(rel, text):
    """text with every plan 33 block of rel that occurs exactly once turned back into its lines before."""
    for old, new in PLAN_33_EDITS.get(rel, ()):
        after = "".join(l + "\n" for l in new)
        if text.count(after) == 1:
            text = text.replace(after, "".join(l + "\n" for l in old))
    return text
