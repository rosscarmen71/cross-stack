#!/usr/bin/env python3
"""Serve surveys for editing, and save every edit into the survey's own file.

    python3 serve-survey.py <path to a survey> [--read] [--port N] [--no-open]

Opens the survey in the browser, ready to edit, and prints its URL as the first
line, for example `http://127.0.0.1:8785/edit?path=...&token=...`. With --read it
opens the survey's read link instead, `/read?path=...&key=...`: the email only, as
the people it goes to will read it, kept in step with its file. One server
serves every survey: when one is already running it prints a URL on that server
and exits, so the server is started once and left running. Ctrl-C stops it.

What it allows:
  - It answers only on 127.0.0.1, and only to requests whose Host is that
    address (or localhost) and its port.
  - It makes a new secret token each time it starts. Opening a survey and
    saving one both need the token, which is in the URL it prints.
  - It reads and writes only `.html` files directly inside a folder named
    `survey`, given by absolute path, and only files that already exist.
  - A save replaces only the `const SURVEY=...;` statement of the file and
    leaves every other byte. It writes a temporary file beside it and renames
    it over the old one, so a file is never half-written.
  - Every answer about a survey carries its version (a hash of the file). A
    save names the version it was made from, and is refused when the file has
    changed since; the refusal carries the file's new content, so the tab can
    put its own changes back on top and save again. Open tabs ask about once a
    second whether the file changed (`/api/load`).
  - A read link never saves and never writes a file. Its key is not the token:
    it is made from the token and the survey's path, so it opens, and tells about,
    that one file only, and every save sent with a key is refused. A read link
    may show any `.html` survey file, in a survey/ folder or not. The page is
    the current template with the file's SURVEY CONTENT block put in, in memory,
    so a survey from an older editor reads the same way.

The running server's port, token and process id are kept in a file only this
user can read (see `state_file`), so a second run can find it.
Python 3 standard library only.
"""

import argparse
import hashlib
import hmac
import http.server
import json
import os
import re
import secrets
import signal
import socket
import sys
import tempfile
import threading
import urllib.parse
import urllib.request
import webbrowser
from pathlib import Path

HOST = "127.0.0.1"
DEFAULT_PORT = 8785
PORT_TRIES = 20
TOOL_NAME = "serve-survey"
PROTOCOL = 3
PROBE_PATH = "/__serve-survey__"
EDIT_PATH = "/edit"
READ_PATH = "/read"
TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "survey.html"
MAX_BODY = 64 * 1024 * 1024
SURVEY_START = re.compile(r"^const SURVEY\s*=", re.M)
BLOCK_START = re.compile(r"/\*\s*=+\s*SURVEY CONTENT\b[^\n]*?\*/[^\n]*\n?")
BLOCK_END = re.compile(r"/\*\s*=+\s*END OF SURVEY CONTENT\s*=+\s*\*/")
SENT_LINE = re.compile(r"//\s*Sent:\s*(\d{4}-\d{2}-\d{2})\b")
STORE_KEY = re.compile(r"^[ \t]*const STORE_KEY\s*=", re.M)


def state_file():
    """Where the running server's port, token and process id are kept, per user."""
    if os.name == "nt":
        base = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    else:
        base = os.environ.get("XDG_STATE_HOME") or str(Path.home() / ".local" / "state")
    return Path(base) / "cross-survey" / "server.json"


def path_shape_problem(raw):
    """Why `raw` is not a path a survey may have, or None when it is. Does not look for the file."""
    if not isinstance(raw, str) or not raw:
        return "no survey path given"
    path = Path(raw)
    if not path.is_absolute() or ".." in path.parts:
        return "the survey path must be absolute, with no '..' in it: %s" % raw
    for candidate in (path, Path(os.path.realpath(path))):
        if candidate.suffix.lower() != ".html" or candidate.parent.name != "survey":
            return "only .html files directly inside a survey/ folder can be edited: %s" % raw
    return None


def survey_path_problem(raw):
    """Why `raw` may not be served or saved, or None when it may."""
    problem = path_shape_problem(raw)
    if problem is None and not Path(raw).is_file():
        problem = "no such survey: %s" % raw
    return problem


