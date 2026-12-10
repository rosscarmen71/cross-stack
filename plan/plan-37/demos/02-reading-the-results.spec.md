# Spec: Reading the results before you approve a build

## Behaviors
- **Given** a skill with at least one new Saved Result since the user's last yes, **when** a Task's verification or the final verification has judged it, **then** the verdict names the skill under `Needs your eye` with the path of its Results Page, and the Execution Agent shows that path to the user.
- **Given** the Results Page of a skill, **when** the user opens it, **then** it shows one tab per request (Normal, Hard, Hold back), each with a coloured dot for `pass`, `fail` or `needs your eye`, and a summary of how many pass, fail and need the user's eye.
- **Given** one request's tab, **when** it is shown, **then** the left side shows the request word for word, every turn of the conversation (the skill's and the Stand-in User's) in order, and the files the run changed (or "No files changed"), and the right side shows every Quality List line with where in the plan it comes from, Judge 1's answer, Judge 2's answer and what it counts as.
- **Given** a line a script settled, **when** it is shown, **then** both judge columns read `script`, and its proof says what the script found.
- **Given** a line the judges answered, **when** the user clicks it, **then** both judges' answers and proofs are shown side by side, and the quotes are highlighted in the conversation.
- **Given** a line that is `needs your eye`, **when** it is opened, **then** it says why: the two proofs both hold up, or a judge could not tell.
- **Given** the Results Page, **when** it is shown, **then** its footer says how to answer in the chat (`agree`, or the request and line the user disagrees with), how many runs were new and reused, how many judge answers there are, and when it was made.
- **Given** the user answers `agree`, **when** the Execution Agent records it, **then** every new result of that skill counts as read and every line the judges settled stands.
- **Given** a `needs your eye` line, **when** the user answers, **then** the user says `pass` or `fail` for that line; `agree` alone does not settle it, and the Execution Agent asks once more for that line only.
- **Given** the user disagrees with a line, **when** the Execution Agent acts on it, **then** the Quality List line is corrected first from the user's words, the same 3 Saved Results are judged again with no new run, and the skill is fixed only if a request then fails.

## Rules
- The Results Page is one self-contained HTML file made from the Saved Results and verdicts alone, with no network request, so it opens on any computer.
- It is made fresh every time it is asked for, and is kept in the Evidence folder, never committed.
- It never hides or folds a turn of the conversation.
- The judges' models are named on the page, but the judges themselves never knew which model made the result.
- The plan is not `done` while a skill has new results the user has not said yes to. The work that does not depend on it carries on.
- Reused results that the user already said yes to are marked "reused" and need no new yes.

## Examples
| Input | Expected output |
|-------|-----------------|
| 3 new results: 2 pass, 1 with a disagreement both proofs support | summary "2 pass · 1 needs your eye · 3 new since your last yes" |
| 3 reused results the user said yes to before | the skill is not listed under `Needs your eye` |
| The user says "agree" | `plan/plan-<id>/verdicts/needs-human.md` records the yes with the commit and the fingerprints of the 3 results |
| The user says "the hard one, line 1: it never asked what 'more professional' means" | line 1 of the Quality List is reworded from those words, the 3 results are judged again, and the hard request now fails line 1 |

## Not shown in the demo
- The results, quotes and plan numbers in the demo are made up.
- How the page is made (`skill-runs page`) and where it is saved: see Task 37.2.
- How the user's answer is recorded and acted on by `/cross-execute`: see Task 37.3.
- Long conversations scroll in the left panel; the demo's conversations are short.
