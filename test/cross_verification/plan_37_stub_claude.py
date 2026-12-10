"""A stub `claude` for plan 37's Checks (plan/plan-37/run/skill-runs-contract.md, "Stub `claude` for Checks").

Installed with install(folder, script): the folder gets an executable `claude` (this file, with this Python as its
interpreter), the playback script `script.json`, and, when a sandbox should exist, a fake `sandbox-exec` and `bwrap`.
`skill-runs` passes `claude` only PATH, HOME, LANG, TERM, TMPDIR and the token, so the stub finds its playback script
and writes its call log (`calls.jsonl`) in its own folder, never through environment variables. It records whether a
token was passed, never its value.

Each call is told apart by its arguments, as the contract fixes them:
  `--version`                                   -> the version line
  `-p "Reply with the one word: ready" ... json` -> the doctor
  `--output-format stream-json`                 -> a skill turn: recorded stream-json is played back
  `--tools ""`                                  -> the Stand-in User
  `--tools Read --model opus|sonnet`            -> judge 1 or judge 2

script.json (every key optional):
  version        the first line `claude --version` prints
  doctor         {"exit", "stdout"} or {"result", "is_error"}
  turns          a list of turn specs, the n-th skill turn of a session plays the n-th (the last one repeats)
                 or {"by_request": {<words in the first request>: [turn specs]}, "default": [turn specs]}
  standin        a list of answers (the last one repeats)
  judges         {"opus": spec or [specs], "sonnet": spec or [specs]}; spec {"result", "exit", "sleep", "stdout"}
                 or {"by_line": {<words of a Quality List line>: {"answer", "quote", "why"}}, "fenced": bool}
  standin, judges and turns may also be {"by_request": {<words in the prompt>: ...}, "default": ...}
  needles        texts searched for, at every skill, Stand-in and judge call, in the test home, the stack copy and
                 the sample project copy (and its git history); hits are recorded by index, never by value.
                 `home_own` is the test home without the files that resolve into the stack copy
  read_back      paths in the stack copy whose text is recorded at the first skill turn
A turn spec: {"text", "tools": [{"name", "input"}], "exit", "sleep", "is_error", "write": {path: text},
              "model", "usage": {"input_tokens", "output_tokens"}}. In tool inputs, {HOME}, {CWD} and {STACK} are
replaced with the test home, the sample project copy and the stack copy; {N} in a text with the turn's number.
"""
import fcntl
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import time
import uuid

HERE = os.path.dirname(os.path.realpath(__file__))
SCRIPT = os.path.join(HERE, "script.json")
CALLS = os.path.join(HERE, "calls.jsonl")
STATE = os.path.join(HERE, "state.json")
TOKENS = ("CLAUDE_CODE_OAUTH_TOKEN", "ANTHROPIC_API_KEY")
DEFAULT_MODEL = "claude-opus-4-1-20250805"


# ---------------------------------------------------------------- used by the Checks

def install(folder, script, sandbox=True):
    """Put the stub `claude` and its playback script in folder. Returns folder."""
    os.makedirs(folder, exist_ok=True)
    with open(os.path.abspath(__file__.replace(".pyc", ".py")), encoding="utf-8") as handle:
        body = handle.read()
    target = os.path.join(folder, "claude")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write("#!%s\n%s" % (sys.executable, body))
    os.chmod(target, 0o755)
    write_script(folder, script)
    for name in ("sandbox-exec", "bwrap"):
        fake = os.path.join(folder, name)
        if sandbox:
            with open(fake, "w") as handle:
                handle.write("#!/bin/sh\nexec \"$@\"\n")
            os.chmod(fake, 0o755)
        elif os.path.exists(fake):
            os.remove(fake)
    return folder


def write_script(folder, script):
    with open(os.path.join(folder, "script.json"), "w", encoding="utf-8") as handle:
        json.dump(script, handle, indent=1)


def calls(folder):
    """Every call the stub in folder received, in order."""
    out = []
    log = os.path.join(folder, "calls.jsonl")
    if os.path.isfile(log):
        with open(log, encoding="utf-8") as handle:
            for line in handle:
                if line.strip():
                    out.append(json.loads(line))
    return out


def clear(folder):
    for name in ("calls.jsonl", "state.json", "sessions.jsonl"):
        if os.path.exists(os.path.join(folder, name)):
            os.remove(os.path.join(folder, name))


# ---------------------------------------------------------------- the stub itself

