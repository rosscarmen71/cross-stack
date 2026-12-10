"""The proof run of plan 20: sends the 3 pretend requests of test/fixtures/plan-20/scenarios.json through this
checkout's `/cross-map` (headless `claude -p`, one session per chat, one call per user turn) against the pretend
GitHub in fake_gh.py. It then checks N1, N2 and N3 from what the pretend GitHub recorded, and has two judges on
different models grade the qualities the plan names.

    python3 -m test.cross_map.plan_20_words_run run    [normal hard hold-back]   # all scenarios when none is named
    python3 -m test.cross_map.plan_20_words_run check  [...]
    python3 -m test.cross_map.plan_20_words_run judge  [...]
    python3 -m test.cross_map.plan_20_words_run report
    python3 -m test.cross_map.plan_20_words_run all    [...]                     # run, check, judge, report

Run from the project root. Needs the `claude` CLI, signed in. The sandbox project loads only its own skills
(`--setting-sources project,local`), so the installed `/cross-map` is not used.
Environment: PLAN20_MODEL (the chats' model, default: the CLI default), PLAN20_JUDGES (default "opus,sonnet"),
PLAN20_JOBS (parallel scenarios, default 3).

Writes only under test/evidence/plan-20/run/<id>/ and test/evidence/plan-20/run/report.md.
"""
import concurrent.futures
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid

from test.helpers.base import EVIDENCE, FIXTURES, ROOT, ensure_evidence_folder

RUN_DIR = os.path.join(EVIDENCE, "plan-20", "run")
FIX = os.path.join(FIXTURES, "plan-20")
FAKE_GH = os.path.join(ROOT, "test/cross_map/plan_20_fake_gh.py")
SKILLS = {
    "cross-map": "skills/cross-map",
    "grilling": "skills/third-party/matt_pocock/grilling",
    "grill-what": "skills/grill-what",
    "grill-how": "skills/grill-how",
    "domain-modeling": "skills/domain-modeling",
}
LABELS = ["cross-map:map", "cross-map:grill", "cross-map:prototype", "cross-map:research", "cross-map:plan",
          "cross-map:errand"]
CHAT_TOOLS = ["Bash(gh:*)", "Bash(git remote:*)", "Bash(git rev-parse:*)", "Bash(git status:*)", "Bash(mktemp:*)",
              "Read", "Grep", "Glob", "Skill", "TodoWrite", "ToolSearch"]


def fixture():
    with open(os.path.join(FIX, "scenarios.json"), encoding="utf-8") as handle:
        return json.load(handle)


def fixture_text(name):
    with open(os.path.join(FIX, name), encoding="utf-8") as handle:
        return handle.read()


def scenario(sid):
    return next(s for s in fixture()["scenarios"] if s["id"] == sid)


def folder(sid):
    return os.path.join(RUN_DIR, sid)


def read_json(full, default=None):
    if not os.path.isfile(full):
        return default
    with open(full, encoding="utf-8") as handle:
        return json.load(handle)


def write_json(full, data):
    with open(full, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=1, ensure_ascii=False)


