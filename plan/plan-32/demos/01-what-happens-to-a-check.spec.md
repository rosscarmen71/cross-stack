# Spec: What happens to a Check in the one set

What `01-what-happens-to-a-check.html` shows, and what it cannot.

## Behaviors

- **Given** a project that uses the one set, **when** a plan asks for something no Check proves, **then** a new Check is written in the Area it belongs to, its row gets the label `plan <id> · <task id>`, and the history gets an `added` row
- **Given** an existing Check that already proves exactly what a plan asks for, **when** the plan is verified, **then** no new Check is written, the plan's label is added to the existing row, and the history gets a `reused` row
- **Given** a Check whose behavior the plan's What Changes From Before lists as changing, **when** the plan is verified, **then** the Check is edited in place to demand the new behavior, which makes it fail now, and the history gets a `changed` row naming the plan and the line
- **Given** a Check whose behavior the plan's What Changes From Before lists as no longer needed, **when** the plan is verified, **then** the Check and its row are deleted, and the history keeps every old row plus a `removed` row with the plan and the reason
- **Given** a Check the plan would change or make wrong, with no line in What Changes From Before, **when** the plan is verified, **then** the Check is left as it is, it is reported as a Missed Impact for the user to decide, and every other Check is still written
- **Given** a Check that is broken but still demands the same thing, **when** the plan is verified, **then** it is repaired without asking, demands exactly what it did, and the history gets a `repaired` row
- **Given** a test that no Coverage Map lists, **when** `/cross-verification` next runs, **then** the test is left unchanged, listed in the Area it tests with the label `by hand`, and that Area's history gets a `sorted in` row
- **Given** a Check a skill made without a plan, such as `/cross-mode`, **when** it is added to the layer, **then** its row gets the label `<skill> · <date>`, and its `added` row has the PR link in `Why` when there is one
- **Given** a Check labelled `run-only · plan <id>`, **when** its plan finishes, **then** the Check and its row are deleted, and its Area's history gets a `last result` row with the result
- **Given** a plan dropped after some of its work is in main, **when** the user chooses to keep that work, **then** its Checks stay with their labels, and each gets a `kept after drop` row
- **Given** a plan dropped after some of its work is in main, **when** the user chooses to take that work out, **then** each of its Checks for that work is deleted, with a `removed` row, in the same change that takes the work out
- **Given** a plan that is paused, **when** anyone looks at its Checks, **then** nothing is removed, nothing is asked, and no history row is added

## Rules

- Only a line of the plan's What Changes From Before can change or delete an old Check. A `final verification` item alone is not enough.
- A history row is added for every change, oldest first, and never edited, moved or removed.
- A repair demands exactly what the Check demanded before. A Check is never changed or deleted only because it fails, is slow or is inconvenient (`principle-never-weaken-a-check`).
- A Missed Impact never stops the other Checks being written. The plan is not finished until the user answers.
- Label forms: `plan <id>`, `plan <id> · <task id>`, `by hand`, `<skill> · <date>`, `run-only · plan <id>`. A Check may have several labels, separated by `; `.

## Not shown in the demo

- **Which projects this applies to.** Only one-set projects, the ones with `coverage/layer.md`. A project with `plan-<id>-coverage.md` files and no Layer File runs the old playbook, unchanged. A project with both stops, and the user is told it is half moved.
- **When "dropped" is asked.** `/cross-execute` reads the playbook's **When a plan is dropped** section when the user discards a plan that has Tasks in main, and asks keep or take out with a recommendation: keep, unless the user said the work is unwanted. Taking work out is not done by this plan. Checks of the plan's Tasks that are not in main are deleted on its branch and never reach main.
- **When "finished" happens.** `/cross-execute` reads **When a plan finishes** as it wraps up a plan, on the Plan Branch, before the plan's final PR into main, so run-only Checks never reach main.
- **A test added by hand** is found by comparing the Layer File's list command with every map. Its Area is the one whose Checks it tests most closely, or `whole-app`.
