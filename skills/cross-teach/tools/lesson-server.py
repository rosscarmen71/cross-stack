#!/usr/bin/env python3
"""Serve a teaching workspace so its lessons take comments.

    python3 lesson-server.py <workspace> [--port N] [--open lessons/0001-x.html]

Serves every file under <workspace> and adds `comments.js`, from this folder,
to each HTML page. On a page the learner highlights a sentence, or clicks a
block, or asks a general question. Each comment starts a headless `claude -p`
in the workspace at once, in the background, and its answer (text, drawn
visuals, sources) appears in the comment's thread while the learner reads on.
The learner can add an answer, or chosen parts of it, into the lesson page.

Threads are kept in `<workspace>/comments/`, one JSON file per page, with
which parts were added into the lesson, so both are still there on the next
visit and the teacher can read what confused the learner.

If lesson-server.py already serves this workspace on the port, it prints the
same URL and exits. If anything else holds the port, it uses the next free
one. Python 3 standard library only. Needs the `claude` command.
"""

import argparse
import base64
import http.server
import json
import mimetypes
import os
import re
import shutil
import socket
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
import uuid
import webbrowser
from pathlib import Path

HOST = "127.0.0.1"
DEFAULT_PORT = 8790
PORT_TRIES = 20
TOOL_DIR = Path(os.path.realpath(__file__)).parent
TOOL_NAME = "lesson-server"
API = "/__teach__/"
NOTE_LIMIT = 200000
PICTURE_LIMIT = 20 * 1024 * 1024
PICTURES = (("png", (b"\x89PNG\r\n\x1a\n",)), ("jpg", (b"\xff\xd8\xff",)), ("gif", (b"GIF87a", b"GIF89a")), ("webp", (b"RIFF",)))
SCRIPT_TAG = '<script src="/__teach__/comments.js" defer></script>'
ANSWER_TOOLS = ["Read", "Glob", "Grep", "WebSearch", "WebFetch"]
ANSWER_TIMEOUT = 15 * 60

TEACHER = """You are the teacher of this course. The learner left a comment on a lesson page while reading it, and is reading on while you answer. The current directory is the teaching workspace.

Before you answer, read the lesson page the comment names, and `MISSION.md`, `NOTES.md`, the shared stylesheet in `./assets/` and any glossary in `./reference/` when they exist.

How to answer:
- Answer exactly what was asked, about exactly the words they highlighted. Give the plain answer first, in one or two short sentences of everyday words. Then stop, or add only what the answer needs.
- The learner learns by seeing. Give every idea in your answer its own visual, drawn for this exact point, directly under the sentence it shows. Draw a change or a process as several frames side by side, or animate it. Draw an analogy beside the real thing it stands for. Plot a relationship between numbers as a graph. Go sentence by sentence: any sentence or pair of sentences that a picture could show gets one, even when later sentences say more about it, and even when the visuals get a little repetitive. Leave the visual out only when there is nothing to picture, such as "where is that link?".
- When they ask for a visual, the visual is the answer and the text is its caption.
- Wrap every measurement, the number with its unit, in `<span class="m">`. Wrap every formula in `<span class="f">`. Give an important formula its own block: `<div class="formula"><div class="eq">...</div><dl><dt>symbol</dt><dd>what it is, with its unit</dd></dl></div>`. When a claim rests on a formula, show the formula.
- Wrap the whole passage that talks about one formula, the sentences that lead into it, the formula and the sentences that explain it, in `<div class="about-formula">`. The whole passage gets one purple background, so the learner sees where the talk about that formula starts and ends.
- Make each top-level part of your reply (a paragraph, a figure with its caption, a formula passage) able to stand on its own, because the learner may add single parts of it into the lesson.
- Never trust your memory for a fact. Check it in the sources in `RESOURCES.md` or on the web, and link the source with `<a href>`. Only link a URL you opened in this run. When they ask for something to read or watch, find it.
- Use the course's glossary words the way the course uses them.
- Change no files.

Your whole reply is one HTML fragment that goes straight into the comment thread, which is about 380 pixels wide:
- No markdown, no code fences, no `<html>`, `<script>` or `<style>`, no event handlers, no images from the web.
- Use `p`, `ul`, `ol`, `li`, `strong`, `em`, `a`, `code`, `sup`, `sub`, `table`, `figure`, `figcaption`, and inline `svg`.
- Each visual is `<figure><svg viewBox="0 0 360 H">...</svg><figcaption>...</figcaption></figure>`. Give the `svg` no width or height. Keep text in it at `font-size` 12 or more, and label what is drawn. `<animate>` and `<animateTransform>` are fine.
- Use the stylesheet's colours through its CSS variables, such as `fill="var(--full)"`, so the visual matches the lesson.
"""