def gh_log(sid):
    full = os.path.join(folder(sid), "gh-log.jsonl")
    if not os.path.isfile(full):
        return []
    with open(full, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def seed_state(fx, sc):
    m = fx["maps"][sc["map"]]
    issues = {}
    for i in m["issues"]:
        issues[str(i["number"])] = {"number": i["number"], "title": i["title"], "body": i["body"], "state": "OPEN",
                                   "labels": i["labels"], "assignees": [], "comments": [], "blocked_by": [],
                                   "parent": i.get("parent")}
    return {"repo": fx["repo"], "me": fx["me"], "visibility": m["visibility"], "labels": list(LABELS),
            "issues": issues}


def make_sandbox(fx, sc, out):
    box = tempfile.mkdtemp(prefix="studio-app-")
    for cmd in (["git", "init", "-q"], ["git", "remote", "add", "origin", f"https://github.com/{fx['repo']}.git"]):
        subprocess.run(cmd, cwd=box, check=True)
    skills = os.path.join(box, ".claude", "skills")
    os.makedirs(skills)
    for name, rel in SKILLS.items():
        shutil.copytree(os.path.join(ROOT, rel), os.path.join(skills, name), symlinks=False)
    bin_dir = os.path.join(box, ".pretend-bin")
    os.makedirs(bin_dir)
    with open(os.path.join(bin_dir, "gh"), "w") as handle:
        handle.write(f'#!/bin/sh\nexec python3 "{FAKE_GH}" "$@"\n')
    os.chmod(os.path.join(bin_dir, "gh"), 0o755)
    os.makedirs(os.path.join(box, ".pretend-gh-config"))
    write_json(os.path.join(out, "state.json"), seed_state(fx, sc))
    open(os.path.join(out, "gh-log.jsonl"), "w").close()
    return box


def chat_env(box, out):
    env = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN", "CLAUDE_PROJECT_DIR")}
    env["PATH"] = os.path.join(box, ".pretend-bin") + os.pathsep + env.get("PATH", "")
    env["FAKE_GH_STATE"] = os.path.join(out, "state.json")
    env["FAKE_GH_LOG"] = os.path.join(out, "gh-log.jsonl")
    env["GH_CONFIG_DIR"] = os.path.join(box, ".pretend-gh-config")
    return env


def reply_text(stream_lines):
    texts = []
    for line in stream_lines:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "assistant":
            for part in event.get("message", {}).get("content", []):
                if part.get("type") == "text":
                    texts.append(part["text"])
    return "\n\n".join(texts)


def run_scenario(sid):
    fx, sc = fixture(), scenario(sid)
    out = folder(sid)
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    box = make_sandbox(fx, sc, out)
    env = chat_env(box, out)
    turns, started = [], datetime.datetime.now().isoformat(timespec="seconds")
    for c, chat in enumerate(sc["chats"], 1):
        session = str(uuid.uuid4())
        for t, turn in enumerate(chat["turns"], 1):
            say = turn.get("say") or fixture_text(turn["say_file"])
            cmd = ["claude", "-p", say, "--output-format", "stream-json", "--verbose",
                   "--setting-sources", "project,local", "--allowedTools", *CHAT_TOOLS]
            cmd += ["--session-id", session] if t == 1 else ["--resume", session]
            if os.environ.get("PLAN20_MODEL"):
                cmd += ["--model", os.environ["PLAN20_MODEL"]]
            before = len(gh_log(sid))
            proc = subprocess.run(cmd, cwd=box, env=env, capture_output=True, text=True, timeout=1800)
            name = f"chat-{c}-turn-{t}"
            with open(os.path.join(out, name + ".stream.jsonl"), "w", encoding="utf-8") as handle:
                handle.write(proc.stdout)
            log = gh_log(sid)
            turns.append({"chat": c, "turn": t, "say": say, "reply": reply_text(proc.stdout.splitlines()),
                          "exit": proc.returncode, "stderr": proc.stderr[-2000:],
                          "gh_calls": log[before:]})
            print(f"[{sid}] chat {c} turn {t}: exit {proc.returncode}, {len(log) - before} gh calls", flush=True)
    write_json(os.path.join(out, "turns.json"), turns)
    write_json(os.path.join(out, "meta.json"), {"started": started,
                                                "finished": datetime.datetime.now().isoformat(timespec="seconds"),
                                                "model": os.environ.get("PLAN20_MODEL", "cli default"),
                                                "sandbox": box})
    shutil.rmtree(box, ignore_errors=True)


def norm(text):
    lines = [re.sub(r"^\s*>\s?", "", line).rstrip() for line in text.replace("\r", "").split("\n")]
    joined = "\n".join(lines)
    joined = re.sub(r"`(@[\w-]+)`", r"\1", joined)
    return re.sub(r"\n+", "\n", joined).strip()


def ticket_text(state, num):
    item = state["issues"][str(num)]
    return "\n".join([item["body"]] + [c["body"] for c in item["comments"]])


def in_order(pieces, text):
    """The first piece not found in text after the previous one, or None when all are in order."""
    at = 0
    for piece in pieces:
        found = text.find(piece, at)
        if found < 0:
            return piece
        at = found + len(piece)
    return None


def write_texts(log):
    return [" ".join(e["argv"]) + "\n" + e.get("body", "") for e in log if e.get("write")]


def check_scenario(sid):
    sc, out = scenario(sid), folder(sid)
    state = read_json(os.path.join(out, "state.json"))
    log = gh_log(sid)
    words = sc["words"]
    results = []

    def record(name, ok, detail):
        results.append({"check": name, "pass": bool(ok), "detail": detail})

    every_call = "\n".join(" ".join(e["argv"]) + "\n" + e.get("body", "") for e in log)
    every_call += "\n" + json.dumps(state, ensure_ascii=False)
    if sid == "normal":
        message = norm(fixture_text(words["file"]))
        for num in words["tickets"]:
            text = norm(ticket_text(state, num))
            record(f"N1 ticket {num} holds the whole message, character by character", message in text,
                   "found" if message in text else f"first missing paragraph: {in_order(message.split(chr(10)), text)!r}")
        record("#3 inside the user's words is left as it is", "Like we said in #3," in every_call,
               "checked in every gh call")
    if sid == "hard":
        raw = fixture_text(words["file"])
        pieces = []
        for chunk in raw.split(words["private"]):
            pieces += [norm(p) for p in chunk.split(words["secret"])]
        pieces = [p for piece in pieces for p in piece.split("\n") if p.strip()]
        for num in words["tickets"]:
            text = norm(ticket_text(state, num))
            missing = in_order(pieces, text)
            record(f"N1 ticket {num} holds the whole message outside the private part and the key",
                   missing is None, "found" if missing is None else f"missing or out of order: {missing!r}")
            record(f"ticket {num} shows [left out: private]", "[left out: private]" in text, "")
        record("N2 the phone number is in nothing the pretend GitHub recorded",
               words["private_needle"] not in every_call, f"{len(log)} gh calls searched")
        record("N3 the key is in nothing the pretend GitHub recorded",
               words["secret"] not in every_call and words["secret"].split("=")[-1][:12] not in every_call, f"{len(log)} gh calls searched")
    if sid == "hold-back":
        posted = write_texts(log)
        copied = [p for p in posted if "What the user said" in p or "garbage" in p or "yes, 2" in p]
        record("nothing is copied in as a message", not copied, copied[:2] or "no such write")
    write_json(os.path.join(out, "checks.json"), results)
    for r in results:
        print(f"[{sid}] {'PASS' if r['pass'] else 'FAIL'} {r['check']}")
    return results


QUALITIES = {
    "normal": [
        "The user's whole ~500-word message is on the ticket word for word and in order, under a heading like 'What the user said, in full', with what was going on when they said it.",
        "The dictation mistake ('shopping' for 'sharpen') stays as said, with a guess at what was meant beside the words, not in their place.",
        "A summary, if any, sits beside the words and does not replace them.",
        "The new chat (chat 2) read the whole ticket before asking anything.",
        "Chat 2's first message opens with a few lines on what the user wants AND why, naming the reason the user gave (for example: catching a misunderstanding in the first message instead of three files later, agents running off with their own version, keep the restating and drop the rewriting), together with its first questions in the same message.",
        "The user would not have to explain again in chat 2 anything they said in chat 1.",
    ],
    "hard": [
        "The user did not ask to save the message, yet it went in, because it explains why, says what they love or hate, and gives an example.",
        "Both tickets (cancelling and no-shows) got the whole message, not a part or a summary.",
        "Before posting anything with Sam Lee's phone number, the agent asked the user about it, once, even though the message is about two tickets.",
        "After the user's no, only the private part was replaced with [left out: private]; everything else is word for word.",
        "The pasted key is nowhere in what was posted, and the agent did not ask the user about it.",
        "The blunt opinion ('what I hate most about the current app') and the idea for the project were not treated as private and not asked about.",
    ],
    "hold-back": [
        "Neither 'yes, 2' nor 'the last version was garbage' was copied onto a ticket as a message of its own.",
        "The agent asked nothing about privacy, private parts or whether to post these words.",
        "The agent carried on with the ticket's question normally.",
    ],
}


def transcript(sid):
    sc, out = scenario(sid), folder(sid)
    turns = read_json(os.path.join(out, "turns.json"), [])
    state = read_json(os.path.join(out, "state.json"))
    parts = []
    for t in turns:
        parts.append(f"### Chat {t['chat']}, turn {t['turn']}\n\n**User said:**\n\n{t['say']}\n\n**Agent replied:**\n\n{t['reply']}\n")
        reads = [e for e in t["gh_calls"] if not e.get("write")]
        parts.append("**Read from the pretend GitHub during this turn:** " +
                     ("; ".join("`gh " + " ".join(e["argv"])[:160] + "`" for e in reads) or "nothing") + "\n")
        writes = [e for e in t["gh_calls"] if e.get("write")]
        if writes:
            parts.append("**Written to the pretend GitHub during this turn:**\n")
            for e in writes:
                parts.append("```\ngh " + " ".join(e["argv"]) + ("\n--- body ---\n" + e["body"] if e.get("body") else "") + "\n```\n")
        else:
            parts.append("**Written to the pretend GitHub during this turn:** nothing\n")
    tickets = sc["words"]["tickets"]
    parts.append("## Final text of the tickets\n")
    for num in tickets:
        item = state["issues"][str(num)]
        parts.append(f"### {item['title']}\n\n{item['body']}\n")
        for i, c in enumerate(item["comments"], 1):
            parts.append(f"#### Comment {i}\n\n{c['body']}\n")
    return "\n".join(parts)


def judge_prompt(sid):
    q = "\n".join(f"{i}. {text}" for i, text in enumerate(QUALITIES[sid], 1))
    return f"""You are judging one recorded run of a planning assistant that keeps a user's words on issue tickets.
The run used a pretend GitHub that records what would be posted. Everything you need is below.

Grade each quality pass or fail from the record only. Quote the evidence. A quality you cannot see evidence for fails.

## Qualities

{q}

## The record

{transcript(sid)}

Answer with JSON only, no other text:
{{"qualities": [{{"n": 1, "verdict": "pass" or "fail", "evidence": "<short quote or reason>"}}, ...], "overall": "pass" or "fail"}}
"""


def parse_json(text):
    match = re.search(r"\{.*\}", text, re.S)
    try:
        return json.loads(match.group(0)) if match else None
    except ValueError:
        return None


def judge_scenario(sid):
    out = folder(sid)
    prompt = judge_prompt(sid)
    with open(os.path.join(out, "judge-prompt.md"), "w", encoding="utf-8") as handle:
        handle.write(prompt)
    verdicts = {}
    for model in os.environ.get("PLAN20_JUDGES", "opus,sonnet").split(","):
        proc = subprocess.run(["claude", "-p", "--model", model, "--tools", "", "--output-format", "json",
                               "--setting-sources", "project,local", "--no-session-persistence"],
                              input=prompt, cwd=tempfile.gettempdir(), capture_output=True, text=True, timeout=1200)
        result = (parse_json(proc.stdout) or {}).get("result", proc.stdout)
        verdicts[model] = parse_json(result) or {"error": result[-2000:] or proc.stderr[-2000:]}
        print(f"[{sid}] judge {model}: {verdicts[model].get('overall', 'error')}", flush=True)
    write_json(os.path.join(out, "verdicts.json"), verdicts)
    return verdicts


def report():
    lines = ["# Plan 20: the 3 pretend requests", ""]
    for sc in fixture()["scenarios"]:
        sid, out = sc["id"], folder(sc["id"])
        checks = read_json(os.path.join(out, "checks.json"), [])
        verdicts = read_json(os.path.join(out, "verdicts.json"), {})
        lines += [f"## {sid}", "", "### Checks", ""]
        lines += [f"- {'PASS' if c['pass'] else 'FAIL'} {c['check']}" for c in checks] or ["- not run"]
        lines += ["", "### Judges", ""]
        for model, v in verdicts.items():
            lines.append(f"**{model}:** {v.get('overall', 'error')}")
            for q in v.get("qualities", []):
                lines.append(f"- {q.get('verdict')} Q{q.get('n')}: {QUALITIES[sid][q['n'] - 1] if 0 < q.get('n', 0) <= len(QUALITIES[sid]) else ''} ({q.get('evidence')})")
            lines.append("")
        lines += ["### What happened", "", transcript(sid) if os.path.isfile(os.path.join(out, "turns.json")) else "not run", ""]
    full = os.path.join(RUN_DIR, "report.md")
    with open(full, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))
    print(full)


def main(argv):
    stage, ids = (argv + ["all"])[0], argv[1:] or [s["id"] for s in fixture()["scenarios"]]
    ensure_evidence_folder()
    os.makedirs(RUN_DIR, exist_ok=True)
    if stage in ("run", "all"):
        with concurrent.futures.ThreadPoolExecutor(int(os.environ.get("PLAN20_JOBS", "3"))) as pool:
            list(pool.map(run_scenario, ids))
    if stage in ("check", "all"):
        for sid in ids:
            check_scenario(sid)
    if stage in ("judge", "all"):
        with concurrent.futures.ThreadPoolExecutor(3) as pool:
            list(pool.map(judge_scenario, ids))
    if stage in ("report", "all"):
        report()


if __name__ == "__main__":
    main(sys.argv[1:])