def read_path_problem(raw):
    """Why `raw` may not be shown through a read link, or None when it may. Reads the file."""
    if not isinstance(raw, str) or not raw:
        return "no survey path given"
    path = Path(raw)
    if not path.is_absolute() or ".." in path.parts:
        return "the survey path must be absolute, with no '..' in it: %s" % raw
    if path.suffix.lower() != ".html":
        return "%s isn't a survey: a survey is an .html file" % raw
    try:
        with open(raw, "rb") as handle:
            text = as_text(handle.read())
    except FileNotFoundError:
        return "no such survey: %s" % raw
    except (OSError, ValueError):
        return "%s isn't a survey: it can't be read as text" % raw
    if content_block(text) is None:
        return "%s isn't a survey: it has no survey content in it" % raw
    return None


def read_key(token, path):
    """The key of the read link for `path`: made from the token, good for that one path, never the token itself."""
    return hmac.new(token.encode("utf-8"), b"read\0" + str(path).encode("utf-8"), hashlib.sha256).hexdigest()


def survey_name(raw):
    """The survey's name as edit-survey takes it: its file name without `.html`."""
    name = Path(str(raw or "")).name
    return name[:-5] if name.lower().endswith(".html") else name


def statement_end(text, start):
    """The index just after the `;` that ends the JavaScript statement starting at `start`, or -1.

    Skips strings, template literals (with `${...}` inside) and comments, and counts
    brackets, so a `;` inside the survey's text does not end it. Regular expression
    literals are not understood; the SURVEY statement holds none.
    """
    end, _ = _scan(text, start, ";")
    return end


def _scan(text, i, stop):
    depth = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c in "'\"":
            i = _skip_quoted(text, i, c)
        elif c == "`":
            i = _skip_template(text, i)
        elif text.startswith("//", i):
            i = text.find("\n", i)
        elif text.startswith("/*", i):
            i = text.find("*/", i + 2)
            i = -1 if i < 0 else i + 2
        else:
            if c in "([{":
                depth += 1
            elif c in ")]}":
                if depth == 0 and c == stop:
                    return i + 1, depth
                depth -= 1
            elif c == stop and depth == 0:
                return i + 1, depth
            i += 1
        if i < 0:
            return -1, depth
    return -1, depth


def _skip_quoted(text, i, quote):
    i += 1
    while i < len(text):
        if text[i] == "\\":
            i += 2
        elif text[i] == quote:
            return i + 1
        elif text[i] == "\n":
            return -1
        else:
            i += 1
    return -1


def _skip_template(text, i):
    i += 1
    while i < len(text):
        if text[i] == "\\":
            i += 2
        elif text[i] == "`":
            return i + 1
        elif text.startswith("${", i):
            i, _ = _scan(text, i + 2, "}")
            if i < 0:
                return -1
        else:
            i += 1
    return -1


def survey_statement(survey):
    """`const SURVEY=<json>;`, safe inside a <script> element."""
    data = json.dumps(survey, ensure_ascii=False, indent=1)
    data = data.replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return "const SURVEY=" + data + ";"


def replace_survey(text, survey):
    """`text` with only its `const SURVEY=...;` statement replaced. Raises ValueError if it has not exactly one."""
    found = list(SURVEY_START.finditer(text))
    if len(found) != 1:
        raise ValueError("the file has %d `const SURVEY=` statements, not 1" % len(found))
    start = found[0].start()
    end = statement_end(text, found[0].end())
    if end < 0:
        raise ValueError("the `const SURVEY=` statement has no end")
    return text[:start] + survey_statement(survey) + text[end:]


def write_atomically(path, data):
    """Write `data` to `path` through a temporary file beside it, renamed over it at the end."""
    folder = os.path.dirname(path)
    handle, temporary = tempfile.mkstemp(prefix="." + os.path.basename(path) + ".", suffix=".tmp", dir=folder)
    try:
        with os.fdopen(handle, "wb") as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        try:
            os.chmod(temporary, os.stat(path).st_mode & 0o7777)
        except OSError:
            pass
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def version_of(data):
    return hashlib.sha256(data).hexdigest()


def as_text(data):
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError("the survey file is not UTF-8 text")


def content_block(text):
    """The script a tab runs to load the survey's content: the SURVEY CONTENT block, or else the SURVEY statement alone."""
    start = BLOCK_START.search(text)
    end = BLOCK_END.search(text, start.end()) if start else None
    if start and end:
        return text[start.end():end.start()]
    found = list(SURVEY_START.finditer(text))
    if len(found) == 1:
        stop = statement_end(text, found[0].end())
        if stop > 0:
            return text[found[0].start():stop]
    return None


