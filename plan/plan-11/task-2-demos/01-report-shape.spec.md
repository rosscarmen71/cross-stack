# Spec: Which shape the standards report takes

## Behaviors
- **Given** a search that finds no established practice, **when** the report is written, **then** its Kind is `THIN EVIDENCE` or `EMERGING`, it says "No established practice", and it labels the closest practices as neighbours.
- **Given** a search where practitioners agree, **when** the report is written, **then** its Kind is `CONSENSUS`, it shows one school, and it lists what was searched for a competing camp.
- **Given** 2 or more camps and a question that names options or a choice, **when** the report is written, **then** its Level is `decision`, each option is backed by a camp, and the ending gives a condition for each camp.
- **Given** 2 or more camps and a question about how a kind of thing is built, **when** the report is written, **then** its Level is `in between` and it shows how each camp builds each typical part.
- **Given** 2 or more camps and any other question, **when** the report is written, **then** its Level is `field` and it maps the camps, what they agree on and a decision rule.

## Rules
- The level is set from the question's wording, before searching. Every report states it, including `CONSENSUS` and "No established practice" reports.
- Search order: list the candidate camps; search each one; search "A vs B" and "criticism of A"; then standards bodies and official vendor specs; then the dominant tools' docs.
- `#### Formal standards` is added to any shape when a formal or de facto standard exists.
- `#### Your plan vs. standard` is added to any shape when the part is marked `compare`. The Research Agent writes it, and the researcher never sees the plan.

## Examples
| Input | Expected output |
|-------|-----------------|
| "Debate or majority vote for checking research?" | Level decision, 2 camps |
| "What's standard for structuring a research-agent skill?" | Level in between, typical parts, 2 camps |
| "What's standard practice in AI agent evaluation?" | Level field, 3 camps |
| "HTTPS or plain HTTP?" | `CONSENSUS`, Level decision |

## Not shown in the demo
- The full layout of each shape. See the five sample reports in `plan/plan-11/demos/`.
