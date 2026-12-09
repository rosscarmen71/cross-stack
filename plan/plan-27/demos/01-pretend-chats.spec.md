# Spec: Pretend chats with the three research skills

## Behaviors
- **Given** a request that needs more than one kind of research, **when** the user types `/cross-research` with it, **then** the first reply names each piece it will look up in one line, the research runs in the background, the user can keep chatting, and one report comes back with one section per piece.
- **Given** a request where it is unclear what the research is for, **when** a human types it, **then** exactly one question is asked before anything starts, with 2 to 4 answers to pick from. No other question is asked before starting.
- **Given** a request where the purpose is clear, **when** a human types it, **then** no question is asked before the research starts.
- **Given** another skill asks `/cross-research`, **when** something is unclear, **then** nothing is asked, the report ends with an `Assumptions` section of one line each, and it is returned as text.
- **Given** the user types `find-best-practice` with a question, **when** the report comes back, **then** it has, in this order: what it would follow and why, what is mostly agreed, each disagreement with its camps, and the official rules, kept apart from advice.
- **Given** a camp in a `find-best-practice` report, **then** it says how it works, why its followers do it, when it is good and when it is bad, what the other camp says, how common it is, how good its reasons are, and what to read first.
- **Given** the user's own plan or idea is in the request, **when** `find-best-practice` reports, **then** each part of the idea is commented on beside the question it belongs to, as one of: matches (with a link to someone who does it), change it, keep it, people disagree (and which camp it is closest to), or nobody covers it. The top says in one line what to change, if anything.
- **Given** the user says they are brainstorming, **when** `find-best-practice` reports, **then** it lists the directions people take, with why, and makes no pick.
- **Given** the user types a small skill with a request another skill fits better, **when** it reads the request, **then** it says so once before starting and offers the other skill. A yes switches to it. A no runs what was typed, and it is not offered again in that chat.
- **Given** the user types only `find-best-practice` or `research-options`, with no question, in a chat that has a topic, **then** it says in one line what it is looking up and starts. It asks only in a new chat, or when several things were being discussed.
- **Given** hardly anyone has written about the topic, **then** the report says so first, then where it looked, the closest thing (marked as similar, not the same), what it would try (marked as a guess), and what would change its mind.
- **Given** nearly everyone agrees, **then** the report says so first, gives one explanation with the same parts as a camp, and says where it looked for people who disagree. It never invents a second camp.
- **Given** the user types `research-options` with a choice, **then** the report shows 2 to 4 ways (never more than 5), each with how it works, who uses it, when it is good, what it costs and the best thing to read first, then the ways it left out with one line each, then one pick with why.
- **Given** knowing what others do could change the pick, **when** `research-options` runs, **then** it also looks up best practice, or reuses a best-practice report from the same chat or request.
- **Given** the user says "save it", **when** the report is ready, **then** it is saved as `research/<nn>-<slug>.md` in the project, `research/` is in the project's `.git/info/exclude`, and no tracked file such as `.gitignore` is changed.

## Rules
- Every claim in a report has at least one source showing its kind (`primary`, `practitioner` or `forum`) and its date. Old sources are marked.
- Every link in a report was opened by a fresh agent that did not write the claim, and says what the claim says.
- A guess or unsourced reasoning is always labelled as such.
- A camp always has a real reason. "Most people do it" or "it is better" alone is not one.
- "It matches" is never said about the user's idea without a link to someone who does it.
- No report relies only on a company selling the thing it recommends. A maker's guide to using its own tool still counts.
- `research-options` never keeps a near-copy of another way, or a way nobody shows working.
- The extra agent that looks for missed camps runs only when people could disagree about the topic, and runs on a different model from the Research Agent.
- A small skill's report is as thorough as `/cross-research`'s for the same piece.
- Nothing is saved unless the user asks. Saved research never reaches GitHub.
- No report has a word limit.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-research How do other recipe apps let people log in, and which way should mine use?` | No question. One report with a best-practice piece and an options piece. The options piece reuses the camps rather than looking them up again |
| `/cross-research passkeys` | One question: what the findings are for |
| `find-best-practice should my app use passkeys or passwords?` | One offer of `research-options` before starting |
| `research-options how do photo apps work, why are they slow, and which storage should I use?` | One offer of `/cross-research` before starting |
| `find-best-practice I'm brainstorming: what can recipe apps do to help people cook?` | Directions with reasons, and no pick |
| `research-options which way should my recipe app save photos? save it` | The report, then one line naming `research/01-…md` and saying git skips it on this computer only |

## Not shown in the demo
- Every source and fact in the demo is a made-up sample. Real reports cite pages that were really opened.
- The report is shown as text. How it is shown in the chat as key points, and the drawn page, belong to Plan: The research report page.
- How long a run takes, and the agents it starts in the background.
- What happens when a source's link is dead or says something else: the Finding is dropped, or loses confidence.
- The extra agent that looks for missed camps, and the agent that checks the links, are not visible to the user.
