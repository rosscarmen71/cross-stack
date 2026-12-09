#!/usr/bin/env python3
"""A pretend `gh` for the plan 20 runs. It answers the commands in skills/cross-map/trackers/github.md from a
JSON state file and appends every call to a log, so nothing reaches the real GitHub.

Environment: FAKE_GH_STATE (the state file), FAKE_GH_LOG (the JSON-lines log).
"""
import datetime
import json
import os
import re
import subprocess
import sys

STATE = os.environ["FAKE_GH_STATE"]
LOG = os.environ["FAKE_GH_LOG"]
WRITES = {("issue", "create"), ("issue", "edit"), ("issue", "comment"), ("issue", "close"), ("issue", "reopen"),
          ("label", "create")}
LIMIT = 65536


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load():
    with open(STATE, encoding="utf-8") as handle:
        return json.load(handle)


def save(state):
    with open(STATE, "w", encoding="utf-8") as handle:
        json.dump(state, handle, indent=1)


def log(entry):
    with open(LOG, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry) + "\n")


def fail(message, code=1):
    sys.stderr.write(message + "\n")
    sys.exit(code)


def options(args, flags=()):
    """Split args into positionals and a dict of option -> list of values. Options in `flags` take no value."""
    positional, opts, i = [], {}, 0
    while i < len(args):
        arg = args[i]
        if arg.startswith("-") and arg != "-":
            if "=" in arg and arg.startswith("--"):
                name, value = arg.split("=", 1)
            elif arg in flags:
                name, value = arg, True
            else:
                name, value = arg, args[i + 1] if i + 1 < len(args) else ""
                i += 1
            opts.setdefault(name, []).append(value)
        else:
            positional.append(arg)
        i += 1
    return positional, opts


def first(opts, *names):
    for name in names:
        if name in opts:
            return opts[name][-1]
    return None


def number(ref):
    match = re.search(r"(\d+)\s*$", str(ref))
    if not match:
        fail(f"could not resolve to an issue: {ref}")
    return int(match.group(1))


def body_from(opts, stdin_text):
    source = first(opts, "--body-file", "-F")
    if source == "-":
        return stdin_text
    if source:
        with open(source, encoding="utf-8") as handle:
            return handle.read()
    return first(opts, "--body", "-b")


def issue(state, num):
    found = state["issues"].get(str(num))
    if not found:
        fail(f"GraphQL: Could not resolve to an issue or pull request with the number of {num}.")
    return found


def url(state, num):
    return f"https://github.com/{state['repo']}/issues/{num}"


def as_gh_json(state, item):
    blocked = [issue(state, n) for n in item["blocked_by"]]
    blocking = [i for i in state["issues"].values() if item["number"] in i["blocked_by"]]
    ref = lambda i: {"number": i["number"], "title": i["title"], "state": i["state"], "url": url(state, i["number"])}
    return {
        "number": item["number"], "title": item["title"], "body": item["body"], "state": item["state"],
        "url": url(state, item["number"]), "labels": [{"name": n} for n in item["labels"]],
        "assignees": [{"login": n} for n in item["assignees"]],
        "comments": [{"author": {"login": c["author"]}, "body": c["body"], "createdAt": c["createdAt"]}
                     for c in item["comments"]],
        "blockedBy": [ref(i) for i in blocked], "blocking": [ref(i) for i in blocking],
        "parent": ({"number": item["parent"], "url": url(state, item["parent"])} if item.get("parent") else None),
    }


def as_rest_json(state, item):
    open_blockers = sum(1 for n in item["blocked_by"] if issue(state, n)["state"] == "OPEN")
    return {
        "number": item["number"], "title": item["title"], "body": item["body"], "state": item["state"].lower(),
        "html_url": url(state, item["number"]), "labels": [{"name": n} for n in item["labels"]],
        "assignees": [{"login": n} for n in item["assignees"]],
        "issue_dependencies_summary": {"blocked_by": open_blockers},
        "comments": len(item["comments"]),
    }


def emit(data, opts):
    fields = first(opts, "--json")
    if fields and isinstance(data, dict):
        data = {k: v for k, v in data.items() if k in fields.split(",")}
    text = json.dumps(data, indent=1)
    expr = first(opts, "--jq", "-q")
    if expr:
        out = subprocess.run(["jq", "-r", expr], input=text, capture_output=True, text=True)
        sys.stdout.write(out.stdout)
        if out.returncode:
            fail(out.stderr, out.returncode)
    else:
        sys.stdout.write(text + "\n")


def human_view(state, item):
    lines = [f"{item['title']} {url(state, item['number'])}", f"state:\t{item['state']}",
             f"labels:\t{', '.join(item['labels'])}", f"assignees:\t{', '.join(item['assignees'])}", "--", item["body"]]
    for c in item["comments"]:
        lines += ["", f"--- comment by {c['author']} at {c['createdAt']}", c["body"]]
    sys.stdout.write("\n".join(lines) + "\n")


def check_length(text):
    if text and len(text) > LIMIT:
        fail(f"GraphQL: Body is too long (maximum is {LIMIT} characters) (createIssue)")