def sent_date(block):
    """The date of the `// Sent: <YYYY-MM-DD>` line that opens the content block, or None."""
    for line in (block or "").splitlines():
        if line.strip():
            found = SENT_LINE.match(line.strip())
            return found.group(1) if found else None
    return None


def describe(data, with_block, read=False):
    """What a tab is told about a survey file's bytes: its version and Sent date, and, if asked, its content.

    A read view is also told whether the block is from the old editor (it has STORE_KEY).
    """
    try:
        text = as_text(data)
    except ValueError:
        text = ""
    block = content_block(text)
    answer = {"ok": True, "version": version_of(data), "sent": sent_date(block)}
    if read:
        answer["old"] = bool(block and STORE_KEY.search(block))
    if with_block:
        answer["block"] = block
    return answer


def read_page(data, path):
    """The read view of the survey file's bytes: the current template with the file's content block in it.

    Made in memory; nothing is written. Raises ValueError if the template or the file has no content block.
    """
    block = content_block(as_text(data))
    if block is None:
        raise ValueError("the file has no survey content in it")
    with open(str(TEMPLATE), "rb") as handle:
        template = as_text(handle.read())
    start = BLOCK_START.search(template)
    end = BLOCK_END.search(template, start.end()) if start else None
    if not (start and end):
        raise ValueError("the survey template has no SURVEY CONTENT block")
    view = {"mode": "read", "name": survey_name(path), "old": bool(STORE_KEY.search(block))}
    view = json.dumps(view).replace("<", "\\u003c")
    page = template[:start.end()] + block + template[end.start():]
    return page.replace("<head>", "<head>\n<script>window.SURVEY_READ=" + view + ";</script>", 1).encode("utf-8")


def save_survey(path, survey, version=None):
    """Replace the SURVEY statement of the survey file at `path`.

    Returns the bytes written, or, when `version` is given and the file is no longer
    that version, None and the file's bytes as they are. Raises ValueError for a
    file it cannot change.
    """
    with open(path, "rb") as handle:
        data = handle.read()
    if version is not None and version != version_of(data):
        return None, data
    new = replace_survey(as_text(data), survey).encode("utf-8")
    write_atomically(path, new)
    return new, data


def valid_survey(survey):
    return (isinstance(survey, dict) and isinstance(survey.get("items"), list)
            and isinstance(survey.get("subject", ""), str)
            and all(isinstance(item, dict) for item in survey["items"]))


def edit_url(port, token, path):
    query = urllib.parse.urlencode({"path": str(path), "token": token})
    return "http://%s:%d%s?%s" % (HOST, port, EDIT_PATH, query)


def read_url(port, token, path):
    query = urllib.parse.urlencode({"path": str(path), "key": read_key(token, path)})
    return "http://%s:%d%s?%s" % (HOST, port, READ_PATH, query)


