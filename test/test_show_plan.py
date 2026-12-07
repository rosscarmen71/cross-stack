"""show-plan: one live page for a plan, its demos, sketches and Sub-plans (tools/show-plan, serve-plan.py, show-plan.html).

Each Check runs the real command or server on a scratch project and drives the page in headless Chrome,
asserting what a person sees: the sidebar, the dots, the highlight, what reloads and what keeps its state.
"""
import http.server
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request

from test.helpers.base import Check, ROOT
from test.helpers.cdp import Browser
from test.helpers.plan_view import Server, free_port, scratch_project

SHOW_PLAN = os.path.join(ROOT, "tools", "show-plan")
TOOL_DIR = os.path.join(ROOT, "skills", "cross-plan", "tools")
FRAME = "document.getElementById('view')"
DEMOS = "plan/plan-9/demos/"


def get(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as reply:
            return reply.status, reply.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()


def page(title="demo", body=""):
    return "<!doctype html><title>%s</title><body><p id=t>%s</p>%s" % (title, title, body)


def stop_detached(url, project):
    """Stop the server a show-plan run left behind, but only if it serves this scratch project."""
    port = int(url.split("//")[1].split("/")[0].split(":")[1])
    status, body = get("http://127.0.0.1:%d/__serve-plan__" % port)
    info = json.loads(body) if status == 200 else {}
    if info.get("root") == os.path.realpath(project) and info.get("pid"):
        os.kill(info["pid"], signal.SIGTERM)


class LiveCheck(Check):
    PLAN = "show-plan"
    GROUP = "live"

    def setUp(self):
        super().setUp()
        self.project = scratch_project()
        self.servers = []
        self.cleanups = []

    def tearDown(self):
        for server in self.servers:
            server.stop()
        for cleanup in self.cleanups:
            cleanup()
        shutil.rmtree(self.project, ignore_errors=True)
        super().tearDown()

    def write(self, rel, text):
        full = os.path.join(self.project, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as handle:
            handle.write(text)

    def serve(self, port=None):
        server = Server(self.project, port=port)
        self.servers.append(server)
        out = server.start()
        self.assertIn("http://127.0.0.1:%d/plan-view.html" % server.port, out)
        return server

    def contents(self, server, number=9):
        status, body = get("%s/show-plan.json?plan=%d" % (server.base, number))
        self.assertEqual(status, 200)
        return json.loads(body)

    def until(self, browser, expression, what, timeout=9.0):
        deadline = time.time() + timeout
        value = None
        while time.time() < deadline:
            value = browser.eval(expression)
            if value:
                return value
            time.sleep(0.2)
        self.fail("timed out waiting for %s (last value %r)" % (what, value))

    def open_plan(self, browser, server, number=9):
        browser.goto("%s/show-plan.html?plan=%d" % (server.base, number), settle=0.5)
        self.until(browser, "!!%s.contentDocument.querySelector('#out h1')" % FRAME, "the plan to show in the frame")

    def click_entry(self, browser, label):
        found = browser.eval("""(function(){var a=[].find.call(document.querySelectorAll('nav a'),
            function(x){return x.firstChild.textContent==%s}); if(a) a.click(); return !!a})()""" % json.dumps(label))
        self.assertTrue(found, "no sidebar entry %r" % label)

    def entries(self, browser):
        return browser.eval("[].map.call(document.querySelectorAll('nav a'),function(a){return a.firstChild.textContent})")

    def headings(self, browser):
        return browser.eval("[].map.call(document.querySelectorAll('nav h2'),function(h){return h.textContent})")

    def dotted(self, browser):
        return browser.eval("[].filter.call(document.querySelectorAll('nav a'),function(a){return a.querySelector('.new')})"
                            ".map(function(a){return a.firstChild.textContent})")

    def view_text(self, browser):
        return browser.eval("(function(){try{return %s.contentDocument.body.innerText}catch(e){return ''}})()" % FRAME)

    def mark_view(self, browser, name="__m"):
        browser.eval("%s.contentWindow.%s=1" % (FRAME, name))

    def marked(self, browser, name="__m"):
        return browser.eval("(function(){try{return !!%s.contentWindow.%s}catch(e){return false}})()" % (FRAME, name))


class LivePage(LiveCheck):
    def test_new_demo_gets_a_dot_and_changes_nothing_on_screen(self):
        for n in range(40):
            self.write(DEMOS + "10-bulk-%02d.html" % n, page("bulk %d" % n))
        self.write(DEMOS + "01-fixture-demo.html", page("first demo"))
        server = self.serve()
        with Browser() as b:
            self.open_plan(b, server)
            self.assertEqual(self.dotted(b), [], "entries present at first load must have no dot")
            self.click_entry(b, "01-fixture-demo")
            self.until(b, "%s.contentDocument.title=='first demo'" % FRAME, "the demo to load")
            self.mark_view(b)
            b.eval("document.getElementById('nav').scrollTop=250")
            where = ("[].find.call(document.querySelectorAll('nav a'),function(a){return a.firstChild.textContent=="
                     "'10-bulk-12'}).getBoundingClientRect().top")
            before = b.eval(where)
            self.write(DEMOS + "00-brand-new.html", page("brand new"))
            self.until(b, "document.querySelector('nav').textContent.indexOf('00-brand-new')>=0", "the new entry")
            self.assertEqual(self.dotted(b), ["00-brand-new"])
            label = b.eval("document.querySelector('nav .new').getAttribute('aria-label')")
            self.assertEqual(label, "new")
            self.assertAlmostEqual(b.eval(where), before, delta=1, msg="the sidebar moved under the user")
            self.assertTrue(self.marked(b), "the viewed demo was reloaded or replaced")
            self.assertEqual(b.eval("%s.contentDocument.title" % FRAME), "first demo")
            self.click_entry(b, "00-brand-new")
            self.until(b, "%s.contentDocument.title=='brand new'" % FRAME, "the new demo to open")
            self.assertEqual(self.dotted(b), [], "clicking the entry must clear its dot")
            b.screenshot(os.path.join(self.evidence_dir, "after-click.png"))

    def test_new_sub_plan_and_retitled_plan_show_up_without_reload(self):
        server = self.serve()
        with Browser() as b:
            self.open_plan(b, server)
            b.eval("window.__top=1")
            self.write("plan/plan-9/task-7.md", "# Sub-plan: Seventh thing\n")
            self.until(b, "document.querySelector('nav').textContent.indexOf('9.7 Seventh thing')>=0", "the new Sub-plan")
            self.assertIn("9.7 Seventh thing", self.headings(b))
            self.assertIn("Sub-plan", self.entries(b))
            self.write("plan/plan-9.md", "# Plan: Renamed plan\n\n**Status:** writing\n")
            self.until(b, "document.title=='Plan 9: Renamed plan'", "the tab title to follow the plan")
            self.assertTrue(b.eval("window.__top"), "the page itself was reloaded")

    def test_editing_the_viewed_demo_reloads_it_but_editing_another_does_not(self):
        self.write(DEMOS + "01-fixture-demo.html", page("version one"))
        self.write(DEMOS + "07-other.html", page("other one"))
        server = self.serve()
        with Browser() as b:
            self.open_plan(b, server)
            self.click_entry(b, "01-fixture-demo")
            self.until(b, "%s.contentDocument.title=='version one'" % FRAME, "the demo to load")
            self.mark_view(b)
            self.write(DEMOS + "07-other.html", page("other two, longer"))
            time.sleep(5)
            self.assertTrue(self.marked(b), "editing another demo reloaded the viewed one")
            self.write(DEMOS + "01-fixture-demo.html", page("version two"))
            self.until(b, "%s.contentDocument.title=='version two'" % FRAME, "the viewed demo to reload")
            self.assertFalse(self.marked(b), "the reload should have reset the page")

    def test_embedded_demo_reloads_without_the_plan_around_it(self):
        self.write(DEMOS + "01-fixture-demo.html", page("embedded one"))
        server = self.serve()
        with Browser() as b:
            self.open_plan(b, server)
            nested = "%s.contentDocument.querySelector('#out iframe')" % FRAME
            b.eval("%s.scrollIntoView()" % nested)
            self.until(b, "(function(){var f=%s; return f&&f.contentDocument&&f.contentDocument.title=='embedded one'})()" % nested,
                       "the embedded demo to load")
            b.eval("%s.contentWindow.__plan=1" % FRAME)
            b.eval("%s.contentWindow.__embed=1" % nested)
            time.sleep(2.5)
            self.assertTrue(b.eval("!!%s.contentWindow.__embed" % nested), "an unchanged embedded demo was reloaded")
            self.assertEqual(b.eval("%s.contentDocument.querySelector('#out img').getAttribute('src').indexOf('?v=')" % FRAME), -1)
            self.write(DEMOS + "01-fixture-demo.html", page("embedded two"))
            self.until(b, "%s.contentDocument.title=='embedded two'" % nested, "the embedded demo to reload")
            self.assertFalse(b.eval("!!%s.contentWindow.__embed" % nested))
            self.assertTrue(self.marked(b, "__plan"), "the plan around the demo was reloaded")
            shutil.copy(os.path.join(self.project, DEMOS, "03-fixture-anim.gif"), os.path.join(self.project, DEMOS, "02-fixture-image.png"))
            self.until(b, "%s.contentDocument.querySelector('#out img').src.indexOf('?v=')>0" % FRAME, "the image to refetch")
            self.assertTrue(self.marked(b, "__plan"))

    def test_highlight_follows_a_link_clicked_inside_the_plan(self):
        self.write(DEMOS + "extra/notes.txt", "some notes\n")
        with open(os.path.join(self.project, "plan/plan-9.md"), "a", encoding="utf-8") as handle:
            handle.write("\n[the notes](plan/plan-9/demos/extra/notes.txt)\n")
        server = self.serve()
        with Browser() as b:
            self.open_plan(b, server)
            on = "[].map.call(document.querySelectorAll('nav a.on'),function(a){return a.firstChild.textContent})"
            self.assertEqual(b.eval(on), ["Plan 9: Fixture plan for the Plan View"])
            b.eval("%s.contentDocument.querySelector('a[href$=\"notes.txt\"]').click()" % FRAME)
            self.until(b, "%s.contentDocument.body.innerText.indexOf('some notes')>=0" % FRAME, "the notes to load")
            self.until(b, "%s.length==1&&%s[0]=='extra/notes.txt'" % (on, on), "the highlight to follow the iframe")

    def test_sketch_is_listed_under_sketches_only(self):
        self.write(DEMOS + "sketch-layout.html", page("a sketch"))
        self.write(DEMOS + "sketch-layout.spec.md", "# spec\n")
        with open(os.path.join(self.project, "plan/plan-9/task-1.md"), "a", encoding="utf-8") as handle:
            handle.write("\nSee %ssketch-layout.html and %s01-fixture-demo.html.\n" % (DEMOS, DEMOS))
        server = self.serve()
        data = self.contents(server)
        names = [s["heading"] for s in data["sections"]]
        self.assertEqual(names[:3], ["Plan", "Plan demos", "Sketches"])
        by_heading = {s["heading"]: [l["path"] for l in s["links"]] for s in data["sections"]}
        self.assertIn(DEMOS + "sketch-layout.html", by_heading["Sketches"])
        self.assertFalse([p for h, ps in by_heading.items() if h != "Sketches" for p in ps if "sketch-" in p],
                         "a sketch is listed outside Sketches")
        labels = [l["label"] for s in data["sections"] for l in s["links"]]
        self.assertIn("uses 01-fixture-demo.html", labels)
        self.assertNotIn("uses sketch-layout.html", labels)
        with Browser() as b:
            self.open_plan(b, server)
            self.assertEqual(self.headings(b)[:3], ["Plan", "Plan demos", "Sketches"])
            self.assertIn("sketch-layout", self.entries(b))

    def test_page_says_when_the_server_stops_and_recovers_when_it_returns(self):
        server = self.serve()
        with Browser() as b:
            self.open_plan(b, server)
            before = self.entries(b)
            server.stop()
            self.until(b, "document.getElementById('status').textContent.indexOf('server stopped')>=0", "the status line")
            text = b.eval("document.getElementById('status').textContent")
            self.assertIn("show-plan 9", text)
            self.assertEqual(self.entries(b), before, "the last contents must stay")
            b.screenshot(os.path.join(self.evidence_dir, "server-stopped.png"))
            self.serve(port=server.port)
            self.until(b, "document.getElementById('status').textContent==''", "the page to recover")


class ServerRoutes(LiveCheck):
    def test_unknown_or_invalid_plan_is_404_and_known_is_json(self):
        server = self.serve()
        for query in ("99", "abc", "", "-1", "9%20"):
            self.assertEqual(get("%s/show-plan.json?plan=%s" % (server.base, query))[0], 404, query)
        self.assertEqual(get(server.base + "/show-plan.json")[0], 404)
        data = self.contents(server)
        self.assertEqual(data["title"], "Plan 9: Fixture plan for the Plan View")
        link = data["sections"][0]["links"][0]
        self.assertEqual((link["path"], link["sub"]), ("plan/plan-9.md", False))
        self.assertEqual(link["url"], "/plan-view.html?plan=plan/plan-9.md")
        self.assertEqual(get(server.base + "/show-plan.html")[0], 200)

    def test_version_changes_when_a_file_changes(self):
        server = self.serve()
        def version():
            return {l["path"]: l["version"] for s in self.contents(server)["sections"] for l in s["links"]}[DEMOS + "01-fixture-demo.html"]
        first = version()
        self.write(DEMOS + "01-fixture-demo.html", page("changed"))
        self.assertNotEqual(version(), first)

    def test_files_appearing_and_vanishing_during_requests_never_break_the_server(self):
        server = self.serve()
        stop = threading.Event()

        def churn():
            n = 0
            while not stop.is_set():
                self.write(DEMOS + "50-churn-%d.html" % (n % 5), page("x"))
                for name in os.listdir(os.path.join(self.project, DEMOS)):
                    if name.startswith("50-churn-"):
                        try:
                            os.remove(os.path.join(self.project, DEMOS, name))
                        except OSError:
                            pass
                n += 1
        thread = threading.Thread(target=churn)
        thread.start()
        try:
            statuses = {get("%s/show-plan.json?plan=9" % server.base)[0] for _ in range(150)}
        finally:
            stop.set()
            thread.join()
        self.assertLessEqual(statuses, {200, 503})
        self.assertEqual(get("%s/show-plan.json?plan=9" % server.base)[0], 200)

    def test_an_old_server_on_the_port_is_skipped_and_left_running(self):
        root = os.path.realpath(self.project)

        class Old(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                body = json.dumps({"tool": "serve-plan", "root": root}).encode() if self.path == "/__serve-plan__" else b"old"
                self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        port = free_port()
        old = http.server.ThreadingHTTPServer(("127.0.0.1", port), Old)
        threading.Thread(target=old.serve_forever, daemon=True).start()
        self.cleanups.append(old.server_close)
        self.cleanups.append(old.shutdown)
        server = Server(self.project, port=port)
        self.servers.append(server)
        out = server.start()
        self.assertIn("http://127.0.0.1:%d/plan-view.html" % (port + 1), out)
        status, body = get("http://127.0.0.1:%d/show-plan.json?plan=9" % (port + 1))
        self.assertEqual(status, 200)
        self.assertEqual(get("http://127.0.0.1:%d/show-plan.json?plan=9" % port)[1], b"old", "the old server must be left alone")


class Command(LiveCheck):
    def run_command(self, command, cwd):
        done = subprocess.run([sys.executable, command, "9", "--no-open"], cwd=cwd, capture_output=True, text=True, timeout=60)
        self.note(done.stdout + done.stderr)
        self.assertEqual(done.returncode, 0, done.stderr)
        lines = done.stdout.strip().splitlines()
        self.assertEqual(lines[0], "Plan 9: Fixture plan for the Plan View")
        self.cleanups.append(lambda: stop_detached(lines[1], self.project))
        return lines[1]

    def check_url(self, url):
        self.assertRegex(url, r"^http://127\.0\.0\.1:\d+/show-plan\.html\?plan=9$")
        status, body = get(url)
        self.assertEqual(status, 200)
        self.assertIn(b"show-plan.json", body)
        with Browser() as b:
            b.goto(url, settle=0.5)
            self.until(b, "document.querySelectorAll('nav a').length>3", "the sidebar to fill")
            self.until(b, "!!%s.contentDocument.querySelector('#out h1')" % FRAME, "the plan to show")
            b.screenshot(os.path.join(self.evidence_dir, "command-page.png"))

    def test_command_prints_a_working_url(self):
        before = os.path.isdir(os.path.join(TOOL_DIR, "__pycache__"))
        url = self.run_command(SHOW_PLAN, self.project)
        self.check_url(url)
        self.assertEqual(os.path.isdir(os.path.join(TOOL_DIR, "__pycache__")), before, "show-plan left a __pycache__ behind")

    def test_command_works_through_a_symlinked_skill_folder(self):
        home = tempfile.mkdtemp(prefix="cross-check-home-")
        self.cleanups.append(lambda: shutil.rmtree(home, ignore_errors=True))
        os.makedirs(os.path.join(home, ".claude", "skills"))
        os.symlink(os.path.join(ROOT, "skills", "cross-plan"), os.path.join(home, ".claude", "skills", "cross-plan"))
        command = os.path.join(home, ".claude", "skills", "cross-plan", "..", "..", "tools", "show-plan")
        self.check_url(self.run_command(command, self.project))

    def test_command_keeps_its_errors(self):
        done = subprocess.run([sys.executable, SHOW_PLAN, "999"], cwd=self.project, capture_output=True, text=True)
        self.assertIn("show-plan: no plan 999 in", done.stderr)
        listing = subprocess.run([sys.executable, SHOW_PLAN], cwd=self.project, capture_output=True, text=True)
        self.assertIn("Fixture plan for the Plan View", listing.stdout)
        self.assertIn("Open one with: show-plan <number>", listing.stdout)
        elsewhere = subprocess.run([sys.executable, SHOW_PLAN], cwd=tempfile.gettempdir(), capture_output=True, text=True)
        self.assertIn("no plan/ folder", elsewhere.stderr)


if __name__ == "__main__":
    import unittest
    unittest.main()