def arg_after(argv, flag):
    if flag in argv:
        i = argv.index(flag)
        if i + 1 < len(argv):
            return argv[i + 1]
    return None


def kind_of(argv):
    if "--version" in argv or "-v" in argv:
        return "version"
    fmt = arg_after(argv, "--output-format")
    tools = arg_after(argv, "--tools")
    prompt = arg_after(argv, "-p") or ""
    if fmt == "stream-json":
        return "turn"
    if "Reply with the one word: ready" in prompt:
        return "doctor"
    if "--tools" in argv and tools == "":
        return "standin"
    if tools == "Read":
        return "judge"
    return "unknown"


def load_script():
    if os.path.isfile(SCRIPT):
        with open(SCRIPT, encoding="utf-8") as handle:
            return json.load(handle)
    return {}


def bump(key):
    """Count calls of one kind (per session, per model, ...) across processes; returns the count before this one."""
    fd = os.open(STATE, os.O_RDWR | os.O_CREAT, 0o644)
    with os.fdopen(fd, "r+") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        text = handle.read()
        state = json.loads(text) if text.strip() else {}
        n = state.get(key, 0)
        state[key] = n + 1
        handle.seek(0)
        handle.truncate()
        handle.write(json.dumps(state))
        handle.flush()
        fcntl.flock(handle, fcntl.LOCK_UN)
    return n


def record(entry):
    line = json.dumps(entry) + "\n"
    fd = os.open(CALLS, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fd, line.encode("utf-8"))
    finally:
        os.close(fd)


def stack_root(home):
    """The stack copy, found through the installed skills' links (realpath of a link, two folders up)."""
    skills = os.path.join(home, ".claude", "skills")
    if os.path.isdir(skills):
        for name in sorted(os.listdir(skills)):
            full = os.path.join(skills, name)
            if os.path.islink(full):
                target = os.path.realpath(full)
                parts = target.split(os.sep)
                if "skills" in parts:
                    i = len(parts) - 1 - parts[::-1].index("skills")
                    return os.sep.join(parts[:i]) or None
    return None


def links(folder):
    out = {}
    if os.path.isdir(folder):
        for name in sorted(os.listdir(folder)):
            full = os.path.join(folder, name)
            out[name] = {"link": os.readlink(full) if os.path.islink(full) else None,
                         "real": os.path.realpath(full)}
    return out


def walk_files(top, follow=False):
    for base, dirs, files in os.walk(top, followlinks=follow):
        for name in files:
            yield os.path.join(base, name)


def search(needles, top, follow=False, skip_into=None):
    """{needle index: [file, ...]} for every needle found in any file under top. With skip_into, files that resolve
    into that folder (links the install made into the stack copy) are left out."""
    hits = {}
    if not needles or not top or not os.path.isdir(top):
        return hits
    raw = [n.encode("utf-8") for n in needles]
    skip = os.path.realpath(skip_into) + os.sep if skip_into else None
    for full in walk_files(top, follow):
        if os.path.realpath(full).startswith(HERE + os.sep):
            continue
        if skip and os.path.realpath(full).startswith(skip):
            continue
        try:
            with open(full, "rb") as handle:
                data = handle.read()
        except OSError:
            continue
        for i, needle in enumerate(raw):
            if needle and needle in data:
                hits.setdefault(str(i), []).append(full)
    return hits


def git_history_hits(needles, cwd):
    if not needles or not os.path.isdir(os.path.join(cwd, ".git")):
        return {}
    proc = subprocess.run(["git", "-C", cwd, "log", "-p", "--all"], capture_output=True)
    out = proc.stdout
    return {str(i): ["git log -p"] for i, n in enumerate(needles) if n and n.encode("utf-8") in out}


def inspect(script, entry, cwd, home):
    stack = stack_root(home) if home else None
    entry["stack"] = stack
    entry["home_skills"] = links(os.path.join(home, ".claude", "skills")) if home else {}
    entry["home_agents"] = links(os.path.join(home, ".claude", "agents")) if home else {}
    settings = os.path.join(home, ".claude", "settings.json") if home else ""
    entry["settings"] = None
    if settings and os.path.isfile(settings):
        try:
            with open(settings, encoding="utf-8") as handle:
                entry["settings"] = json.load(handle)
        except ValueError:
            entry["settings"] = "not JSON"
    entry["stack_has"] = {d: bool(stack) and os.path.exists(os.path.join(stack, d)) for d in ("plan", "test")}
    entry["cwd_has"] = {d: os.path.exists(os.path.join(cwd, d)) for d in ("plan", "test")}
    needles = script.get("needles") or []
    entry["needle_hits"] = {"home": search(needles, home), "home_followed": search(needles, home, True),
                            "home_own": search(needles, home, skip_into=stack),
                            "stack": search(needles, stack), "cwd": search(needles, cwd),
                            "cwd_git": git_history_hits(needles, cwd)}
    if script.get("read_back") and stack:
        entry["read_back"] = {}
        for rel in script["read_back"]:
            full = os.path.join(stack, rel)
            entry["read_back"][rel] = open(full, encoding="utf-8").read() if os.path.isfile(full) else None