GRILL_SKILL = Path.home() / ".claude" / "skills" / "grill_me" / "SKILL.md"
GRILL_FALLBACK = """Ask one question at a time and wait for the answer. Look up what you can instead of asking. Push back on vague answers and ask follow-ups until the answer is concrete."""
GRILL = """The learner pressed "I'm confused by this". Do not explain yet. First interview them, the way the grill_me skill below says, until you know exactly what they do not understand and what they want the answer to explain. Here the thing being grilled is not a plan: it is the learner's understanding of this passage.

<grill_me>
%s
</grill_me>

How that works in this thread:
- Read the lesson page, and the learner's earlier comments in `./comments/` and any `./learning-records/`, before you ask anything. Never ask what those already tell you.
- Each reply of yours is either one question or the final answer, never both.
- A question starts with a line that says only QUESTION. After it comes a short HTML fragment: the one question, in everyday words, about one thing. Where it helps, quote the exact word or step you are asking about, or show a small picture and ask which part loses them. Then give two to four likely answers they can press, as `<ul class="choices"><li>...</li></ul>`, each a few words written as the learner would say it. They can also type their own.
- Narrow it down: which word, which step, which picture, what they expected instead, what they already know. When an answer is vague, ask again more sharply.
- Stop as soon as you could say in one sentence exactly what they are missing. That is usually after two to four questions. If they ask you to just answer, answer.
- The final answer has no QUESTION line. It is the normal reply described in your instructions, aimed exactly at what the interview found, and it opens with one sentence that says what you understood their confusion to be."""


def grill_rules():
    try:
        text = GRILL_SKILL.read_text("utf-8")
        text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S).strip()
    except OSError:
        text = ""
    return GRILL % (text or GRILL_FALLBACK)


def log(message):
    sys.stderr.write("[lesson-server] %s\n" % message)
    sys.stderr.flush()


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S")


class Store:
    """Threads and the learner's own notes for every page, in memory and in <workspace>/comments/."""

    def __init__(self, workspace):
        self.workspace = workspace
        self.folder = workspace / "comments"
        self.lock = threading.RLock()
        self.pages = {}
        self.page_notes = {}

    def _file(self, page):
        return self.folder / (re.sub(r"[^A-Za-z0-9._-]+", "__", page) + ".json")

    def threads(self, page):
        with self.lock:
            if page not in self.pages:
                threads, notes = [], []
                path = self._file(page)
                if path.is_file():
                    try:
                        kept = json.loads(path.read_text("utf-8"))
                        threads, notes = kept.get("threads", []), kept.get("notes", [])
                    except (ValueError, OSError):
                        threads, notes = [], []
                self.page_notes[page] = notes
                for thread in threads:
                    if thread.get("status") == "working":
                        thread["status"] = "error"
                        thread["progress"] = "This stopped before it finished. Ask again."
                self.pages[page] = threads
            return self.pages[page]

    def notes(self, page):
        with self.lock:
            self.threads(page)
            return self.page_notes[page]

    def find(self, page, thread_id):
        for thread in self.threads(page):
            if thread["id"] == thread_id:
                return thread
        return None

    def save(self, page):
        with self.lock:
            self.folder.mkdir(exist_ok=True)
            path = self._file(page)
            temp = path.with_suffix(".tmp")
            temp.write_text(json.dumps({"page": page, "threads": self.pages[page], "notes": self.page_notes[page]}, indent=1), "utf-8")
            temp.replace(path)


