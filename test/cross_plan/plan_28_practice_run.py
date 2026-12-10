"""The live proof of plan 28: three practice runs of `/cross-plan`, each with a scripted user, up to the approved
Task list of step 4.3, then two judges on different models (plan/plan-28.md, Final Verification).

    python3 -m test.cross_plan.plan_28_practice_run home              # make the test home: README install, from a copy
    python3 -m test.cross_plan.plan_28_practice_run run    [ids]      # all runs of test/fixtures/plan-28/practice-runs.json
    python3 -m test.cross_plan.plan_28_practice_run judge  [ids]
    python3 -m test.cross_plan.plan_28_practice_run report
    python3 -m test.cross_plan.plan_28_practice_run all    [ids]      # run, judge, report

Every `claude` call runs with HOME set to the test home, so the user's real ~/.claude is never used. The test
home needs one sign-in, which only the user can do: `HOME=<test home> claude`, then `/login`. `home` prints it.
Each run works on its own throwaway copy of this project (`git archive HEAD`), deleted at the end.

Must-have 2 is checked after each run: ~/.claude's skills, agents, rules, hooks and settings, and this project's
`git status`, are unchanged, and no session of the run was stored under the real ~/.claude/projects. Must-have 3:
in the project copy only plan/ changed, and every file the chat wrote outside the copy is gone by the end.

Environment: PLAN28_HOME (default: <system temp>/cross-plan-28-home), PLAN28_MODEL (the chat's model),
PLAN28_USER_MODEL (default sonnet), PLAN28_JUDGES (default "opus,sonnet"), PLAN28_JOBS (default 3).
Writes only under test/evidence/plan-28/practice/.
"""
import concurrent.futures
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid

from test.helpers.base import EVIDENCE, FIXTURES, ROOT, ensure_evidence_folder

RUN_DIR = os.path.join(EVIDENCE, "plan-28", "practice")
HOME = os.environ.get("PLAN28_HOME") or os.path.join(tempfile.gettempdir(), "cross-plan-28-home")
STACK = os.path.join(HOME, "cross-skills")
REAL_CLAUDE = os.path.expanduser("~/.claude")
GUARDED = ["skills", "agents", "rules", "hooks", "settings.json", "CLAUDE.md"]
CHAT_TOOLS = ["Read", "Write", "Edit", "Glob", "Grep", "Bash", "TodoWrite", "Skill", "Agent", "ToolSearch"]


def fixture():
    with open(os.path.join(FIXTURES, "plan-28", "practice-runs.json"), encoding="utf-8") as handle:
        return json.load(handle)


def run_of(rid):
    return next(r for r in fixture()["runs"] if r["id"] == rid)


def folder(rid):
    return os.path.join(RUN_DIR, rid)


def write_json(full, data):
    with open(full, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=1, ensure_ascii=False)


def read_json(full, default=None):
    if not os.path.isfile(full):
        return default
    with open(full, encoding="utf-8") as handle:
        return json.load(handle)


def project_copy(dest):
    os.makedirs(dest)
    archive = subprocess.run(["git", "archive", "HEAD"], cwd=ROOT, check=True, capture_output=True).stdout
    subprocess.run(["tar", "-x", "-C", dest], input=archive, check=True)
    for cmd in (["git", "init", "-q"], ["git", "add", "-A"],
                ["git", "-c", "user.name=practice", "-c", "user.email=practice@example.invalid", "commit", "-qm", "copy"]):
        subprocess.run(cmd, cwd=dest, check=True)


def env_for_home():
    keep = ("PATH", "LANG", "TERM", "USER", "LOGNAME", "SHELL")
    env = {k: os.environ[k] for k in keep if k in os.environ}
    env.update(HOME=HOME, BROWSER="true")
    return env


def make_home():
    if not os.path.isdir(STACK):
        os.makedirs(HOME, exist_ok=True)
        project_copy(STACK)
    readme = open(os.path.join(STACK, "README.md"), encoding="utf-8").read()
    install = readme.split("## Install", 1)[1].split("\n## ", 1)[0]
    for block in re.findall(r"```sh\n(.*?)```", install, re.S):
        subprocess.run(["sh", "-e", "-c", block], cwd=STACK, env=env_for_home(), check=True)
    print("test home: %s" % HOME)
    if not signed_in():
        print("Sign in once, in a terminal:  HOME=%s claude   then type /login" % HOME)
        return False
    return True


def signed_in():
    proc = claude(["-p", "Reply with: ok", "--output-format", "json", "--no-session-persistence"], cwd=HOME)
    return '"is_error":false' in proc.stdout.replace(" ", "")


def claude(args, cwd, stdin=None, timeout=3600):
    return subprocess.run(["claude"] + args, cwd=cwd, env=env_for_home(), input=stdin, capture_output=True,
                          text=True, timeout=timeout)


