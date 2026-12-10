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


PLAN_33_RESTORES = {
    # generated from `git diff c303ea6 04f5d2a -- docs/plan-files.md`, one unchanged line around each block
    'docs/plan-files.md': [
        ((
            '├── test/  (or wherever the project keeps tests)',
            '│   ├── plan-7-coverage.md                the Coverage Map: which Check proves which requirement',
            '│   ├── ...the Checks...',
        ), (
            '├── test/  (or wherever the project keeps tests)',
            '│   ├── coverage/                         the Layer File and one Coverage Map per Area: what each Check requires today, and its history',
            '│   ├── ...the Checks...',
        )),
        ((
            '',
            '## Who writes what',
        ), (
            '',
            "The Checks are **one set** that describes how the project works today, grouped by Area. A later plan reuses, changes or deletes a Check only as its What Changes From Before says, and every change adds a row to its Area's history, which is never edited. `check-coverage-maps` fails when a map and the real Checks drift apart. A project started before this, filed by plan with one `plan-<id>-coverage.md` per plan, keeps that layout until it is moved.",
            '',
            '## Who writes what',
        )),
        ((
            '| `/cross-plan`, with you | The plan, the Sub-plans, the demos and their spec files | Your answers |',
            '| A Verification Handler, at the start of a run | The Checks, the Coverage Map, the evidence | The plan, the Sub-plans and the demos. Never the code |',
            '| The Execution Agent, during a run | The queue, the verdicts, the two files for the hook, and the statuses and log inside the plan | The plan and what the other agents report |',
        ), (
            '| `/cross-plan`, with you | The plan, the Sub-plans, the demos and their spec files | Your answers |',
            '| A Verification Handler, at the start of a run | The Checks, the Coverage Maps, the evidence | The plan, the Sub-plans and the demos. Never the code |',
            '| The Execution Agent, during a run | The queue, the verdicts, the two files for the hook, and the statuses and log inside the plan | The plan and what the other agents report |',
        )),
        ((
            '',
            'The Checks exist, and fail, before any product code is written. The agent writing the code never opens the Checks, the Coverage Map or the evidence.',
            '',
        ), (
            '',
            'The Checks exist, and fail, before any product code is written. The agent writing the code never opens the Checks, the Coverage Maps or the evidence.',
            '',
        )),
        ((
            '',
            'If a requirement has no Check, the Coverage Map says so with a reason, and the run reports it.',
            '',
        ), (
            '',
            'If a requirement has no Check, the Verification Handler says so with a reason, and the run reports it.',
            '',
        )),
    ],
}


def undo_plan_33_restores(rel, text):
    """text with every plan 33 restore block of rel that occurs exactly once turned back into its lines before.

    PLAN_33_RESTORES holds plan 32's lines in docs/plan-files.md (116dff5) that plan 37's merge of main (a46567a) had
    undone and plan 33 put back (04f5d2a), by the user's decision 2b of 2026-12-10 (plan/plan-33.md, road map evolution).
    Plan 37's task 4 word-for-word guard freezes the file as plan 37 had it, without them, so it alone undoes them.
    Plan 34's word-for-word guard must not: its baseline already holds plan 32's text. A block that is changed or moved
    later is not found, and the guard sees all of its lines as plan 37 had them. Every other changed line still shows."""
    for old, new in PLAN_33_RESTORES.get(rel, ()):
        after = "".join(l + "\n" for l in new)
        if text.count(after) == 1:
            text = text.replace(after, "".join(l + "\n" for l in old))
    return text
