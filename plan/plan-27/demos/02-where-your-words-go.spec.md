# Spec: Where your words go

## Behaviors
- **Given** you type /cross-research, **when** it is unclear what the research is for, **then** it asks one question with 2 to 4 answers to pick from, and starts once you answer.
- **Given** you type /cross-research with a clear request, **when** it needs one kind of research, **then** it runs that kind, through find-best-practice or research-options when it is one of theirs, and gives one report.
- **Given** you type /cross-research with a clear request, **when** it needs several kinds of research, **then** it splits it into pieces, runs each one, and gives one report with no piece repeating another.
- **Given** you type find-best-practice, **when** you are brainstorming, **then** it lists the directions people take, with why, and makes no pick.
- **Given** you type find-best-practice, **when** you are not brainstorming, **then** the report opens with what it would follow and why, then what is agreed, the camps, and the official rules.
- **Given** you type find-best-practice, **when** the request is really a choice or needs several kinds of research, **then** it offers research-options or /cross-research once before starting: a yes switches, and a no runs what you typed with no second offer.
- **Given** you type research-options with one choice, **when** knowing what others do could change the pick, or it is unsure, **then** it also looks up best practice, or reuses a report you already have, before it picks.
- **Given** you type research-options with one choice, **when** what others do could not change the pick, **then** it shows 2 to 4 ways, the ones it left out with why, and one pick.
- **Given** you type research-options, **when** the request is not one choice, **then** it offers find-best-practice or /cross-research once before starting: a yes switches, and a no runs what you typed with no second offer.
- **Given** another skill needs research, **when** it asks, **then** it always goes through /cross-research, nothing is asked, the assumptions are stated one line each, and the report comes back as text.

## Rules
- A request that names no small skill, in plain words or from another skill, always goes to /cross-research. Only the user types find-best-practice or research-options directly.
- An offer of another research skill is made at most once per request, before the research starts. If it only becomes clear during the research, the report ends with the offer instead.
- When you typed the right skill, no other skill is offered.
- /cross-research never hands over two reports that repeat each other.
- research-options reuses a best-practice report from the same request or chat instead of looking it up again.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-research passkeys` | Path 1: one question about what the findings are for |
| `/cross-research which way should my recipe app save photos?` | Path 2: research-options runs, one report |
| `/cross-research How do recipe apps let people log in, and which way should mine use?` | Path 3: two pieces, one report |
| `find-best-practice I'm brainstorming: what can recipe apps do to help people cook?` | Path 4: directions, no pick |
| `find-best-practice how do apps usually let people log in?` | Path 5: report that opens with what it would follow |
| `find-best-practice should my app use passkeys or passwords?` | Path 6: one offer of research-options |
| `research-options which login should my recipe app use?` | Path 7: best practice looked up too, because what others do could change the pick |
| `research-options which image format should my thumbnails use?` (only file size matters) | Path 8: ways and a pick |
| `research-options how do photo apps work, why are they slow, and which storage should I use?` | Path 9: one offer of /cross-research |
| /cross-plan needs to know which way to save photos | Path 10: no question, assumptions stated, text returned |

## Not shown in the demo
- Typing only a skill's name, with no question, is shown in demo 1: it uses what the chat is about.
- How it tells a choice from best practice or brainstorming is the agent's judgment from the request's wording. The tree shows the result, not how it decides.
- A run in progress, and the agents it starts, are not shown.
