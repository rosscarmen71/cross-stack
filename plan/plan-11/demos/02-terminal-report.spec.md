# Spec: The report in the terminal

## Behaviors
- **Given** a `standards` report in chat, **when** the user reads it in a terminal, **then** it is plain Markdown: no HTML, and nothing that needs colour to be understood.
- **Given** a saved result, **when** the file is written, **then** it holds the same Markdown as the chat version.

## Rules
- The raw Markdown of the five reports is in `02-terminal-report.samples/`. Those files are what the report checker runs on.
- A part opens with `## Part <n> (<scope>): <title>` and `**TL;DR**`, then `### standards` (or `### standards (closest fit)`).
- Each camp opens with a line `**Camp A — <name>** · F<n> · <Camp Status> · <confidence>`. The single school of a `CONSENSUS` report, and a neighbouring practice, use their name without "Camp A —".
- After the camp's paragraph come `_Why <confidence>: <reason>_` and one line per source: `- [title](url) · <band> (<fine tag>) · <date>`, with `· vendor` before the date when a vendor writes about its own product, and `⚠ stale` after the date when the shared rule says so. A plain forum source may leave out the fine tag.
- The part's last line is the Camp Challenger line, unless a Link Checker line follows it.
- All rules of `01-sample-reports.spec.md` hold.

## Examples
| Input | Expected output |
|-------|-----------------|
| `3-decision-compare.md` | passes the report checker |
| The same file with one verdict removed, or "wrong" added to the Models paragraph | fails the report checker |
| `1-field.md` with Camp B's status changed to Dominant | fails the report checker |

## Not shown in the demo
- The demo imitates a terminal in a browser. Real terminals differ in width and colour.