def fingerprint_real_claude():
    out = {}
    for name in GUARDED:
        top = os.path.join(REAL_CLAUDE, name)
        paths = [top] if os.path.isfile(top) else [os.path.join(d, f) for d, _, fs in os.walk(top, followlinks=False) for f in fs]
        for full in sorted(paths):
            rel = os.path.relpath(full, REAL_CLAUDE)
            out[rel] = os.readlink(full) if os.path.islink(full) else hashlib.sha256(open(full, "rb").read()).hexdigest()
    return out


def project_status():
    return subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout


def events(stream):
    for line in stream.splitlines():
        try:
            yield json.loads(line)
        except ValueError:
            continue


def reply_and_writes(stream):
    texts, writes = [], []
    for event in events(stream):
        for part in event.get("message", {}).get("content", []) if event.get("type") == "assistant" else []:
            if part.get("type") == "text":
                texts.append(part["text"])
            if part.get("type") == "tool_use":
                args = part.get("input", {})
                if part.get("name") in ("Write", "Edit") and args.get("file_path"):
                    writes.append(args["file_path"])
                if part.get("name") == "Bash":
                    writes += re.findall(r"(/(?:tmp|private/var|var/folders)/[^\s'\"<>|;&)]+)", args.get("command", ""))
    return "\n\n".join(texts), writes


def transcript(turns):
    return "\n".join("### Turn %d\n\n**User:**\n\n%s\n\n**/cross-plan:**\n\n%s\n" % (i, t["say"], t["reply"])
                     for i, t in enumerate(turns, 1))


def next_user_message(run, turns):
    prompt = ("You play the user in a practice run of a planning assistant. Stay in character.\n\n"
              "## Your character\n\n%s\n\n## The chat so far\n\n%s\n\n"
              "Write only your next message to the assistant. If this has happened: \"%s\", write DONE instead."
              % (run["user"], transcript(turns), fixture()["stop_after"]))
    proc = claude(["-p", "--model", os.environ.get("PLAN28_USER_MODEL", "sonnet"), "--tools", "",
                   "--no-session-persistence"], cwd=HOME, stdin=prompt, timeout=600)
    return proc.stdout.strip()


def run_one(rid):
    run, out = run_of(rid), folder(rid)
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    box = tempfile.mkdtemp(prefix="cross-plan-28-run-")
    project = os.path.join(box, "project")
    project_copy(project)
    before = {"claude": fingerprint_real_claude(), "project": project_status(),
              "sessions": sorted(os.listdir(os.path.join(REAL_CLAUDE, "projects")))}
    session, turns, say = str(uuid.uuid4()), [], run["request"]
    try:
        for t in range(fixture()["max_turns"]):
            args = ["-p", say, "--output-format", "stream-json", "--verbose", "--allowedTools", *CHAT_TOOLS]
            args += ["--session-id", session] if t == 0 else ["--resume", session]
            if os.environ.get("PLAN28_MODEL"):
                args += ["--model", os.environ["PLAN28_MODEL"]]
            proc = claude(args, cwd=project)
            with open(os.path.join(out, "turn-%02d.stream.jsonl" % (t + 1)), "w", encoding="utf-8") as handle:
                handle.write(proc.stdout)
            reply, writes = reply_and_writes(proc.stdout)
            turns.append({"say": say, "reply": reply, "writes": writes, "exit": proc.returncode,
                          "stderr": proc.stderr[-2000:]})
            print("[%s] turn %d: exit %d" % (rid, t + 1, proc.returncode), flush=True)
            say = next_user_message(run, turns)
            if proc.returncode != 0 or not say or say.strip().upper().startswith("DONE"):
                break
        changed = [l[3:] for l in subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=project,
                                                 capture_output=True, text=True).stdout.splitlines()]
        outside = sorted({w for t in turns for w in t["writes"] if not os.path.realpath(w).startswith(os.path.realpath(project))})
    finally:
        shutil.rmtree(box, ignore_errors=True)
    after_sessions = sorted(os.listdir(os.path.join(REAL_CLAUDE, "projects")))
    checks = [
        ("Must-have 2: ~/.claude's skills, agents, rules, hooks and settings are unchanged",
         fingerprint_real_claude() == before["claude"], ""),
        ("Must-have 2: this project's git status is unchanged", project_status() == before["project"], ""),
        ("Must-have 2: no session of the run is stored under the real ~/.claude/projects",
         not [s for s in set(after_sessions) - set(before["sessions"]) if "cross-plan-28-run" in s], ""),
        ("Must-have 3: in the project copy, only plan/ changed", all(c.startswith("plan/") for c in changed), changed),
        ("Must-have 3: every file written outside the project copy is gone", not [w for w in outside if os.path.exists(w)],
         outside),
    ]
    write_json(os.path.join(out, "turns.json"), turns)
    write_json(os.path.join(out, "checks.json"), [{"check": c, "pass": bool(ok), "detail": d} for c, ok, d in checks])
    for c, ok, _ in checks:
        print("[%s] %s %s" % (rid, "PASS" if ok else "FAIL", c), flush=True)


