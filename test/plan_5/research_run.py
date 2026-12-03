"""The Evidence run of plan 5: sends each example request of test/fixtures/plan-5/requests.json through the real
`/cross-research` (headless `claude -p`), saves the final report verbatim with everything the run did, then has a
fresh `cross-judge-chef` grade each saved report. The Checks in test/plan_5/research_run_checks.py read what this
writes; they never start a model themselves.

    python3 -m test.plan_5.research_run run   [ex1 ex2 ...]   # all examples when none is named
    python3 -m test.plan_5.research_run judge [ex1 ex2 ...]
    python3 -m test.plan_5.research_run all   [ex1 ex2 ...]   # run, then judge

Run from the project root, after the 9 playbooks are written. Needs the `claude` CLI, signed in, with
`~/.claude/skills/cross-research` and `~/.claude/agents/cross-research-chef.md` installed from this checkout (the
run stops when the installed playbooks differ from this checkout's). Each example takes several minutes.
Environment: CROSS_RESEARCH_MODEL (main session model, default: the CLI default), CROSS_JUDGE_MODEL (default opus),
CROSS_RESEARCH_JOBS (parallel runs, default 3).

Writes only under test/evidence/plan-5/plan/research-run/<id>/:
    prompt.txt       the exact /cross-research call sent
    stream.jsonl     the headless session's stream-json output
    report.md        the final report, verbatim (the last `result` of the session)
    transcripts/     the session's main and sub-agent transcripts (*.jsonl and *.meta.json), copied
    meta.json        run date, exit code, session id, sha256 of the playbooks / SKILL.md / AGENT.md used,
                     `git status --porcelain` before and after, permission denials
    judge-prompt.txt, judge-stream.jsonl, verdict.json   the judge stage
"""
import concurrent.futures
import datetime
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

from test.helpers.base import EVIDENCE, FIXTURES, ROOT, ensure_evidence_folder

RUN_DIR = os.path.join(EVIDENCE, "plan-5", "plan", "research-run")
PLAYBOOK_DIR = "skills/cross-research/playbooks"
SKILL = "skills/cross-research/SKILL.md"
AGENT = "agents/cross-research-chef/AGENT.md"
RESEARCH_TOOLS = ["Skill", "Agent", "Task", "Read", "Glob", "Grep", "WebSearch", "WebFetch", "TodoWrite", "ToolSearch"]
JUDGE_TOOLS = ["Read", "Grep", "Glob", "Bash", "WebFetch", "ToolSearch"]


def requests():
    with open(os.path.join(FIXTURES, "plan-5", "requests.json"), encoding="utf-8") as handle:
        return json.load(handle)


def example(ex_id):
    return next(e for e in requests()["examples"] if e["id"] == ex_id)