def make_handler(token, port_holder):
    lock = threading.Lock()
    last_save = {}

    class SurveyHandler(http.server.BaseHTTPRequestHandler):
        server_version = TOOL_NAME

        def log_message(self, fmt, *args):
            pass

        def host_ok(self):
            port = port_holder[0]
            return self.headers.get("Host", "") in ("%s:%d" % (HOST, port), "localhost:%d" % port)

        def origin_ok(self):
            origin = self.headers.get("Origin")
            port = port_holder[0]
            return origin is None or origin in ("http://%s:%d" % (HOST, port), "http://localhost:%d" % port)

        def token_ok(self, given):
            return isinstance(given, str) and hmac.compare_digest(given.encode("utf-8"), token.encode("utf-8"))

        def key_ok(self, given, path):
            return (isinstance(given, str) and isinstance(path, str)
                    and hmac.compare_digest(given.encode("utf-8"), read_key(token, path).encode("utf-8")))

        def get_read(self, query):
            path = query.get("path", [""])[0]
            if not self.key_ok(query.get("key", [""])[0], path):
                return self.send_text(403, "This link is from an older survey server. Run read-survey %s to open it again.\n" % survey_name(path))
            problem = read_path_problem(path)
            if problem:
                return self.send_text(404, problem + "\n")
            try:
                with open(path, "rb") as handle:
                    page = read_page(handle.read(), path)
            except OSError as error:
                return self.send_text(404, "cannot read the survey: %s\n" % error)
            except ValueError as error:
                return self.send_text(500, "cannot show the survey: %s\n" % error)
            self.send(200, "text/html; charset=utf-8", page)

        def post_read(self, path, body):
            """Answer a read view's /api/hello or /api/load. A read view never saves."""
            if path == "/api/save":
                return self.reply(403, {"error": "this is a read-only view: it cannot save", "read_only": True})
            if not self.key_ok(body.get("key"), body.get("path")):
                return self.reply(403, {"error": "this tab is from an older survey server. Run read-survey %s to open it again." % survey_name(body.get("path")), "stale_token": True})
            try:
                with open(body["path"], "rb") as handle:
                    data = handle.read()
            except OSError:
                return self.reply(404, {"error": "the survey's file is gone", "gone": True})
            known = body.get("version")
            self.reply(200, describe(data, path == "/api/hello" or known != version_of(data), read=True))

        def do_GET(self):
            if not self.host_ok():
                return self.reply(403, {"error": "wrong host"})
            parts = urllib.parse.urlsplit(self.path)
            if parts.path == PROBE_PATH:
                return self.reply(200, {"tool": TOOL_NAME, "protocol": PROTOCOL, "pid": os.getpid()})
            if parts.path == READ_PATH:
                return self.get_read(urllib.parse.parse_qs(parts.query))
            if parts.path != EDIT_PATH:
                return self.reply(404, {"error": "not found"})
            query = urllib.parse.parse_qs(parts.query)
            path = query.get("path", [""])[0]
            if not self.token_ok(query.get("token", [""])[0]):
                return self.send_text(403, "This link is from an older survey server. Run edit-survey %s to open it again.\n" % survey_name(path))
            problem = survey_path_problem(path)
            if problem:
                return self.send_text(404, problem + "\n")
            try:
                with open(path, "rb") as handle:
                    data = handle.read()
            except OSError as error:
                return self.send_text(404, "cannot read the survey: %s\n" % error)
            self.send(200, "text/html; charset=utf-8", data)

        def do_POST(self):
            if not self.host_ok() or not self.origin_ok():
                return self.reply(403, {"error": "wrong host"})
            path = urllib.parse.urlsplit(self.path).path
            if path not in ("/api/hello", "/api/load", "/api/save"):
                return self.reply(404, {"error": "not found"})
            try:
                length = int(self.headers.get("Content-Length", ""))
            except ValueError:
                return self.reply(411, {"error": "no length"})
            if length < 0 or length > MAX_BODY:
                return self.reply(413, {"error": "the survey is too big to save"})
            try:
                body = json.loads(self.rfile.read(length).decode("utf-8"))
            except (UnicodeDecodeError, ValueError):
                return self.reply(400, {"error": "not JSON"})
            if isinstance(body, dict) and "key" in body:
                return self.post_read(path, body)
            if not isinstance(body, dict) or not self.token_ok(body.get("token")):
                return self.reply(403, {"error": "this tab is from an older survey server. Run edit-survey %s to open it again." % survey_name(body.get("path") if isinstance(body, dict) else ""), "stale_token": True})
            problem = path_shape_problem(body.get("path"))
            if problem:
                return self.reply(400, {"error": problem})
            if not os.path.isfile(body["path"]):
                return self.reply(404, {"error": "the survey's file is gone", "gone": True})
            if path in ("/api/hello", "/api/load"):
                try:
                    with open(body["path"], "rb") as handle:
                        data = handle.read()
                except OSError:
                    return self.reply(404, {"error": "the survey's file is gone", "gone": True})
                known = body.get("version")
                return self.reply(200, describe(data, path == "/api/hello" or known != version_of(data)))
            if not valid_survey(body.get("survey")):
                return self.reply(400, {"error": "that is not a survey"})
            version = body.get("version")
            if version is not None and not isinstance(version, str):
                return self.reply(400, {"error": "the version must be text"})
            key = os.path.realpath(body["path"])
            order = (str(body.get("session", "")), body.get("seq") if isinstance(body.get("seq"), int) else 0)
            with lock:
                previous = last_save.get(key)
                if previous and previous[0] == order[0] and previous[1] >= order[1]:
                    return self.reply(200, {"ok": True, "skipped": "older than the last save"})
                try:
                    written, now = save_survey(body["path"], body["survey"], version)
                except ValueError as error:
                    return self.reply(409, {"error": str(error)})
                except FileNotFoundError:
                    return self.reply(404, {"error": "the survey's file is gone", "gone": True})
                except OSError as error:
                    return self.reply(500, {"error": "cannot write the survey: %s" % error.strerror})
                if written is None:
                    answer = describe(now, True)
                    answer.update(ok=False, stale=True, error="the survey's file changed since this tab loaded it")
                    return self.reply(409, answer)
                last_save[key] = order
            self.reply(200, {"ok": True, "version": version_of(written)})

        def reply(self, status, data):
            self.send(status, "application/json", json.dumps(data).encode("utf-8"))

        def send_text(self, status, text):
            self.send(status, "text/plain; charset=utf-8", text.encode("utf-8"))

        def send(self, status, kind, data):
            self.send_response(status)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(data)

    return SurveyHandler


