#!/usr/bin/env python3
"""Serve the Plan View for one project.

    python3 serve-plan.py <project-root> [--port N]

Serves `plan-view.html` from this folder and every file under
`<project-root>/plan/`, and prints the URL to open, for example
`http://127.0.0.1:8765/plan-view.html`. Add `?plan=plan/plan-2.md` (a path
relative to the project root) to show a plan or Sub-plan.

It also serves `/show-plan.html?plan=12`, one page that follows plan 12, its
demos, sketches and Sub-plans live, fed by `/show-plan.json?plan=12`.

If serve-plan.py already serves this project on the port, it prints the same
URL and exits. If anything else holds the port, it uses the next free one.
Python 3 standard library only.
"""

import argparse
import http.server
import json
import mimetypes
import os
import re
import socket
import sys
import urllib.parse
import urllib.request
from pathlib import Path

HOST = "127.0.0.1"
DEFAULT_PORT = 8765
PORT_TRIES = 20
TOOL_DIR = os.path.dirname(os.path.realpath(__file__))
VIEW_FILE = "plan-view.html"
PROBE_PATH = "/__serve-plan__"
TOOL_NAME = "serve-plan"
PROTOCOL = 2
SHOW_FILE = "show-plan.html"
CONTENTS_PATH = "/show-plan.json"

mimetypes.add_type("text/markdown", ".md")
mimetypes.add_type("video/webm", ".webm")
mimetypes.add_type("image/svg+xml", ".svg")


def natural(path):
    """Sort key that puts task-10 after task-9."""
    return [(0, int(part), "") if part.isdigit() else (1, 0, part) for part in re.split(r"(\d+)", str(path)) if part]


def read(path):
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def heading(path):
    """The file's title, without its `Plan:` or `Sub-plan:` label."""
    match = re.search(r"^# +(.+)$", read(path), re.M)
    if not match:
        return path.stem
    return re.sub(r"^(Plan|Sub-plan): *", "", match.group(1)).replace("`", "").strip()


def is_spec(path):
    return path.name.endswith(".spec.md")


def demo_name(path):
    """`02-tree.slides.html` and `02-tree.spec.md` are both the demo `02-tree`."""
    return re.sub(r"(\.slides|\.spec)?\.[^.]+$", "", path.name)


def demo_links(folder):
    """(path, label, is_sub) for every file of a demos folder: each demo, then its spec and extra files."""
    files = [f for f in folder.rglob("*") if f.is_file() and not f.name.startswith(".")]
    groups = {}
    for file in sorted((f for f in files if f.parent == folder), key=natural):
        groups.setdefault(demo_name(file), []).append(file)
    for name, members in groups.items():
        members.sort(key=is_spec)
        for position, file in enumerate(members):
            if position == 0:
                kind = " (spec)" if is_spec(file) else " (video)" if file.suffix in (".webm", ".mp4") else ""
                yield file, name + kind, False
            else:
                yield file, "its spec" if is_spec(file) else file.name, True
    for file in sorted((f for f in files if f.parent != folder), key=natural):
        yield file, str(file.relative_to(folder)), True


def sections(project, number):
    """[(heading, [(path, label, is_sub)])] for everything the page lists."""
    plan = project / "plan" / ("plan-%d.md" % number)
    folder = plan.with_suffix("")
    demos_folder = folder / "demos"
    demos = list(demo_links(demos_folder))
    sketches = [d for d in demos if d[0].relative_to(demos_folder).parts[0].startswith("sketch-")]
    demos = [d for d in demos if d not in sketches]
    result = [("Plan", [(plan, "Plan %d: %s" % (number, heading(plan)), False)])]
    if demos:
        result.append(("Plan demos", demos))
    if sketches:
        result.append(("Sketches", sketches))
    tasks = (f for f in folder.glob("task-*.md") if re.fullmatch(r"task-\d+", f.stem))
    for task in sorted(tasks, key=natural):
        links = [(task, "Sub-plan", False), *demo_links(folder / (task.stem + "-demos"))]
        text = read(task)
        links += [(f, "uses " + f.name, True) for f, _, _ in demos
                  if not is_spec(f) and f.relative_to(project).as_posix() in text]
        result.append(("%d.%s %s" % (number, task.stem[5:], heading(task)), links))
    return result


def contents(project_root, number):
    """What show-plan.html lists for a plan, or None when there is no such plan. `version` changes when the file does."""
    project = Path(project_root)
    if not (project / "plan" / ("plan-%d.md" % number)).is_file():
        return None
    found = sections(project, number)
    result = []
    for title, links in found:
        entries = []
        for path, label, is_sub in links:
            try:
                info = path.stat()
            except OSError:
                continue
            relative = path.relative_to(project).as_posix()
            url = ("/%s?plan=" % VIEW_FILE if path.suffix == ".md" else "/") + urllib.parse.quote(relative)
            entries.append({"path": relative, "url": url, "label": label, "sub": is_sub,
                            "version": "%d-%d" % (info.st_mtime_ns, info.st_size)})
        if entries:
            result.append({"heading": title, "links": entries})
    return {"title": found[0][1][0][1], "sections": result}