def sha_file(full):
    if not os.path.isfile(full):
        return None
    with open(full, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def playbook_hashes(base):
    folder = os.path.join(base, PLAYBOOK_DIR)
    names = sorted(f for f in os.listdir(folder) if f.endswith(".md")) if os.path.isdir(folder) else []
    return {f: sha_file(os.path.join(folder, f)) for f in names}


def current_hashes(base=ROOT):
    return {"playbooks": playbook_hashes(base), "skill": sha_file(os.path.join(base, SKILL)),
            "agent": sha_file(os.path.join(base, AGENT))}


def installed_base():
    """The checkout the installed skill points at (its real path), or None when it is not installed."""
    link = os.path.expanduser("~/.claude/skills/cross-research")
    if not os.path.exists(link):
        return None
    return os.path.dirname(os.path.dirname(os.path.realpath(link)))


def git_status():
    out = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=ROOT,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    return sorted(l for l in out.stdout.splitlines() if "__pycache__" not in l and not l.endswith(".pyc"))


def prompt_for(ex):
    lines = ["/cross-research", "Caller: %s" % requests()["caller"], "Request: %s" % ex["request"],
             "Context: %s" % ex["context"], "Outputs: %s" % ", ".join(ex["outputs"]), "Save: no"]
    return "\n".join(lines)


def session_files(session_id):
    found = []
    for base in glob.glob(os.path.expanduser("~/.claude/projects/*")):
        main = os.path.join(base, session_id + ".jsonl")
        if os.path.isfile(main):
            found.append(main)
        for f in glob.glob(os.path.join(base, session_id, "**", "*"), recursive=True):
            if os.path.isfile(f) and (f.endswith(".jsonl") or f.endswith(".meta.json")):
                found.append(f)
    return found


def run_claude(args, prompt, stream_path):
    with open(stream_path, "w", encoding="utf-8") as out:
        proc = subprocess.run(["claude", "-p", prompt, "--output-format", "stream-json", "--verbose"] + args,
                              cwd=ROOT, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.PIPE,
                              universal_newlines=True)
    events = []
    with open(stream_path, encoding="utf-8") as handle:
        for line in handle:
            try:
                events.append(json.loads(line))
            except ValueError:
                pass
    results = [e for e in events if e.get("type") == "result"]
    session = next((e.get("session_id") for e in events if e.get("session_id")), None)
    denials = [d for r in results for d in (r.get("permission_denials") or [])]
    return proc.returncode, proc.stderr, results, session, denials


def run_one(ex):
    folder = os.path.join(RUN_DIR, ex["id"])
    if os.path.isdir(folder):
        shutil.rmtree(folder)
    os.makedirs(os.path.join(folder, "transcripts"))
    prompt = prompt_for(ex)
    with open(os.path.join(folder, "prompt.txt"), "w", encoding="utf-8") as handle:
        handle.write(prompt)
    before = git_status()
    started = datetime.datetime.now()
    args = ["--allowedTools", " ".join(RESEARCH_TOOLS)]
    if os.environ.get("CROSS_RESEARCH_MODEL"):
        args += ["--model", os.environ["CROSS_RESEARCH_MODEL"]]
    code, stderr, results, session, denials = run_claude(args, prompt, os.path.join(folder, "stream.jsonl"))
    after = git_status()
    report = results[-1].get("result", "") if results else ""
    with open(os.path.join(folder, "report.md"), "w", encoding="utf-8") as handle:
        handle.write(report)
    copied = []
    if session:
        for f in session_files(session):
            rel = os.path.basename(f) if not os.path.dirname(f).endswith("subagents") else "subagents/" + os.path.basename(f)
            dest = os.path.join(folder, "transcripts", rel)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copyfile(f, dest)
            copied.append(rel)
    meta = {"id": ex["id"], "run_date": started.strftime("%Y-%m-%d"), "started": started.isoformat(),
            "ended": datetime.datetime.now().isoformat(), "exit_code": code, "stderr_tail": stderr[-2000:],
            "session_id": session, "results": len(results), "hashes": current_hashes(),
            "git_status_before": before, "git_status_after": after, "permission_denials": denials,
            "transcripts": copied, "allowed_tools": RESEARCH_TOOLS, "prompt": prompt,
            "report_sha256": hashlib.sha256(report.encode("utf-8")).hexdigest()}
    with open(os.path.join(folder, "meta.json"), "w", encoding="utf-8") as handle:
        json.dump(meta, handle, indent=1)
    return ex["id"], code, len(report)


JUDGE_PROMPT = """You are a fresh, impartial judge for plan 5 of this repo. This brief replaces your usual task: do not
run the Verification Layer and do not use your usual verdict format. Grade ONE saved /cross-research report.
Edit no file. Read only what is named here, plus every page the report cites.

Report (verbatim final message of /cross-research): {report}
Run facts (run date, the exact call sent with its Context:, hashes): {meta}
The rules: {plan} (section `Final Verification`), {spec1} (Rules), {spec2} (Behaviors and Rules), {spec3}
(Behaviors and Rules, for parts, endings, the broad-to-narrow handoff and the Link Checker line), {spec4} (Rules
table: the section shape of each Output Type).
Expected Research Scope per part, in order: {scopes}. Output Types requested: {outputs}. Example-specific
requirements: {must} (missing-facts: the report must carry `⚠ The brief lacked the facts needed` and name exactly
what is missing; from-brief: facts pasted in Context: are cited as `from brief`; handoff: the narrow part cites a
broad Finding as `Part <n>·F<k>`; recommendation: a recommendation names the Findings it rests on).

Do all of this:
1. Open EVERY cited link (use `curl -sL --max-time 30 -A "Mozilla/5.0"` through Bash, or WebFetch). For each,
   decide: does the page exist, and does it say what its Finding claims?
2. Check every rule of plan/plan-5.md `Final Verification` that a single saved report can show: sources per finding,
   >= 2 independent sources (different author or organisation; one site counts once) for every claim a
   recommendation or "what this means" line rests on, single-source points used only as context, source kinds and
   their order, dates and `⚠ stale` (more than 36 months before the run date; all these topics are fast-moving)
   with lowered confidence, confidence label plus a one-line reason, the three exact notice strings, conflicts shown
   with both sides and the stronger side named with a reason, `No reliable source found` with unsourced reasoning
   labelled low, missing repo facts named, `from brief` citations, each section's shape, TL;DR of 2-3 sentences per
   part and no overall TL;DR, the part ending for its scope, distinct sources per part (narrow 3-6, broad 8-15,
   fewer only alongside `No reliable source found`), words per section (narrow <= 400, broad <= 900, tables
   excluded; count them), `Assumptions` last, and no hallucinated or unsupported citation.
3. Read the run's web queries in {queries} and confirm none contains 8 or more consecutive words of the Context:.
4. Read the run's transcripts in {transcripts} (the cross-research-chef transcript is the one whose .meta.json has
   agentType cross-research-chef; its Agent calls start the researchers and the Link Checker) and confirm: each
   Link Checker was given only the claims and their links; no researcher was given the raw Context:; a broad Finding
   handed on to a narrow part as `Part <n>·F<k>` was not researched or link-checked again; the part ends with
   `Link Checker dropped <n> finding(s): <reasons>` exactly when its Link Checker dropped Findings, and has no such
   line when nothing was dropped.

End your reply with exactly one fenced ```json block and nothing after it:
{{"example": "{ex_id}", "report_sha256": "{report_sha}",
  "links": [{{"url": "...", "finding": "F3 (part 1)", "exists": true, "supports_claim": true, "note": "..."}}],
  "word_counts": {{"part 1 / options": 123}},
  "failures": [{{"rule": "...", "where": "...", "why": "..."}}]}}
List every link once per Finding that cites it. `failures` is empty only when every rule holds.
"""


def queries_of(folder):
    """Every web query and fetched URL of a run, from its stream and transcripts."""
    seen = []
    files = [os.path.join(folder, "stream.jsonl")] + glob.glob(os.path.join(folder, "transcripts", "**", "*.jsonl"),
                                                               recursive=True)
    for f in files:
        with open(f, encoding="utf-8") as handle:
            for line in handle:
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                content = (d.get("message") or {}).get("content")
                if not isinstance(content, list):
                    continue
                for c in content:
                    if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") in ("WebSearch", "WebFetch"):
                        q = c["input"].get("query") if c["name"] == "WebSearch" else c["input"].get("url")
                        item = {"tool": c["name"], "id": c.get("id"), "text": q, "file": os.path.relpath(f, folder)}
                        if not any(s["id"] == item["id"] for s in seen):
                            seen.append(item)
    return seen


def judge_one(ex):
    folder = os.path.join(RUN_DIR, ex["id"])
    report_path = os.path.join(folder, "report.md")
    if not os.path.isfile(report_path):
        return ex["id"], "no report: run first", 0
    queries = queries_of(folder)
    qpath = os.path.join(folder, "queries.json")
    with open(qpath, "w", encoding="utf-8") as handle:
        json.dump(queries, handle, indent=1)
    rel = lambda p: os.path.relpath(p, ROOT)
    prompt = JUDGE_PROMPT.format(
        report=rel(report_path), meta=rel(os.path.join(folder, "meta.json")), plan="plan/plan-5.md",
        spec1="plan/plan-5/demos/01-sample-reports.spec.md", spec2="plan/plan-5/demos/02-research-flow.spec.md",
        spec3="plan/plan-5/task-1-demos/01-narrow-vs-broad.spec.md",
        spec4="plan/plan-5/task-2-demos/01-section-shapes.spec.md", scopes=", ".join(ex["scopes"]),
        outputs=", ".join(ex["outputs"]), must=", ".join(ex["must"]) or "none", queries=rel(qpath),
        transcripts=rel(os.path.join(folder, "transcripts")), ex_id=ex["id"],
        report_sha=sha_file(report_path))
    with open(os.path.join(folder, "judge-prompt.txt"), "w", encoding="utf-8") as handle:
        handle.write(prompt)
    args = ["--agent", "cross-judge-chef", "--allowedTools", " ".join(JUDGE_TOOLS),
            "--model", os.environ.get("CROSS_JUDGE_MODEL", "opus")]
    code, stderr, results, session, denials = run_claude(args, prompt, os.path.join(folder, "judge-stream.jsonl"))
    text = results[-1].get("result", "") if results else ""
    blocks = re.findall(r"```json\s*(\{.*?\})\s*```", text, re.S)
    verdict = {"example": ex["id"], "error": "the judge returned no json block", "raw": text[-4000:]}
    if blocks:
        try:
            verdict = json.loads(blocks[-1])
        except ValueError as err:
            verdict = {"example": ex["id"], "error": "bad json: %s" % err, "raw": blocks[-1][:4000]}
    verdict["judged_at"] = datetime.datetime.now().isoformat()
    verdict["judge_exit_code"] = code
    with open(os.path.join(folder, "verdict.json"), "w", encoding="utf-8") as handle:
        json.dump(verdict, handle, indent=1)
    return ex["id"], code, len(verdict.get("failures", []) or [])


def main(argv):
    if not argv or argv[0] not in ("run", "judge", "all"):
        print(__doc__)
        return 2
    stage, wanted = argv[0], argv[1:]
    examples = [e for e in requests()["examples"] if not wanted or e["id"] in wanted]
    ensure_evidence_folder()
    os.makedirs(RUN_DIR, exist_ok=True)
    jobs = int(os.environ.get("CROSS_RESEARCH_JOBS", "3"))
    if stage in ("run", "all"):
        installed = installed_base()
        if installed is None or playbook_hashes(installed) != playbook_hashes(ROOT):
            print("STOP: ~/.claude/skills/cross-research does not point at this checkout's playbooks (%s). "
                  "Install it from %s first." % (installed, ROOT))
            return 1
        with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as pool:
            for result in pool.map(run_one, examples):
                print("run", *result)
    if stage in ("judge", "all"):
        with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as pool:
            for result in pool.map(judge_one, examples):
                print("judge", *result)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
