"""A fake `gh` for the Checks of `tools/pr-watch` (Task 38.2, test/plan_38/test_task_2_notice_and_tidy.py).

It is copied into a throwaway `bin/` folder as `gh` and put first on PATH. It answers the read calls `pr-watch` may make,
in the shapes the real gh 2.x prints, from a world file (FAKE_GH_WORLD, JSON) written by the Check:

    {"mode": "ok" | "logged-out" | "no-remote",
     "repo": "rosscarmen71/sandbox",
     "phases": [[<pr>, ...], ...]}       the PRs on GitHub; phase k is used once k `gh pr list` calls were made before

    <pr> = {"number", "title", "head", "base", "state": OPEN|MERGED|CLOSED, "isDraft", "headRefOid",
            "mergedAt", "mergedBy", "closedAt",
            "reviews":  [{"rid": <database id>, "state", "body", "submittedAt", "by"}],
            "comments": [{"cid": <database id>, "body", "createdAt", "by"}],
            "lines":    [{"lid": <database id>, "review": <review database id>, "body", "createdAt", "by"}],
            "commits":  [{"oid", "by", "headline"}]}

Every call is appended to FAKE_GH_LOG as one JSON line {"t": <time>, "argv": [...], "write": bool}. A call that would
change something on GitHub (pr merge/edit/close/comment/..., `gh api` with a method other than GET or with fields) is
refused and logged with "write": true, so a Check can show that pr-watch only reads. `--jq` is applied with the system
`jq`, as gh's own jq would.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time

READ_PR = {"list", "view", "status", "checks", "diff"}
LOGIN = "rosscarmen71"


def log(argv, write=False):
    with open(os.environ["FAKE_GH_LOG"], "a") as handle:
        handle.write(json.dumps({"t": time.time(), "argv": argv, "write": write}) + "\n")


def calls():
    try:
        with open(os.environ["FAKE_GH_LOG"]) as handle:
            return [json.loads(line) for line in handle if line.strip()]
    except FileNotFoundError:
        return []


def option(args, *names):
    for i, a in enumerate(args):
        for n in names:
            if a == n and i + 1 < len(args):
                return args[i + 1]
            if a.startswith(n + "="):
                return a.split("=", 1)[1]
    return None


def positional(args):
    """Arguments that are neither options nor their values."""
    takes = {"--json", "--jq", "-q", "--template", "-t", "--state", "-s", "--limit", "-L", "--head", "-H", "--base",
             "-B", "--repo", "-R", "--search", "-S", "--author", "-A", "--label", "-l", "--method", "-X", "--hostname",
             "--header", "-f", "-F", "--field", "--raw-field", "--input", "--cache", "--app", "--assignee", "-a"}
    out, skip = [], False
    for a in args:
        if skip:
            skip = False
            continue
        if a in takes:
            skip = True
            continue
        if a.startswith("-"):
            continue
        out.append(a)
    return out


def emit(data, args):
    text = json.dumps(data, indent=2)
    jq = option(args, "--jq", "-q")
    if jq is not None:
        tool = shutil.which("jq")
        if not tool:
            sys.stderr.write("fake gh: --jq needs jq on PATH\n")
            sys.exit(1)
        result = subprocess.run([tool, "-r", jq], input=text, capture_output=True, text=True)
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        sys.exit(result.returncode)
    sys.stdout.write(text + "\n")
    sys.exit(0)


def world():
    with open(os.environ["FAKE_GH_WORLD"]) as handle:
        return json.load(handle)


def prs_now(w):
    lists_before = sum(1 for c in calls()[:-1] if c["argv"][:2] == ["pr", "list"])
    phases = w["phases"]
    return phases[min(lists_before, len(phases) - 1)]


def user(login):
    return {"id": "U_kgDO" + login, "is_bot": False, "login": login, "name": ""}


def pr_url(w, n):
    return "https://github.com/%s/pull/%d" % (w["repo"], n)


def gh_shape(w, pr):
    """A PR as `gh pr list/view --json` prints it."""
    n = pr["number"]
    reviews = [{"id": "PRR_kwDOFake%d" % r["rid"], "author": {"login": r.get("by", LOGIN)},
                "authorAssociation": "OWNER", "body": r.get("body", ""), "submittedAt": r.get("submittedAt"),
                "includesCreatedEdit": False, "reactionGroups": [], "state": r["state"],
                "url": "%s#pullrequestreview-%d" % (pr_url(w, n), r["rid"]),
                "commit": {"oid": pr["headRefOid"]}} for r in pr.get("reviews", [])]
    comments = [{"id": "IC_kwDOFake%d" % c["cid"], "author": {"login": c.get("by", LOGIN)},
                 "authorAssociation": "OWNER", "body": c["body"], "createdAt": c.get("createdAt"),
                 "includesCreatedEdit": False, "isMinimized": False, "minimizedReason": "", "reactionGroups": [],
                 "url": "%s#issuecomment-%d" % (pr_url(w, n), c["cid"]), "viewerDidAuthor": True}
                for c in pr.get("comments", [])]
    commits = [{"oid": c["oid"], "messageHeadline": c.get("headline", "Update"), "messageBody": "",
                "committedDate": "2026-12-10T10:00:00Z", "authoredDate": "2026-12-10T10:00:00Z",
                "authors": [{"login": c.get("by", LOGIN), "name": "", "email": "", "id": "U_kgDO" + c.get("by", LOGIN)}]}
               for c in pr.get("commits", [])]
    return {"number": n, "title": pr.get("title", "PR %d" % n), "url": pr_url(w, n), "headRefName": pr["head"],
            "baseRefName": pr["base"], "state": pr["state"], "isDraft": pr.get("isDraft", False),
            "headRefOid": pr["headRefOid"], "mergedAt": pr.get("mergedAt"),
            "mergedBy": user(pr["mergedBy"]) if pr.get("mergedBy") else None, "closedAt": pr.get("closedAt"),
            "closed": pr["state"] != "OPEN", "author": user(LOGIN), "body": pr.get("body", ""),
            "reviews": reviews, "latestReviews": reviews, "comments": comments, "commits": commits,
            "id": "PR_kwDOFake%d" % n, "headRepositoryOwner": {"login": w["repo"].split("/")[0]},
            "headRepository": {"name": w["repo"].split("/")[1]}, "isCrossRepository": False,
            "mergeCommit": {"oid": "f" * 40} if pr["state"] == "MERGED" else None,
            "createdAt": "2026-12-10T09:00:00Z", "updatedAt": "2026-12-10T10:00:00Z"}


def pick(data, args):
    fields = option(args, "--json")
    if fields is None:
        return data
    return {f: data.get(f) for f in fields.split(",") if f}


def rest_user(login):
    return {"login": login, "id": 1, "type": "User", "site_admin": False}


def rest(w, prs, path):
    path = path.split("?", 1)[0].strip("/")
    owner, name = w["repo"].split("/")
    path = path.replace("{owner}", owner).replace("{repo}", name)
    if path == "user":
        return rest_user(LOGIN)
    m = re.match(r"repos/([^/]+)/([^/]+)(?:/(.*))?$", path)
    if not m or "%s/%s" % (m.group(1), m.group(2)) != w["repo"]:
        return None
    rest_path = m.group(3) or ""
    if rest_path == "":
        return {"full_name": w["repo"], "name": name, "owner": rest_user(owner), "default_branch": "main",
                "html_url": "https://github.com/" + w["repo"]}
    m = re.match(r"(pulls|issues)/(\d+)(?:/(comments|reviews))?$", rest_path)
    if not m:
        return None
    pr = next((p for p in prs if p["number"] == int(m.group(2))), None)
    if pr is None:
        return None
    url = pr_url(w, pr["number"])
    if m.group(3) == "comments" and m.group(1) == "pulls":
        return [{"id": l["lid"], "node_id": "PRRC_kwDOFake%d" % l["lid"], "pull_request_review_id": l.get("review"),
                 "body": l["body"], "user": rest_user(l.get("by", LOGIN)), "path": "a.txt", "line": 1,
                 "created_at": l.get("createdAt"), "updated_at": l.get("createdAt"),
                 "html_url": "%s#discussion_r%d" % (url, l["lid"]), "commit_id": pr["headRefOid"]}
                for l in pr.get("lines", [])]
    if m.group(3) == "comments":
        return [{"id": c["cid"], "node_id": "IC_kwDOFake%d" % c["cid"], "body": c["body"],
                 "user": rest_user(c.get("by", LOGIN)), "created_at": c.get("createdAt"),
                 "html_url": "%s#issuecomment-%d" % (url, c["cid"])} for c in pr.get("comments", [])]
    if m.group(3) == "reviews":
        return [{"id": r["rid"], "node_id": "PRR_kwDOFake%d" % r["rid"], "body": r.get("body", ""),
                 "state": r["state"], "user": rest_user(r.get("by", LOGIN)), "submitted_at": r.get("submittedAt"),
                 "html_url": "%s#pullrequestreview-%d" % (url, r["rid"]), "commit_id": pr["headRefOid"]}
                for r in pr.get("reviews", []) if r["state"] != "PENDING"]
    g = gh_shape(w, pr)
    return {"number": pr["number"], "state": "open" if pr["state"] == "OPEN" else "closed",
            "merged": pr["state"] == "MERGED", "html_url": url, "head": {"ref": pr["head"], "sha": pr["headRefOid"]},
            "base": {"ref": pr["base"]}, "merged_at": pr.get("mergedAt"), "closed_at": pr.get("closedAt"),
            "merged_by": rest_user(pr["mergedBy"]) if pr.get("mergedBy") else None, "draft": g["isDraft"]}


def main():
    args = sys.argv[1:]
    if args[:1] == ["--version"] or args[:1] == ["version"]:
        log(args)
        print("gh version 2.62.0 (2026-11-01)")
        return 0
    w = world()
    verb = args[:2]
    write = False
    if args[:1] == ["pr"] and (len(args) < 2 or args[1] not in READ_PR):
        write = True
    elif args[:1] == ["api"]:
        given = option(args, "--method", "-X")
        method = (given or "GET").upper()
        if method != "GET" or given is None and any(a in ("-f", "-F", "--field", "--raw-field", "--input") or
                                   a.startswith(("--field=", "--raw-field=", "--input=")) for a in args):
            write = True
    elif args[:1] in (["issue"], ["release"], ["workflow"], ["secret"], ["label"]) or \
            (args[:1] == ["repo"] and args[1:2] != ["view"]):
        write = True
    log(args, write)
    if write:
        sys.stderr.write("fake gh: refused a call that would change GitHub: gh %s\n" % " ".join(args))
        return 1
    if w["mode"] == "logged-out":
        if verb == ["auth", "status"]:
            sys.stderr.write("You are not logged into any GitHub hosts. To log in, run: gh auth login\n")
            return 1
        sys.stderr.write("To get started with GitHub CLI, please run:  gh auth login\n"
                         "Alternatively, populate the GH_TOKEN environment variable with a GitHub API authentication "
                         "token.\n")
        return 4
    if verb == ["auth", "status"]:
        sys.stderr.write("github.com\n  ✓ Logged in to github.com account %s (keyring)\n" % LOGIN)
        return 0
    if w["mode"] == "no-remote" and args[:1] in (["pr"], ["repo"], ["api"]) and args[1:2] != ["user"]:
        sys.stderr.write("none of the git remotes configured for this repository point to a known GitHub host. To "
                         "tell gh about a new GitHub host, please use `gh auth login`\n")
        return 1
    prs = prs_now(w)
    if verb == ["repo", "view"]:
        owner, name = w["repo"].split("/")
        data = {"nameWithOwner": w["repo"], "name": name, "owner": {"login": owner, "id": "O"},
                "url": "https://github.com/" + w["repo"], "defaultBranchRef": {"name": "main"}}
        emit(pick(data, args), args)
    if verb == ["pr", "list"]:
        state = (option(args, "--state", "-s") or "open").lower()
        head, base = option(args, "--head", "-H"), option(args, "--base", "-B")
        limit = int(option(args, "--limit", "-L") or 30)
        out = [p for p in prs if state == "all" or p["state"].lower() == state]
        out = [p for p in out if (head is None or p["head"] == head) and (base is None or p["base"] == base)]
        out = sorted(out, key=lambda p: -p["number"])[:limit]
        if option(args, "--json") is None:
            for p in out:
                print("%d\t%s\t%s\t%s" % (p["number"], p.get("title", ""), p["head"], p["state"]))
            return 0
        emit([pick(gh_shape(w, p), args) for p in out], args)
    if verb[:1] == ["pr"] and verb[1:] == ["view"]:
        sel = positional(args[2:])
        pr = None
        if sel:
            s = sel[0]
            m = re.search(r"/pull/(\d+)", s)
            number = int(m.group(1)) if m else (int(s.lstrip("#")) if s.lstrip("#").isdigit() else None)
            pr = next((p for p in prs if (number is not None and p["number"] == number) or p["head"] == s), None)
        if pr is None:
            sys.stderr.write("no pull requests found for %s\n" % (sel[0] if sel else "the current branch"))
            return 1
        emit(pick(gh_shape(w, pr), args), args)
    if args[:1] == ["api"]:
        target = positional(args[1:])
        data = rest(w, prs, target[0]) if target else None
        if data is None:
            sys.stderr.write("gh: Not Found (HTTP 404)\n")
            return 1
        emit(data, args)
    sys.stderr.write("fake gh: unsupported call: gh %s\n" % " ".join(args))
    return 1


if __name__ == "__main__":
    sys.exit(main())