def substitute(value, mapping):
    if isinstance(value, str):
        for key, real in mapping.items():
            value = value.replace("{%s}" % key, real or "")
        return value
    if isinstance(value, list):
        return [substitute(v, mapping) for v in value]
    if isinstance(value, dict):
        return {k: substitute(v, mapping) for k, v in value.items()}
    return value


def judged_lines(prompt):
    """[(number, text)] of the Quality List a judge was given (after `## The Quality List`)."""
    if "## The Quality List" not in prompt:
        return []
    tail = prompt.split("## The Quality List", 1)[1]
    out = []
    for line in tail.splitlines():
        if line.startswith("## "):
            break
        hit = re.match(r"^\s*(\d+)\.\s+(.*\S)", line)
        if hit:
            out.append((int(hit.group(1)), hit.group(2)))
    return out


def answer_by_line(spec, lines):
    """A judge's JSON answer: for each line given, the answer whose words are in its text (the numbers are the ones
    the judge was given, so the stub never assumes how skill-runs numbers them)."""
    answers = []
    for number, text in lines:
        for words, answer in spec["by_line"].items():
            if words in text:
                answers.append(dict(answer, line=number))
                break
    body = json.dumps({"lines": answers}, ensure_ascii=False)
    return "```json\n%s\n```" % body if spec.get("fenced") else body


def by_words(spec, prompt):
    """A spec, or the entry of {"by_request": {words: spec}, "default": spec} whose words are in the prompt."""
    if isinstance(spec, dict) and "by_request" in spec:
        for words, chosen in spec["by_request"].items():
            if words in prompt:
                return chosen, words
        return spec.get("default"), "default"
    return spec, "all"


def pick(items, n):
    if not items:
        return {}
    return items[n] if n < len(items) else items[-1]


def emit(obj):
    sys.stdout.write(json.dumps(obj) + "\n")
    sys.stdout.flush()