def read_state():
    try:
        state = json.loads(state_file().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not (isinstance(state, dict) and isinstance(state.get("port"), int)
            and isinstance(state.get("token"), str) and isinstance(state.get("pid"), int)):
        return None
    return state


def write_state(state):
    path = state_file()
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    handle, temporary = tempfile.mkstemp(prefix=".server.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            json.dump(state, out)
        os.chmod(temporary, 0o600)
        os.replace(temporary, str(path))
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def forget_state(pid):
    state = read_state()
    if state and state["pid"] == pid:
        try:
            state_file().unlink()
        except OSError:
            pass


def running_server():
    """(port, token) of the serve-survey that is running for this user, or None."""
    state = read_state()
    if state is None:
        return None
    try:
        with urllib.request.urlopen("http://%s:%d%s" % (HOST, state["port"], PROBE_PATH), timeout=1) as reply:
            info = json.loads(reply.read().decode("utf-8"))
    except Exception:
        return None
    if info.get("tool") == TOOL_NAME and info.get("protocol") == PROTOCOL and info.get("pid") == state["pid"]:
        return state["port"], state["token"]
    return None


def port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.5)
        return sock.connect_ex((HOST, port)) == 0


def stop_on_signal(signum, frame):
    raise KeyboardInterrupt


def show(url, open_it):
    print(url, flush=True)
    if open_it and not webbrowser.open(url):
        print("serve-survey: could not open a browser. Open this address in one:\n  %s" % url, file=sys.stderr, flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="serve-survey", description="Serve a survey for editing; every edit is saved into its file.")
    parser.add_argument("survey", help="a survey file: an .html file directly inside a survey/ folder (with --read, any survey file)")
    parser.add_argument("--read", action="store_true", help="open the survey's read link, which shows the email only and never saves")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="the first port to try (default %d)" % DEFAULT_PORT)
    parser.add_argument("--no-open", action="store_true", help="print the survey's URL, but do not open a browser")
    args = parser.parse_args(argv)

    survey = os.path.abspath(args.survey)
    problem = read_path_problem(survey) if args.read else survey_path_problem(survey)
    if problem:
        print("serve-survey: " + problem, file=sys.stderr)
        return 2
    url_for = read_url if args.read else edit_url

    running = running_server()
    if running:
        show(url_for(running[0], running[1], survey), not args.no_open)
        return 0

    token = secrets.token_urlsafe(32)
    port_holder = [0]
    handler = make_handler(token, port_holder)
    for port in range(args.port, args.port + PORT_TRIES):
        if port_in_use(port):
            continue
        try:
            server = http.server.ThreadingHTTPServer((HOST, port), handler)
        except OSError:
            continue
        port_holder[0] = port
        pid = os.getpid()
        signal.signal(signal.SIGTERM, stop_on_signal)
        try:
            write_state({"port": port, "token": token, "pid": pid})
            show(url_for(port, token, survey), not args.no_open)
            print("serve-survey: serving surveys on %s:%d. Press Ctrl-C to stop." % (HOST, port), file=sys.stderr, flush=True)
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            server.server_close()
            forget_state(pid)
        return 0

    print("serve-survey: no free port in %d-%d" % (args.port, args.port + PORT_TRIES - 1), file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
