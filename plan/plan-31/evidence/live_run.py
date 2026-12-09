"""The live proof of plan 31: 8 runs of /cross-execute and /cross-plan in a throwaway project with four tiny plans,
a local git repo and a bare `origin`, each stopped at the check, before anything is built.

    python3 plan/plan-31/evidence/live_run.py run [ids]     # every run of runs.json, or the ids given
    python3 plan/plan-31/evidence/live_run.py report

The scripted user's replies come from runs.json. `claude -p` runs with --no-session-persistence, so each turn
gets the chat so far in its prompt. The Agent and Skill tools are off, so no Execution Agent can start and no
installed copy of a skill is used: the chat reads the skills of this checkout. Projects live under
PLAN31_LIVE (default: <system temp>/plan31-live) and are kept for inspection. Writes transcripts to
plan/plan-31/evidence/run-<id>.md.
"""
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
STACK = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
LIVE = os.environ.get("PLAN31_LIVE") or os.path.join(tempfile.gettempdir(), "plan31-live")
MODEL = os.environ.get("PLAN31_MODEL", "opus")
TOOLS = ["Read", "Write", "Edit", "Glob", "Grep", "Bash", "TodoWrite"]
OFF = ["Agent", "Skill", "WebFetch", "WebSearch"]


def spec():
    with open(os.path.join(HERE, "runs.json"), encoding="utf-8") as handle:
        return json.load(handle)


def git(cwd, *args):
    return subprocess.run(["git", "-c", "user.name=live", "-c", "user.email=live@example.invalid", *args], cwd=cwd,
                          check=True, capture_output=True, text=True).stdout


def plan_file(pid, p, status):
    needs = p.get("needs")
    dep = "" if needs is None else "## Depends-on Plans\n%s\n\n" % ("\n".join(needs) or "- none")
    evolution = "\n".join(p.get("evolution", []))
    return ("# Plan: %s\n\n**id:** %s  ·  **Date:** 2026-12-01  ·  **Status:** %s\n\n%s## Goal\n%s\n\n"
            "## Final State\n%s\n\n### Final Verification\n%s\n\n## How \n%s\n\n## Road Map\n\n"
            "| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |\n"
            "|----|-------|--------------------|----------|------------|------------|----------|\n"
            "| %s.1 | %s | %s | `plan/plan-%s/task-1.md` | %s |  | no |\n\n### Road map evolution\n%s\n"
            % (p["title"], pid, status, dep, p["goal"], p.get("final", p["goal"]), p.get("verify", "- " + p["goal"]),
               p.get("how", "- Keep it small."), pid, p["title"], p["goal"], pid,
               "<br>".join("`%s`" % f for f in p["scope"]), evolution))


def make_project(run):
    root = os.path.join(LIVE, run["id"])
    shutil.rmtree(root, ignore_errors=True)
    project, origin = os.path.join(root, "project"), os.path.join(root, "origin.git")
    os.makedirs(project)
    git(root, "init", "-q", "--bare", "-b", "main", "origin.git")
    git(project, "init", "-q", "-b", "main")
    for rel, text in spec()["files"].items():
        os.makedirs(os.path.dirname(os.path.join(project, rel)), exist_ok=True)
        open(os.path.join(project, rel), "w").write(text)
    plans = dict(spec()["plans"], **run.get("plans", {}))
    for pid, status in run.get("main", {}).items():
        write_plan(project, pid, plans[pid], status)
    git(project, "add", "-A")
    git(project, "commit", "-qm", "the notes app")
    git(project, "remote", "add", "origin", origin)
    git(project, "push", "-q", "-u", "origin", "main")
    for pid, status in run["status"].items():
        write_plan(project, pid, plans[pid], status)
    git(project, "add", "-A")
    git(project, "commit", "-qm", "plans")
    return project


def write_plan(project, pid, p, status):
    os.makedirs(os.path.join(project, "plan", "plan-%s" % pid), exist_ok=True)
    open(os.path.join(project, "plan", "plan-%s.md" % pid), "w").write(plan_file(pid, p, status))
    open(os.path.join(project, "plan", "plan-%s" % pid, "task-1.md"), "w").write(
        "# Sub-plan: %s\n\n**plan-id:** %s  ·  **task-id:** %s.1  ·  **Date:** 2026-12-01  ·  **Status:** %s\n\n"
        "## Goal\n%s\n" % (p["title"], pid, pid, "approved" if status in ("queued", "approved") else status, p["goal"]))


def stream_text(stdout):
    parts = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") != "assistant":
            continue
        for part in event.get("message", {}).get("content", []):
            if part.get("type") == "text" and part["text"].strip():
                parts.append(("text", part["text"].strip()))
            elif part.get("type") == "tool_use":
                args = part.get("input", {})
                shown = args.get("command") or args.get("file_path") or ""
                parts.append(("tool", "%s %s" % (part["name"], shown.replace("\n", " ")[:300])))
    return parts


