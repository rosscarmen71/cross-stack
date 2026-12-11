# Spec: An editor that keeps in step with its file

Shown in stories 5, 7 and 9 of `plan/plan-51/demos/01-edit-saved-survey.html`.

## Behaviors
- **Given** a survey open in a tab served by the survey server, **when** its file is changed outside the tab, **then** within 2 seconds the tab shows the new content and "Updated: this survey was changed outside this tab.".
- **Given** you typed in Q1 and, within the same second, Claude added Q4 to the file, **when** the tab's save reaches the server, **then** the save is refused as out of date, the tab loads the file with Q4, puts your Q1 text back, saves, and the file has both.
- **Given** two tabs on one survey, **when** you type in one, **then** the other shows it within 2 seconds.
- **Given** the block's first line is `// Sent: 2026-12-04`, **when** the survey opens, **then** "Sent on 2026-12-04. Changes here change the copy you sent." is on top, and edits save.
- **Given** a tab open, **when** its file is deleted or renamed, **then** "This survey's file is gone. Changes here aren't saved." is on top and nothing is written.
- **Given** a tab open, **when** the server is not running, **then** "Not saved: the survey tool stopped. Run edit-survey <name> to go on." is on top and the bar shows "Not saved"; once the server answers again, saving goes on.
- **Given** a survey opened from disk, **when** it loads, **then** "Changes here aren't saved. To edit it, run edit-survey <name>." is on top.

## Rules
- A save never overwrites a file that changed since the tab last loaded it.
- The server still writes only `*.html` directly in a `survey/` folder, on 127.0.0.1, with the token.

## Examples
| Input | Expected output |
|-------|-----------------|
| Claude adds Q4 while tab open | Tab shows Q4 + "Updated" within 2 s |
| Type Q1 and Claude adds Q4 in the same second | File has your Q1 and Q4 |
| Both edit Q1 in the same second | The later edit of Q1 wins |

## Not shown in the demo
- The version hash, the once-a-second asking, and refused saves: drawn as instant in the demo.
