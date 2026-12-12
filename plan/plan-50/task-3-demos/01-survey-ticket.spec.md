# Spec: Survey tickets on maps

## Behaviors
- **Given** a map, **when** the user says "make a survey ticket for how users want to log in", **then** a `Survey: How do users want to log in?` ticket with the label `cross-map:survey` is added, with no "waits for" either way. (Slide 10.)
- **Given** a map being charted, **when** Claude lists tickets, **then** it never makes a `Survey:` ticket.
- **Given** `/cross-map <map>` with no ticket named, **when** it chooses a ticket, **then** it skips `Survey:` tickets.
- **Given** the user names a `Survey:` ticket, **when** its chat runs, **then** it opens `/cross-survey`, and the ticket closes once the survey is saved.
- **Given** every other ticket on a map is closed, **when** a `Survey:` ticket is still open, **then** the map finishes, and its summary lists the Survey ticket as still open.

## Rules
- Nothing ever waits for a `Survey:` ticket, unless the user sets that by hand on GitHub.

## Examples
| Input | Expected output |
|-------|-----------------|
| `Survey: How do users want to log in?` naming `Grill: Should we add passkeys?` | The grill's options are the options to tick; no "blocked by" link |

## Not shown in the demo
- The exact wording of `playbooks/survey.md`, written in the build.
