#!/usr/bin/env python3
"""Serve the Plan View for one project.

    python3 serve-plan.py <project-root> [--port N]

Serves `plan-view.html` from this folder and every file under
`<project-root>/plan/`, and prints the URL to open, for example
`http://127.0.0.1:8765/plan-view.html`. Add `?plan=plan/plan-2.md` (a path
relative to the project root) to show a plan or Sub-plan.

If serve-plan.py already serves this project on the port, it prints the same
URL and exits. If anything else holds the port, it uses the next free one.
Python 3 standard library only.
"""

import argparse
import http.server
import json
import mimetypes
import os
import socket
import sys
import urllib.parse
import urllib.request

HOST = "127.0.0.1"
DEFAULT_PORT = 8765
PORT_TRIES = 20
TOOL_DIR = os.path.dirname(os.path.realpath(__file__))
VIEW_FILE = "plan-view.html"
PROBE_PATH = "/__serve-plan__"
TOOL_NAME = "serve-plan"

mimetypes.add_type("text/markdown", ".md")
mimetypes.add_type("video/webm", ".webm")
mimetypes.add_type("image/svg+xml", ".svg")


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
                body = json.dumps({"tool": TOOL_NAME, "root": os.path.realpath(project_root)})
                return self.send(200, "application/json", body.encode("utf-8"), send_body)
            if path in ("/", "/index.html"):
                self.send_response(302)
                self.send_header("Location", "/" + VIEW_FILE)
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            if path == "/" + VIEW_FILE:
                return self.send_file(os.path.join(TOOL_DIR, VIEW_FILE), send_body)
            if path.startswith("/plan/"):
                target = os.path.realpath(os.path.join(plan_root, path[len("/plan/"):]))
                if target.startswith(plan_root + os.sep) and os.path.isfile(target):
                    return self.send_file(target, send_body)
            self.send(404, "text/plain; charset=utf-8", b"Not found\n", send_body)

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
    return info.get("tool") == TOOL_NAME and info.get("root") == os.path.realpath(project_root)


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