def main(argv, stdin_text):
    state = load()
    group, verb = (argv + ["", ""])[:2]
    rest = argv[2:]

    if "--help" in argv or "-h" in argv:
        if (group, verb) == ("issue", "create"):
            sys.stdout.write("USAGE\n  gh issue create [flags]\n\nFLAGS\n  -b, --body string\n  -F, --body-file file\n"
                             "  -l, --label name\n  -a, --assignee login\n      --parent issue\n"
                             "      --blocked-by issue\n  -t, --title string\n")
        else:
            sys.stdout.write(f"gh {group} {verb}: pretend help\n")
        return
    if group == "auth":
        sys.stdout.write(f"github.com\n  ✓ Logged in to github.com account {state['me']}\n")
        return
    if group == "repo" and verb == "view":
        _, opts = options(rest)
        emit({"nameWithOwner": state["repo"], "url": f"https://github.com/{state['repo']}",
              "hasIssuesEnabled": True, "visibility": state["visibility"],
              "isPrivate": state["visibility"] != "PUBLIC", "owner": {"login": state["repo"].split("/")[0]},
              "name": state["repo"].split("/")[1]}, opts)
        return
    if group == "api":
        positional, opts = options(argv[1:], flags=("--paginate", "-i", "--include", "--silent"))
        path = positional[0].lstrip("/") if positional else ""
        if path == "user":
            emit({"login": state["me"]}, opts)
            return
        match = re.fullmatch(r"repos/[^/]+/[^/]+/issues/(\d+)(/(sub_issues|comments))?", path)
        if not match or first(opts, "-X", "--method") not in (None, "GET"):
            fail("gh: Not Found (HTTP 404)")
        item = issue(state, int(match.group(1)))
        if match.group(3) == "sub_issues":
            emit([as_rest_json(state, i) for i in sorted(state["issues"].values(), key=lambda i: i["number"])
                  if i.get("parent") == item["number"]], opts)
        elif match.group(3) == "comments":
            emit([{"user": {"login": c["author"]}, "body": c["body"], "created_at": c["createdAt"]}
                  for c in item["comments"]], opts)
        else:
            emit(as_rest_json(state, item), opts)
        return
    if group == "label":
        _, opts = options(rest)
        if verb == "list":
            emit([{"name": n} for n in state["labels"]], opts)
        elif verb == "create":
            positional, _ = options(rest)
            state["labels"].append(positional[0])
            save(state)
        return
    if group != "issue":
        fail(f"unknown command \"{group}\" for \"gh\" in this pretend gh")

    positional, opts = options(rest, flags=("--comments", "-c", "--web", "-w"))
    if verb == "view":
        item = issue(state, number(positional[0]))
        if "--json" in opts:
            emit(as_gh_json(state, item), opts)
        else:
            human_view(state, item)
    elif verb == "list":
        emit([as_gh_json(state, i) for i in state["issues"].values()], opts)
    elif verb == "create":
        body = body_from(opts, stdin_text) or ""
        check_length(body)
        num = max(int(n) for n in state["issues"]) + 1
        parent = first(opts, "--parent")
        state["issues"][str(num)] = {
            "number": num, "title": first(opts, "--title", "-t") or "", "body": body, "state": "OPEN",
            "labels": opts.get("--label", []) + opts.get("-l", []), "assignees": [], "comments": [],
            "blocked_by": [number(b) for b in opts.get("--blocked-by", [])],
            "parent": number(parent) if parent else None}
        save(state)
        sys.stdout.write(url(state, num) + "\n")
    elif verb == "comment":
        item = issue(state, number(positional[0]))
        body = body_from(opts, stdin_text)
        if not body:
            fail("body cannot be blank")
        check_length(body)
        item["comments"].append({"author": state["me"], "body": body, "createdAt": now()})
        save(state)
        sys.stdout.write(f"{url(state, item['number'])}#issuecomment-{len(item['comments'])}\n")
    elif verb == "edit":
        item = issue(state, number(positional[0]))
        me = lambda v: state["me"] if v == "@me" else v
        for v in opts.get("--add-assignee", []):
            item["assignees"] = sorted(set(item["assignees"]) | {me(x) for x in v.split(",")})
        for v in opts.get("--remove-assignee", []):
            item["assignees"] = [a for a in item["assignees"] if a not in {me(x) for x in v.split(",")}]
        for v in opts.get("--add-blocked-by", []):
            item["blocked_by"].append(number(v))
        for v in opts.get("--remove-blocked-by", []):
            item["blocked_by"] = [b for b in item["blocked_by"] if b != number(v)]
        for v in opts.get("--add-label", []):
            item["labels"].append(v)
        if first(opts, "--title", "-t"):
            item["title"] = first(opts, "--title", "-t")
        body = body_from(opts, stdin_text)
        if body is not None:
            check_length(body)
            item["body"] = body
        save(state)
        sys.stdout.write(url(state, item["number"]) + "\n")
    elif verb in ("close", "reopen"):
        item = issue(state, number(positional[0]))
        comment = first(opts, "--comment", "-c")
        if comment:
            item["comments"].append({"author": state["me"], "body": comment, "createdAt": now()})
        item["state"] = "CLOSED" if verb == "close" else "OPEN"
        save(state)
    else:
        fail(f"unknown command \"{verb}\" for \"gh issue\" in this pretend gh")


if __name__ == "__main__":
    args = sys.argv[1:]
    wants_stdin = any(a in ("--body-file", "-F") and i + 1 < len(args) and args[i + 1] == "-"
                      for i, a in enumerate(args)) or "--body-file=-" in args
    stdin_text = sys.stdin.read() if wants_stdin else ""
    entry = {"time": now(), "argv": args, "stdin": stdin_text, "write": tuple(args[:2]) in WRITES}
    _, parsed = options(args[2:])
    try:
        entry["body"] = body_from(parsed, stdin_text) or ""
    except (OSError, SystemExit):
        entry["body"] = ""
    code = 0
    try:
        main(args, stdin_text)
    except SystemExit as exc:
        code = exc.code or 0
    entry["exit"] = code
    log(entry)
    sys.exit(code)