def progress_for(block):
    """A short line saying what the answer is doing now, from one tool call."""
    name, given = block.get("name", ""), block.get("input", {}) or {}
    if name == "Read":
        return "Reading %s" % os.path.basename(str(given.get("file_path", "the lesson")))
    if name == "WebSearch":
        return "Searching for %s" % str(given.get("query", "sources"))[:70]
    if name == "WebFetch":
        return "Opening %s" % (urllib.parse.urlparse(str(given.get("url", ""))).netloc or "a source")
    if name in ("Grep", "Glob"):
        return "Looking through the course"
    return "Working"


def clean_answer(text):
    text = (text or "").strip()
    fenced = re.match(r"^```[a-zA-Z]*\s*\n(.*)\n```\s*$", text, re.S)
    return fenced.group(1).strip() if fenced else text


def first_prompt(thread, text):
    parts = ["Lesson page: %s" % thread["page"]]
    if thread.get("heading"):
        parts.append("Section: %s" % thread["heading"])
    if thread.get("within"):
        parts.append("The words are in an earlier answer of yours that the learner added into the lesson.")
    if thread.get("quote"):
        parts.append("The learner highlighted these words:\n\"%s\"" % thread["quote"])
    if thread.get("context"):
        parts.append("They sit in this passage:\n\"%s\"" % thread["context"])
    if not thread.get("quote") and not thread.get("context"):
        parts.append("The comment is about the lesson as a whole, not one passage.")
    parts.append("Their comment:\n%s" % text)
    return "\n\n".join(parts)