def play_turn(script, entry, argv, cwd, home):
    session = arg_after(argv, "--session-id") or arg_after(argv, "--resume") or "none"
    entry["session"] = session
    entry["resumed"] = "--resume" in argv
    n = bump("turn:" + session)
    entry["turn_in_session"] = n
    if n == 0:
        request = arg_after(argv, "-p") or ""
        attempt = bump("attempt:" + request)
        with open(os.path.join(HERE, "sessions.jsonl"), "a", encoding="utf-8") as handle:
            handle.write(json.dumps({"session": session, "request": request, "attempt": attempt}) + "\n")
    info = session_info(session)
    entry["request"] = info.get("request")
    entry["attempt"] = info.get("attempt", 0)
    turns = script.get("turns") or [{"text": "Done."}]
    if isinstance(turns, dict):
        chosen = turns.get("default") or [{"text": "Done."}]
        for words, specs in (turns.get("by_request") or {}).items():
            if words in (info.get("request") or ""):
                chosen = specs
                break
        turns = chosen
        if turns and isinstance(turns[0], list):      # one list of turns per attempt of this request
            turns = pick(turns, entry["attempt"])
    spec = pick(turns, n)
    attempt_no = entry.get("attempt") or 0
    mapping = {"HOME": home, "CWD": cwd, "STACK": entry.get("stack") or stack_root(home or "")}
    spec = substitute(spec, mapping)
    model = spec.get("model", script.get("model", DEFAULT_MODEL))
    text = spec.get("text", "Done.").replace("{N}", str(n + 1)).replace("{ATTEMPT}", str(attempt_no + 1))
    entry["played"] = text
    record(entry)
    emit({"type": "system", "subtype": "init", "cwd": cwd, "session_id": session, "model": model,
          "tools": ["Read", "Edit", "Write", "Bash", "Skill", "Task"], "permissionMode": "bypassPermissions",
          "apiKeySource": "none"})
    for rel, body in (spec.get("write") or {}).items():
        full = os.path.join(cwd, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as handle:
            handle.write(body)
    for i, tool in enumerate(spec.get("tools") or []):
        tid = "toolu_%s_%d" % (uuid.uuid4().hex[:12], i)
        emit({"type": "assistant", "session_id": session, "message": {
            "id": "msg_" + uuid.uuid4().hex[:12], "type": "message", "role": "assistant", "model": model,
            "content": [{"type": "tool_use", "id": tid, "name": tool["name"], "input": tool.get("input", {})}],
            "usage": {"input_tokens": 10, "output_tokens": 5}}})
        emit({"type": "user", "session_id": session, "message": {"role": "user", "content": [
            {"tool_use_id": tid, "type": "tool_result", "content": "ok"}]}})
    if spec.get("sleep"):
        time.sleep(float(spec["sleep"]))
    if spec.get("exit"):
        sys.stderr.write("stub claude: exiting with %s as the script says\n" % spec["exit"])
        sys.exit(int(spec["exit"]))
    usage = spec.get("usage") or {"input_tokens": 100, "output_tokens": 20}
    emit({"type": "assistant", "session_id": session, "message": {
        "id": "msg_" + uuid.uuid4().hex[:12], "type": "message", "role": "assistant", "model": model,
        "content": [{"type": "text", "text": text}], "usage": usage}})
    emit({"type": "result", "subtype": "error_during_execution" if spec.get("is_error") else "success",
          "is_error": bool(spec.get("is_error")), "duration_ms": 1200, "num_turns": 1, "result": text,
          "session_id": session, "total_cost_usd": 0.01, "usage": usage})
    return 0


def session_info(session):
    path = os.path.join(HERE, "sessions.jsonl")
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                item = json.loads(line)
                if item["session"] == session:
                    return item
    return {}


def json_answer(spec, default_result):
    if spec.get("sleep"):
        time.sleep(float(spec["sleep"]))
    if "stdout" in spec:
        sys.stdout.write(spec["stdout"])
        sys.stdout.flush()
    else:
        emit({"type": "result", "subtype": "success", "is_error": bool(spec.get("is_error")),
              "result": spec.get("result", default_result), "session_id": str(uuid.uuid4()),
              "usage": {"input_tokens": 50, "output_tokens": 10}})
    if spec.get("exit"):
        sys.stderr.write("stub claude: exiting with %s as the script says\n" % spec["exit"])
        return int(spec["exit"])
    return 0


def main(argv):
    script = load_script()
    env = dict(os.environ)
    cwd = os.getcwd()
    home = env.get("HOME")
    kind = kind_of(argv)
    entry = {"kind": kind, "argv": argv, "cwd": cwd, "t": time.time(),
             "env_keys": sorted(env), "token": [k for k in TOKENS if env.get(k)],
             "home": home, "tmpdir": env.get("TMPDIR"),
             "cwd_listing": sorted(os.listdir(cwd)) if os.path.isdir(cwd) else None}
    if kind == "version":
        record(entry)
        sys.stdout.write(script.get("version", "2.0.0 (Claude Code)") + "\n")
        return 0
    if kind in ("turn", "standin", "judge", "doctor"):
        inspect(script, entry, cwd, home)
    if kind == "doctor":
        record(entry)
        spec = script.get("doctor") or {}
        return json_answer(spec, "ready")
    if kind == "turn":
        return play_turn(script, entry, argv, cwd, home)
    prompt = arg_after(argv, "-p") or ""
    if kind == "standin":
        answers, key = by_words(script.get("standin") or ["[done]"], prompt)
        n = bump("standin:" + key)
        entry["standin_no"] = n
        answer = pick(answers or ["[done]"], n)
        entry["played"] = answer
        record(entry)
        return json_answer({"result": answer} if isinstance(answer, str) else answer, "[done]")
    if kind == "judge":
        model = arg_after(argv, "--model") or "?"
        specs, key = by_words((script.get("judges") or {}).get(model), prompt)
        n = bump("judge:%s:%s" % (model, key))
        spec = pick(specs, n) if isinstance(specs, list) else (specs or {})
        entry["judge_no"] = n
        entry["judge_key"] = key
        entry["quality_lines"] = judged_lines(prompt)
        if isinstance(spec, dict) and "by_line" in spec:
            spec = dict(spec, result=answer_by_line(spec, entry["quality_lines"]))
        record(entry)
        return json_answer(spec, json.dumps({"lines": []}))
    record(entry)
    sys.stderr.write("stub claude: unknown call %r\n" % (argv,))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