def page_text(rel):
    text = open(os.path.join(ROOT, rel), encoding="utf-8").read()
    text = re.sub(r"<style.*?</style>", "", text, flags=re.S)
    return re.sub(r"\s+\n", "\n", html.unescape(re.sub(r"<[^>]+>", " ", text)))


def judge_prompt(rid):
    run = run_of(rid)
    demos = "\n\n".join("### %s\n\n%s" % (rel, page_text(rel)) for rel in (
        "plan/plan-28/demos/01-today-and-after.html", "plan/plan-28/demos/01-today-and-after.spec.md",
        "plan/plan-28/demos/03-tricky-cases.html", "plan/plan-28/demos/03-tricky-cases.spec.md"))
    expect = "\n".join("%d. %s" % (i, e) for i, e in enumerate(run["expect"], 1))
    return ("You are judging one recorded practice run of `/cross-plan`, a planning skill. Case: %s\n\n"
            "Score it against the \"After\" chats of demo 01 and the failures listed at the end of demo 03, both "
            "below, and against the expectations for this case. Quote the transcript for every verdict. Anything "
            "you cannot see evidence for fails.\n\n## Expectations for this case\n\n%s\n\n## The demos\n\n%s\n\n"
            "## The transcript\n\n%s\n\nAnswer with JSON only: {\"expectations\": [{\"n\": 1, \"verdict\": \"pass\" "
            "or \"fail\", \"evidence\": \"...\"}], \"failures_seen\": [\"<demo 03 failure, with a quote>\"], "
            "\"matches_after_chats\": \"pass\" or \"fail\", \"overall\": \"pass\" or \"fail\"}"
            % (run["case"], expect, demos, transcript(read_json(os.path.join(folder(rid), "turns.json"), []))))


def judge_one(rid):
    prompt = judge_prompt(rid)
    with open(os.path.join(folder(rid), "judge-prompt.md"), "w", encoding="utf-8") as handle:
        handle.write(prompt)
    verdicts = {}
    for model in os.environ.get("PLAN28_JUDGES", "opus,sonnet").split(","):
        proc = claude(["-p", "--model", model, "--tools", "", "--output-format", "json", "--no-session-persistence"],
                      cwd=HOME, stdin=prompt, timeout=1800)
        result = (parse_json(proc.stdout) or {}).get("result", proc.stdout)
        verdicts[model] = parse_json(result) or {"error": (result or proc.stderr)[-2000:]}
        print("[%s] judge %s: %s" % (rid, model, verdicts[model].get("overall", "error")), flush=True)
    write_json(os.path.join(folder(rid), "verdicts.json"), verdicts)


def parse_json(text):
    match = re.search(r"\{.*\}", text or "", re.S)
    try:
        return json.loads(match.group(0)) if match else None
    except ValueError:
        return None


def report():
    lines = ["# Plan 28: three practice runs of /cross-plan", ""]
    for run in fixture()["runs"]:
        out = folder(run["id"])
        lines += ["## %s: %s" % (run["id"], run["case"]), "", "### Checks", ""]
        lines += ["- %s %s %s" % ("PASS" if c["pass"] else "FAIL", c["check"], c["detail"] or "")
                  for c in read_json(os.path.join(out, "checks.json"), [])] or ["- not run"]
        lines += ["", "### Judges", ""]
        for model, v in read_json(os.path.join(out, "verdicts.json"), {}).items():
            lines.append("**%s:** %s, after chats %s" % (model, v.get("overall", "error"), v.get("matches_after_chats")))
            lines += ["- %s E%s: %s" % (e.get("verdict"), e.get("n"), e.get("evidence")) for e in v.get("expectations", [])]
            lines += ["- demo 03 failure seen: %s" % f for f in v.get("failures_seen", [])]
            lines.append("")
        lines += ["### Transcript", "", transcript(read_json(os.path.join(out, "turns.json"), [])), ""]
    full = os.path.join(RUN_DIR, "report.md")
    with open(full, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))
    print(full)


def main(argv):
    stage, ids = (argv + ["all"])[0], argv[1:] or [r["id"] for r in fixture()["runs"]]
    ensure_evidence_folder()
    os.makedirs(RUN_DIR, exist_ok=True)
    if stage == "home":
        return 0 if make_home() else 1
    if stage in ("run", "all"):
        if not make_home():
            return 1
        with concurrent.futures.ThreadPoolExecutor(int(os.environ.get("PLAN28_JOBS", "3"))) as pool:
            list(pool.map(run_one, ids))
    if stage in ("judge", "all"):
        with concurrent.futures.ThreadPoolExecutor(3) as pool:
            list(pool.map(judge_one, ids))
    if stage in ("report", "all"):
        report()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
