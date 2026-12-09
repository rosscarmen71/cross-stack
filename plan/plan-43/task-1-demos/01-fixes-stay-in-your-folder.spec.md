# Spec: /maintain-verification-skill leaves its fixes in your folder

The full text behind `01-fixes-stay-in-your-folder.html`, for Task 43.1. Settled by the map: `maintain-verification-skill` is not a cross skill, so it never pushes or makes a PR, and its changes stay in the user's folder ([Grill: Which skills make a PR without a plan?](https://github.com/rosscarmen71/cross-stack/issues/70), ADR 0042).

## Behaviors

- **Given** a run whose outcome is `changed`, **when** it ends, **then** every proven correction is in the user's folder, uncommitted, and the report lists each changed file with the corrected instruction before and after.
- **Given** any run, **when** it ends, **then** no branch was made, nothing was committed, pushed or merged, and no PR was opened (`git status`, `git branch` and `git log` show only the corrections as uncommitted changes, and `gh pr list` is unchanged).
- **Given** a run whose outcome is `clean` or `blocked`, **when** it ends, **then** nothing in the project changed, and the report says the outcome and the coverage, as today.
- **Given** a product gap found during the run, **when** it ends, **then** it is listed in the report for the user and changes nothing, as today.

## Rules

1. Only these lines of `skills/maintain-verification-skill/SKILL.md` change, each as little as possible:
   - the `description` in the frontmatter: "at most one PR of proven corrections" becomes "proven corrections left in your folder";
   - the outcome `changed`: "one PR ships proven doc, harness, or map corrections" becomes "proven doc, harness, or map corrections are left in your folder, uncommitted";
   - the outcome `clean`: "No branch, no PR." becomes "Nothing changes.";
   - step 5's "keep it out of this PR" becomes "keep it out of the corrections";
   - step 6, "Ship or stop", becomes "Hand over or stop": for `changed`, re-read every changed file first, leave the corrections uncommitted in the user's folder, and list each file with the corrected instruction before and after; never make a branch, commit, push or PR. For `clean` or `blocked`, as today.
2. Every other line of the file stays word for word.
3. `docs/skill-catalogue.md`'s sentence "No skill in this table pushes, opens a PR or merges, except `maintain-verification-skill`, which can open one PR of corrections." becomes "No skill in this table pushes, opens a PR or merges."
4. The report does not offer to make a PR. If the user wants one, it is their choice which skill makes it.

## Examples

| Situation | Expected result |
|---|---|
| `recipe-box`'s verify skill says "Save" and the app says "Save recipe"; it also says photos up to 2 MB where the app takes 5 MB | Two files changed in `.claude/skills/verify-recipe-box/features/`, uncommitted; the report shows both before and after, as in the demo |
| A run where every feature matches the app | Outcome `clean`, nothing changed, nothing committed |
| The app's sharing page shows an error for private recipes | Listed in the report as a product gap; no file changes for it |

## Not shown in the demo

- The live pass and source wave are unchanged and not drawn.
- The project and its corrections are made up.