def answer(store, claude, page, thread_id, prompt):
    """Run one headless Claude for one comment and store what it returns."""
    thread = store.find(page, thread_id)
    command = [claude, "-p", "--output-format", "stream-json", "--verbose",
               "--strict-mcp-config", "--append-system-prompt", TEACHER,
               "--tools", ",".join(ANSWER_TOOLS), "--allowedTools", ",".join(ANSWER_TOOLS)]
    if thread.get("session"):
        command += ["--resume", thread["session"]]
    result, failure = None, ""
    try:
        process = subprocess.Popen(command, cwd=str(store.workspace), stdin=subprocess.PIPE,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        killer = threading.Timer(ANSWER_TIMEOUT, process.kill)
        killer.start()
        process.stdin.write(prompt)
        process.stdin.close()
        for line in process.stdout:
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if event.get("session_id"):
                thread["session"] = event["session_id"]
            if event.get("type") == "assistant":
                for block in event.get("message", {}).get("content", []):
                    if block.get("type") == "tool_use":
                        thread["progress"] = progress_for(block)
                    elif block.get("type") == "text" and block.get("text", "").strip():
                        thread["progress"] = "Writing the answer"
            elif event.get("type") == "result":
                result = event
        process.wait()
        killer.cancel()
        if result is None:
            failure = (process.stderr.read() or "").strip()[-400:] or "Claude returned nothing."
    except OSError as error:
        failure = str(error)
    with store.lock:
        if store.find(page, thread_id) is None:
            return
        if result is not None and not result.get("is_error") and (result.get("result") or "").strip():
            reply = clean_answer(result["result"])
            question = re.match(r"\AQUESTION\b[:.]?\s*", reply) if thread.get("grill") else None
            message = {"role": "teacher", "html": reply[question.end():] if question else reply, "at": now()}
            if question:
                message["ask"] = True
            else:
                thread.pop("grill", None)
            thread["messages"].append(message)
            thread["status"], thread["progress"] = "done", ""
        else:
            detail = failure or str((result or {}).get("result") or "No answer came back.")
            thread["status"], thread["progress"] = "error", detail[:400]
            log("answer failed for %s: %s" % (thread_id, detail[:400]))
        store.save(page)


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "lesson-server"

    def log_message(self, *args):
        pass

    def send_bytes(self, body, content_type, status=200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, value, status=200):
        self.send_bytes(json.dumps(value).encode("utf-8"), "application/json; charset=utf-8", status)

    def page_file(self, page):
        """The workspace file a page path names, or None when it is outside or missing."""
        target = (self.server.workspace / page.lstrip("/")).resolve()
        if self.server.workspace not in target.parents or not target.is_file():
            return None
        return target

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        path = urllib.parse.unquote(url.path)
        query = urllib.parse.parse_qs(url.query)
        if path == API + "probe":
            return self.send_json({"tool": TOOL_NAME, "workspace": str(self.server.workspace)})
        if path == API + "comments.js":
            return self.send_bytes((TOOL_DIR / "comments.js").read_bytes(), "text/javascript; charset=utf-8")
        if path == API + "threads":
            page = (query.get("page") or [""])[0]
            with self.server.store.lock:
                return self.send_json({"threads": self.server.store.threads(page), "notes": self.server.store.notes(page)})
        if path.startswith(API):
            return self.send_json({"error": "not found"}, 404)
        page = path.lstrip("/")
        if (self.server.workspace / page).is_dir():
            page = page.rstrip("/") + "/index.html"
        target = self.page_file(page)
        if target is None:
            return self.send_bytes(b"Not found", "text/plain", 404)
        body = target.read_bytes()
        content_type = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
        if target.suffix.lower() in (".html", ".htm"):
            text = body.decode("utf-8", "replace")
            cut = text.lower().rfind("</body>")
            text = text[:cut] + SCRIPT_TAG + text[cut:] if cut >= 0 else text + SCRIPT_TAG
            body, content_type = text.encode("utf-8"), "text/html; charset=utf-8"
        self.send_bytes(body, content_type)

    def do_POST(self):
        # Only this server's own pages may post: another site must not start Claude.
        origin = self.headers.get("Origin") or ""
        if urllib.parse.urlparse(origin).netloc != self.headers.get("Host"):
            return self.send_json({"error": "forbidden"}, 403)
        try:
            length = int(self.headers.get("Content-Length") or 0)
            if length > PICTURE_LIMIT * 2:
                return self.send_json({"error": "too large"}, 413)
            data = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
        except ValueError:
            return self.send_json({"error": "bad request"}, 400)
        store = self.server.store
        page = str(data.get("page") or "")
        if self.page_file(page) is None:
            return self.send_json({"error": "unknown page"}, 400)
        path = urllib.parse.urlparse(self.path).path
        if path == API + "delete":
            with store.lock:
                threads = store.threads(page)
                thread = store.find(page, data.get("thread"))
                kept = thread is not None and any(m.get("merged") for m in thread["messages"])
                if kept:
                    # Parts of it are in the lesson: they stay, only the question leaves the panel.
                    thread["hidden"] = True
                else:
                    threads[:] = [t for t in threads if t["id"] != data.get("thread")]
                store.save(page)
            return self.send_json({"ok": True, "thread": thread if kept else None})
        if path == API + "note":
            # A note the learner wrote into the lesson themselves: add it or change it.
            with store.lock:
                notes = store.notes(page)
                note = next((n for n in notes if n["id"] == data.get("id")), None)
                if note is None:
                    note = {"id": uuid.uuid4().hex[:12], "created": now(),
                            "within": str(data.get("within") or "")[:40], "block": data.get("block"),
                            "context": str(data.get("context") or "")[:300]}
                    notes.append(note)
                note["html"] = str(data.get("html") or "")[:NOTE_LIMIT]
                store.save(page)
                return self.send_json({"note": note})
        if path == API + "note-delete":
            with store.lock:
                notes = store.notes(page)
                notes[:] = [n for n in notes if n["id"] != data.get("id")]
                store.save(page)
            return self.send_json({"ok": True})
        if path == API + "image":
            # A picture for a note. Only real pictures are kept, named by this server.
            try:
                picture = base64.b64decode(str(data.get("data") or ""), validate=True)
            except ValueError:
                return self.send_json({"error": "bad request"}, 400)
            kind = next((ext for ext, starts in PICTURES if any(picture.startswith(start) for start in starts)), None)
            if kind == "webp" and picture[8:12] != b"WEBP":
                kind = None
            if kind is None or len(picture) > PICTURE_LIMIT:
                return self.send_json({"error": "That file is not a PNG, JPEG, GIF or WebP picture under 20 MB."}, 400)
            folder = store.folder / "images"
            folder.mkdir(parents=True, exist_ok=True)
            name = "%s.%s" % (uuid.uuid4().hex[:16], kind)
            (folder / name).write_bytes(picture)
            return self.send_json({"url": "/comments/images/" + name})
        if path == API + "merge":
            # Which parts of one answer the learner moved into the lesson itself.
            with store.lock:
                thread = store.find(page, data.get("thread"))
                try:
                    message = thread["messages"][int(data.get("message"))]
                    parts = sorted({int(part) for part in data.get("parts") or [] if int(part) >= 0})
                except (TypeError, ValueError, IndexError, KeyError):
                    return self.send_json({"error": "bad request"}, 400)
                if message.get("role") != "teacher":
                    return self.send_json({"error": "bad request"}, 400)
                thread.pop("hidden", None)
                if parts:
                    message["merged"] = parts
                else:
                    message.pop("merged", None)
                store.save(page)
                return self.send_json({"thread": thread})
        if path != API + "ask":
            return self.send_json({"error": "not found"}, 404)
        text = str(data.get("text") or "").strip()
        with store.lock:
            thread = store.find(page, data.get("thread")) if data.get("thread") else None
            retry = bool(data.get("retry")) and thread is not None
            if retry:
                asked = [m["text"] for m in thread["messages"] if m["role"] == "learner"]
                text = asked[-1] if asked else ""
            if not text:
                return self.send_json({"error": "empty comment"}, 400)
            if thread is None:
                thread = {"id": uuid.uuid4().hex[:12], "page": page, "created": now(),
                          "quote": str(data.get("quote") or "")[:2000],
                          "context": str(data.get("context") or "")[:2000],
                          "heading": str(data.get("heading") or "")[:300],
                          "start": data.get("start"), "length": data.get("length"), "block": data.get("block"),
                          "within": str(data.get("within") or "")[:40],
                          "session": "", "messages": []}
                store.threads(page).append(thread)
                prompt = first_prompt(thread, text)
                if data.get("grill"):
                    thread["grill"] = True
                    prompt += "\n\n" + grill_rules()
            elif thread.get("status") == "working":
                return self.send_json({"error": "still answering"}, 409)
            elif thread.get("session") and thread.get("grill"):
                prompt = ("The learner answers your question:\n%s\n\nIf you now know exactly what they are missing, give the "
                          "final answer. If not, reply with the line QUESTION and your next single question, with choices." % text)
            elif thread.get("session"):
                prompt = "The learner replies in the same thread:\n%s" % text
            else:
                prompt = first_prompt(thread, text)
            if not retry:
                thread["messages"].append({"role": "learner", "text": text, "at": now()})
            thread["status"], thread["progress"] = "working", "Starting"
            store.save(page)
        threading.Thread(target=answer, daemon=True,
                         args=(store, self.server.claude, page, thread["id"], prompt)).start()
        self.send_json({"thread": thread})


def already_serving(port, workspace):
    try:
        with urllib.request.urlopen("http://%s:%d%sprobe" % (HOST, port, API), timeout=1) as reply:
            found = json.loads(reply.read().decode("utf-8"))
        return found.get("tool") == TOOL_NAME and found.get("workspace") == str(workspace)
    except (OSError, ValueError):
        return False


def port_free(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        return probe.connect_ex((HOST, port)) != 0


def main():
    parser = argparse.ArgumentParser(description="Serve a teaching workspace so its lessons take comments.")
    parser.add_argument("workspace")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--open", metavar="PAGE", help="open this page, a path inside the workspace, in the browser")
    args = parser.parse_args()
    workspace = Path(args.workspace).expanduser().resolve()
    if not workspace.is_dir():
        sys.exit("No such folder: %s" % workspace)

    def show(port):
        url = "http://%s:%d/%s" % (HOST, port, urllib.parse.quote((args.open or "").lstrip("/")))
        print(url, flush=True)
        if args.open:
            webbrowser.open(url)

    for port in range(args.port, args.port + PORT_TRIES):
        if already_serving(port, workspace):
            return show(port)
        if port_free(port):
            break
    else:
        sys.exit("No free port from %d to %d." % (args.port, args.port + PORT_TRIES - 1))
    claude = shutil.which("claude")
    if not claude:
        sys.exit("The `claude` command is not on PATH, so comments could not be answered.")
    server = http.server.ThreadingHTTPServer((HOST, port), Handler)
    server.daemon_threads = True
    server.workspace, server.store, server.claude = workspace, Store(workspace), claude
    show(port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