def view_url(port):
    return "http://%s:%d/%s" % (HOST, port, VIEW_FILE)


def make_handler(project_root):
    plan_root = os.path.realpath(os.path.join(project_root, "plan"))

    class PlanViewHandler(http.server.BaseHTTPRequestHandler):
        server_version = "serve-plan"

        def log_message(self, fmt, *args):
            pass

        def do_GET(self):
            self.respond(send_body=True)

        def do_HEAD(self):
            self.respond(send_body=False)

        def respond(self, send_body):
            path = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path)
            if path == PROBE_PATH:
                body = json.dumps({"tool": TOOL_NAME, "protocol": PROTOCOL, "pid": os.getpid(),
                                   "root": os.path.realpath(project_root)})
                return self.send(200, "application/json", body.encode("utf-8"), send_body)
            if path == CONTENTS_PATH:
                return self.send_contents(urllib.parse.urlsplit(self.path).query, send_body)
            if path in ("/", "/index.html"):
                self.send_response(302)
                self.send_header("Location", "/" + VIEW_FILE)
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            if path in ("/" + VIEW_FILE, "/" + SHOW_FILE):
                return self.send_file(os.path.join(TOOL_DIR, path[1:]), send_body)
            if path.startswith("/plan/"):
                target = os.path.realpath(os.path.join(plan_root, path[len("/plan/"):]))
                if target.startswith(plan_root + os.sep) and os.path.isfile(target):
                    return self.send_file(target, send_body)
            self.send(404, "text/plain; charset=utf-8", b"Not found\n", send_body)

        def send_contents(self, query, send_body):
            number = urllib.parse.parse_qs(query).get("plan", [""])[0]
            if not re.fullmatch(r"\d{1,9}", number):
                return self.send(404, "text/plain; charset=utf-8", b"Not found\n", send_body)
            try:
                data = contents(project_root, int(number))
            except OSError:
                return self.send(503, "text/plain; charset=utf-8", b"Files are changing, try again\n", send_body)
            if data is None:
                return self.send(404, "text/plain; charset=utf-8", b"Not found\n", send_body)
            self.send(200, "application/json", json.dumps(data).encode("utf-8"), send_body)

        def send_file(self, file_path, send_body):
            try:
                with open(file_path, "rb") as handle:
                    data = handle.read()
            except OSError:
                return self.send(404, "text/plain; charset=utf-8", b"Not found\n", send_body)
            kind = mimetypes.guess_type(file_path)[0] or "application/octet-stream"
            if kind.startswith("text/") or kind in ("application/javascript", "image/svg+xml"):
                kind += "; charset=utf-8"
            self.send(200, kind, data, send_body)

        def send(self, status, kind, data, send_body):
            self.send_response(status)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            if send_body:
                self.wfile.write(data)

    return PlanViewHandler


def port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.5)
        return sock.connect_ex((HOST, port)) == 0


def serves_this_project(port, project_root):
    """True when serve-plan.py already serves `project_root` on `port`."""
    try:
        with urllib.request.urlopen("http://%s:%d%s" % (HOST, port, PROBE_PATH), timeout=1) as reply:
            info = json.loads(reply.read().decode("utf-8"))
    except Exception:
        return False
    return info.get("tool") == TOOL_NAME and info.get("protocol") == PROTOCOL and info.get("root") == os.path.realpath(project_root)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Serve the Plan View for one project.")
    parser.add_argument("project_root", help="the project folder that holds plan/")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="port to serve on (default %d)" % DEFAULT_PORT)
    args = parser.parse_args(argv)

    project_root = os.path.realpath(args.project_root)
    if not os.path.isdir(os.path.join(project_root, "plan")):
        print("serve-plan: no plan/ folder in %s" % project_root, file=sys.stderr)
        return 2

    handler = make_handler(project_root)
    for port in range(args.port, args.port + PORT_TRIES):
        if port_in_use(port):
            if serves_this_project(port, project_root):
                print(view_url(port), flush=True)
                return 0
            print("serve-plan: port %d is used by another program, trying %d" % (port, port + 1),
                  file=sys.stderr, flush=True)
            continue
        try:
            server = http.server.ThreadingHTTPServer((HOST, port), handler)
        except OSError:
            print("serve-plan: cannot bind port %d, trying %d" % (port, port + 1), file=sys.stderr, flush=True)
            continue
        print(view_url(port), flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            server.server_close()
        return 0

    print("serve-plan: no free port in %d-%d" % (args.port, args.port + PORT_TRIES - 1), file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