def chat_so_far(turns):
    return "\n\n".join("**User:** %s\n\n**Assistant:** %s" % (t["say"], "\n\n".join(x for k, x in t["parts"] if k == "text"))
                       for t in turns)


def prompt(run, project, turns, say):
    skill = os.path.join(STACK, "skills", run["skill"], "SKILL.md")
    base = spec()["brief"].format(skill=skill, project=project, stack=STACK, start=run.get("start", ""))
    if not turns:
        return base + "\n\nThe user's message:\n\n" + say
    return (base + "\n\nThis chat already started. The project folder holds every change you made so far. "
            "The chat so far:\n\n" + chat_so_far(turns) + "\n\nThe user's next message:\n\n" + say)


def after_state(project):
    branches = git(project, "branch", "-a", "--format=%(refname:short)").split()
    plans = {}
    for name in sorted(os.listdir(os.path.join(project, "plan"))):
        full = os.path.join(project, "plan", name)
        if name.endswith(".md"):
            text = open(full).read()
            plans[name] = {"status": re.search(r"\*\*Status:\*\* *([^\n]+)", text).group(1).strip(),
                           "depends_on": (re.search(r"## Depends-on Plans\n(.*?)\n\n", text, re.S) or [None, None])[1],
                           "evolution": text.split("### Road map evolution", 1)[-1].strip()}
    return {"branches": branches, "worktrees": os.path.isdir(os.path.join(project, ".cross-worktrees")),
            "plan_branches": [b for b in branches if "cross/plan-" in b], "plans": plans,
            "git_status": git(project, "status", "--porcelain")}


def run_one(rid):
    run = next(r for r in spec()["runs"] if r["id"] == rid)
    project = make_project(run)
    before = after_state(project)
    env = dict(os.environ, BROWSER="true")
    turns = []
    for say in run["user"]:
        args = ["claude", "-p", "--model", MODEL, "--output-format", "stream-json", "--verbose",
                "--no-session-persistence", "--add-dir", STACK, "--allowedTools", *TOOLS, "--disallowedTools", *OFF]
        proc = subprocess.run(args, cwd=project, env=env, input=prompt(run, project, turns, say), capture_output=True,
                              text=True, timeout=1800)
        turns.append({"say": say, "parts": stream_text(proc.stdout), "exit": proc.returncode,
                      "stderr": proc.stderr[-1000:]})
        print("[%s] turn %d: exit %d" % (rid, len(turns), proc.returncode), flush=True)
        if proc.returncode != 0:
            break
    subprocess.run(["pkill", "-f", "serve-plan.py %s" % project])
    result = {"run": run, "before": before, "after": after_state(project), "turns": turns}
    with open(os.path.join(LIVE, rid, "result.json"), "w") as handle:
        json.dump(result, handle, indent=1, ensure_ascii=False)
    write_transcript(result)


def write_transcript(result):
    run, after = result["run"], result["after"]
    lines = ["# Live run %s: %s" % (run["id"], run["case"]), "", "Skill: `/%s`. Demo path expected: %s" % (run["skill"], run["expect"]), ""]
    for i, t in enumerate(result["turns"], 1):
        lines += ["## Turn %d" % i, "", "**User:** %s" % t["say"], ""]
        for kind, text in t["parts"]:
            lines += (["> tool: `%s`" % text.replace("`", "'"), ""] if kind == "tool" else ["**Claude:**", "", text, ""])
    lines += ["## After the run", "",
              "- Plan Branches made: %s" % (after["plan_branches"] or "none"),
              "- `.cross-worktrees/` exists: %s" % after["worktrees"],
              "- Branches: %s" % ", ".join(after["branches"]), ""]
    for name, p in after["plans"].items():
        old = result["before"]["plans"].get(name, {})
        lines.append("- `plan/%s`: status `%s`%s" % (name, p["status"],
                     "" if old.get("status") == p["status"] else " (was `%s`)" % old.get("status")))
        if p["depends_on"] != old.get("depends_on"):
            lines.append("  - Depends-on Plans now: %r" % p["depends_on"])
        if p["evolution"] != old.get("evolution"):
            lines.append("  - road map evolution now: %r" % p["evolution"])
    with open(os.path.join(HERE, "run-%s.md" % run["id"]), "w") as handle:
        handle.write("\n".join(lines) + "\n")


def main(argv):
    stage, ids = (argv + ["run"])[0], argv[1:] or [r["id"] for r in spec()["runs"]]
    if stage == "run":
        with concurrent.futures.ThreadPoolExecutor(int(os.environ.get("PLAN31_JOBS", "4"))) as pool:
            list(pool.map(run_one, ids))
    elif stage == "report":
        for rid in ids:
            write_transcript(json.load(open(os.path.join(LIVE, rid, "result.json"))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
