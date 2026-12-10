# Research reports

What `/cross-research` returns: the Research Agent's final message (Markdown in chat), made by following `skills/cross-research/source-rules.md` (every shared rule, once) and the playbooks in `skills/cross-research/playbooks/`, whose section layouts are in `playbooks/templates/`. A calling skill passes it on unchanged. A person gets the key points in chat and the whole message as a Report Page: `skills/cross-research/report-page/make-page.py <report.md>` fills the data block of `page.html` beside it.

## Sub-features

- Parts (`## Part <n> (<scope>): ...`), each opening with a `**TL;DR**` of 2-3 sentences and ending with `What this means for your decision` (narrow) or `Map of the field` (broad).
- Type sections `### <type>` / `### <type> (closest fit)` holding Findings `**F<n>** · <confidence>: <claim>`, a `_Why <confidence>: ..._` line and sources `- [title](url) · <kind> · <date>[ ⚠ stale]` or `- from brief: <fact>`.
- Camps shown with the camp block of `source-rules.md` (`**Camp <n>: <name>**`, its ```` ```drawing <kind> ```` block and its seven parts) when both sides could be right under different conditions. No section has a word limit.
- Notices `No reliable source found`, `⚖ Sources disagree`, `⚠ The brief lacked the facts needed`; the `Link Checker dropped <n> finding(s): <reasons>` line; `## Assumptions` last for an agent caller.

## How to get to it (user POV)

`/cross-research` in Claude Code with a request (and for agents, a `Caller:` line).

## Driving it

```
python3 -m test.cross_research.plan_5_research_run all ex3      # real headless run of example 3, then a fresh judge
python3 - <<'PY'
from test.helpers import research_report as rr
r = rr.Report(open("test/evidence/plan-5/plan/research-run/ex3/report.md").read())
print([(p.heading, p.tldr, [(s.heading, [f.number for f in s.findings]) for s in p.sections]) for p in r.parts])
open("/tmp/ex3.html", "w").write(rr.to_html(r.text, "ex3"))   # then screenshot with test/helpers/cdp.py
PY
```
The requests are in `test/fixtures/plan-5/requests.json`. A run uses `claude -p` as an agent caller with no Write, Edit or Bash, and copies the session's sub-agent transcripts (`~/.claude/projects/*/<session>/subagents/`) into the run folder, so the web queries and sub-agent calls can be read afterwards.

Report Page, from a hand-written report (no research run): `python3 -m pytest test/cross_research/test_plan_30_task_2_page.py` makes the 7 samples in `test/fixtures/plan-30/samples/` into pages, reads them back in headless Chrome and stores screenshots beside demo 01's under `test/evidence/plan-30/task-2/`.

## Gotchas

- The run uses the installed skill (`~/.claude/skills/cross-research`, a symlink): it refuses to start when the installed playbooks differ from the checkout's (for example when the playbooks were written in a worktree).
- A background Research Agent makes the headless session emit several `result` events; the report is the last one.
- Python 3.9 from python.org has no CA certificates, so links are checked with `curl`. Sites that block scripts answer 403; those are left to the judge, not failed.
- A run takes minutes and costs real model time: run it once per playbook change, not per Check.
