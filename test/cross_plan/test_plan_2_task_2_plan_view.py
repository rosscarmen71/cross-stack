"""Task 2.2: the Plan View tool (plan/plan-2/task-2.md, task-2-demos/01-plan-view.spec.md, demos/02-rendered-plan.spec.md).

Each Check starts the real server (skills/cross-plan/tools/serve-plan.py) on a scratch copy of the fixture
project in test/fixtures/plan-2/plan-view-root/ and drives plan-view.html in headless Chrome.
"""
import ast
import http.client
import os
import re
import shutil
import subprocess
import sys
import time
import unittest

from test.helpers.base import Check, ROOT
from test.helpers.cdp import Browser
from test.helpers.plan_view import SERVER, VIEW, Server, free_port, scratch_project

SERVER_REL = "skills/cross-plan/tools/serve-plan.py"
VIEW_REL = "skills/cross-plan/tools/plan-view.html"
RESTORED = os.path.join(ROOT, "test", "fixtures", "plan-2", "restored")


def http_get(port, raw_path, method="GET", body=None):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    conn.putrequest(method, raw_path, skip_accept_encoding=True)
    if body is not None:
        conn.putheader("Content-Length", str(len(body)))
    conn.endheaders()
    if body is not None:
        conn.send(body)
    response = conn.getresponse()
    data = response.read()
    conn.close()
    return response.status, data


class ViewCheck(Check):
    GROUP = "task-2"

    def setUp(self):
        super().setUp()
        self.require(SERVER_REL)
        self.require(VIEW_REL)
        self.project = scratch_project()
        self.servers = []

    def tearDown(self):
        for server in self.servers:
            server.stop()
        shutil.rmtree(self.project, ignore_errors=True)
        super().tearDown()

    def serve(self, root=None, port=None, flags=()):
        server = Server(root or self.project, port=port, python_flags=flags)
        self.servers.append(server)
        out = server.start()
        self.note("server stdout: %r" % out)
        self.save("server-output.txt", out)
        self.assertIn("http://127.0.0.1:%d/plan-view.html" % server.port, out,
                      "serve-plan.py did not print its URL")
        return server

    def open_view(self, browser, server, plan_rel, settle=2.5):
        url = "%s/plan-view.html?plan=%s" % (server.base, plan_rel)
        self.note("open: %s" % url)
        browser.goto(url, settle=settle)
        return url


class ServerChecks(ViewCheck):
    """Behaviors 1-3 and the path rule of the Task spec."""

    def test_server_starts_and_prints_the_url(self):
        server = Server(self.project, port=free_port())
        self.servers.append(server)
        out = server.start()
        self.save("server-output.txt", out)
        expected = "http://127.0.0.1:%d/plan-view.html" % server.port
        self.note("expected URL: %s" % expected)
        self.assertIn(expected, out, "serve-plan.py . --port N must print %s" % expected)
        status, data = http_get(server.port, "/plan-view.html")
        self.note("GET /plan-view.html -> %d, %d bytes" % (status, len(data)))
        self.assertEqual(status, 200)
        with open(VIEW, "rb") as handle:
            self.assertEqual(data, handle.read(), "/plan-view.html is not served from the skill folder")

    def test_runs_without_port_flag_as_step_0_does(self):
        """Spec behavior 1 and cross-plan step 0 run `serve-plan.py <project-root>` with no --port."""
        env = dict(os.environ, PYTHONUNBUFFERED="1")
        proc = subprocess.Popen([sys.executable, SERVER, self.project], stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, env=env)
        os.set_blocking(proc.stdout.fileno(), False)
        out, url, deadline = "", None, time.time() + 10
        try:
            while time.time() < deadline and not url:
                chunk = proc.stdout.read()
                if chunk:
                    out += chunk.decode("utf-8", "replace")
                m = re.search(r"http://127\.0\.0\.1:(\d+)/plan-view\.html", out)
                if m:
                    url = m
                elif proc.poll() is not None:
                    break
                time.sleep(0.05)
            self.save("server-output.txt", out)
            self.note("output without --port: %r" % out)
            self.assertIsNotNone(url, "serve-plan.py <project-root> printed no http://127.0.0.1:<port>/plan-view.html")
            status = None
            for _ in range(40):
                try:
                    status, _ = http_get(int(url.group(1)), "/plan-view.html")
                    break
                except OSError:
                    time.sleep(0.1)
            self.note("GET %s -> %s" % (url.group(0), status))
            self.assertEqual(status, 200, "nothing serves the printed URL")
        finally:
            if proc.poll() is None:
                proc.terminate()
                proc.wait(timeout=10)

    def test_second_run_on_a_served_port_prints_the_same_url_and_exits_cleanly(self):
        first = self.serve()
        env = dict(os.environ, PYTHONUNBUFFERED="1")
        started = time.time()
        try:
            second = subprocess.run([sys.executable, SERVER, self.project, "--port", str(first.port)],
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=15, env=env)
        except subprocess.TimeoutExpired:
            self.note("second run did not exit within 15 s")
            self.fail("a second serve-plan.py on a served port must exit, not keep running")
        out = second.stdout.decode("utf-8", "replace")
        self.note("second run: exit %d after %.2f s, output %r" % (second.returncode, time.time() - started, out))
        self.save("second-run-output.txt", out)
        self.assertEqual(second.returncode, 0, "second run must exit without error")
        self.assertIn("http://127.0.0.1:%d/plan-view.html" % first.port, out)
        status, _ = http_get(first.port, "/plan-view.html")
        self.note("after the second run, GET /plan-view.html -> %d" % status)
        self.assertEqual(status, 200, "the server stopped serving after the second run")

    def test_serves_plan_files_from_the_project(self):
        server = self.serve()
        status, data = http_get(server.port, "/plan/plan-9.md")
        with open(os.path.join(self.project, "plan", "plan-9.md"), "rb") as handle:
            expected = handle.read()
        self.note("GET /plan/plan-9.md -> %d, %d bytes (file has %d)" % (status, len(data), len(expected)))
        self.assertEqual(status, 200)
        self.assertEqual(data, expected)

    def test_refuses_paths_outside_plan(self):
        server = self.serve()
        with open(os.path.join(self.project, "outside.md"), "w") as handle:
            handle.write("OUTSIDE-SECRET\n")
        results = {}
        for raw in ["/plan/../outside.md", "/plan/%2e%2e/outside.md", "/plan/..%2foutside.md", "/outside.md",
                    "/../../etc/passwd", "/plan/../../../../etc/passwd", "/plan/%2e%2e/%2e%2e/%2e%2e/etc/passwd"]:
            status, data = http_get(server.port, raw)
            results[raw] = status
            self.note("GET %s -> %d %r" % (raw, status, data[:60]))
            self.assertNotIn(b"OUTSIDE-SECRET", data, "%s leaked a file outside plan/" % raw)
            self.assertNotIn(b"root:", data, "%s leaked /etc/passwd" % raw)
        self.assertEqual(set(results.values()), {404}, "paths outside plan/ must get 404: %s" % results)
        with Browser() as browser:
            self.open_view(browser, server, "../../etc/passwd")
            text = browser.text()
            self.save("view-text.txt", text)
            browser.screenshot(os.path.join(self.evidence_dir, "passwd-view.png"))
            self.assertNotIn("root:", text)

    def test_needs_only_the_python_standard_library(self):
        with open(SERVER, encoding="utf-8") as handle:
            tree = ast.parse(handle.read())
        modules = sorted({(n.module or "").split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
                         | {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names})
        self.note("imports: %s" % modules)
        # -I -S: no user site, no site-packages; only the standard library can be imported.
        server = self.serve(flags=("-I", "-S", "-u"))
        status, _ = http_get(server.port, "/plan-view.html")
        self.note("started with python3 -I -S, GET /plan-view.html -> %d" % status)
        self.assertEqual(status, 200)
        tools = os.path.dirname(SERVER)
        node = [f for f in ("package.json", "package-lock.json", "node_modules", "requirements.txt")
                if os.path.exists(os.path.join(tools, f))]
        self.note("node/pip files in tools/: %s" % node)
        self.assertEqual(node, [], "the Plan View must not need Node, npm or pip")
        with open(VIEW, encoding="utf-8") as handle:
            html = handle.read()
        remote = re.findall(r"""<(?:script|link)[^>]+(?:src|href)\s*=\s*["']?(?:https?:)?//[^"'\s>]+""", html, re.I)
        self.note("remote scripts/styles in plan-view.html: %s" % remote)
        self.assertEqual(remote, [], "plan-view.html loads remote code")


class Rendering(ViewCheck):
    """Rendering behaviors and rules of the Task spec and of demo 02's spec."""

    def test_renders_every_markdown_construct(self):
        server = self.serve()
        with Browser() as browser:
            self.open_view(browser, server, "plan/plan-9.md")
            browser.screenshot(os.path.join(self.evidence_dir, "plan-9.png"), full_page=True)
            probe = browser.eval("""(function(){
              var q=function(s){return Array.prototype.map.call(document.querySelectorAll(s),function(e){return e.textContent.trim();});};
              var t=document.querySelector('table');
              return {h1:q('h1'),h2:q('h2'),h3:q('h3'),strong:q('strong'),em:q('em'),code:q('code'),
                links:Array.prototype.map.call(document.querySelectorAll('a'),function(a){return [a.textContent.trim(),a.getAttribute('href')];}),
                ul:q('ul > li'),ol:q('ol > li'),quote:q('blockquote'),hr:document.querySelectorAll('hr').length,
                th:t?t.querySelectorAll('th').length:0,
                rows:t?t.querySelectorAll('tbody tr').length:0,
                imgs:Array.prototype.map.call(document.querySelectorAll('img'),function(i){return i.getAttribute('src');})};})()""")
            self.save("dom-probe.json", repr(probe))
            self.note("probe: %r" % probe)
        self.assertIn("Plan: Fixture plan for the Plan View", probe["h1"])
        for heading in ("Goal", "Final State", "Context", "Road Map"):
            self.assertIn(heading, probe["h2"])
        self.assertIn("Final Verification", probe["h3"])
        self.assertIn("bold words", probe["strong"])
        self.assertIn("italic words", probe["em"])
        self.assertIn("inline code", probe["code"])
        self.assertIn(["plain link", "https://example.com/plain"], probe["links"])
        self.assertIn("First numbered item", probe["ol"])
        self.assertIn("Second numbered item", probe["ol"])
        self.assertTrue(any("a blockquote note" in q for q in probe["quote"]), "blockquote not rendered")
        self.assertGreaterEqual(probe["hr"], 1, "--- not rendered as a rule")
        self.assertEqual(probe["th"], 3, "table header row not rendered")
        self.assertEqual(probe["rows"], 3, "the 3-row table must have 3 body rows")
        self.assertTrue(any(src and src.endswith("02-fixture-image.png") for src in probe["imgs"]),
                        "![..](..png) not rendered as an image")

    def test_context_tag_bullet_renders_as_written(self):
        server = self.serve()
        with Browser() as browser:
            self.open_view(browser, server, "plan/plan-9.md")
            items = browser.eval("Array.prototype.map.call(document.querySelectorAll('li'),function(e){return e.textContent.trim();})")
            self.note("li texts: %r" % items)
        self.assertIn("[demos] User finds demos fastest", items)

    def test_placeholders_are_greyed_and_italic(self):
        server = self.serve()
        with Browser() as browser:
            self.open_view(browser, server, "plan/plan-9.md")
            probe = browser.eval("""(function(){
              var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,null,false),n,hit=null;
              while((n=w.nextNode())){ if(n.nodeValue.indexOf('<description>')>=0){hit=n.parentElement;break;} }
              if(!hit) return null;
              var s=getComputedStyle(hit), p=document.querySelector('p'), op=1;
              for(var e=hit;e&&e!==document.body;e=e.parentElement){op*=parseFloat(getComputedStyle(e).opacity);}
              return {tag:hit.tagName,style:s.fontStyle,color:s.color,opacity:op,text:p?getComputedStyle(p).color:null};})()""")
            browser.scroll_to("document.evaluate(\"//*[contains(text(),'<description>')]\",document,null,9,null).singleNodeValue")
            browser.screenshot(os.path.join(self.evidence_dir, "placeholder.png"))
            self.note("placeholder probe: %r" % probe)
        self.assertIsNotNone(probe, "<description> is not shown as text")
        self.assertEqual(probe["style"], "italic", "placeholder is not italic")
        self.assertTrue(probe["color"] != probe["text"] or probe["opacity"] < 1,
                        "placeholder is not greyed (same color and full opacity as body text)")

    def test_demos_are_embedded_inline(self):
        server = self.serve()
        with Browser() as browser:
            self.open_view(browser, server, "plan/plan-9.md", settle=3.0)
            browser.scroll_to("document.querySelector('iframe')")
            browser.screenshot(os.path.join(self.evidence_dir, "embedded-demo.png"))
            probe = browser.eval("""(function(){
              var a=function(s,attr){return Array.prototype.map.call(document.querySelectorAll(s),function(e){return e.getAttribute(attr)||(e.querySelector('source')||{getAttribute:function(){return null;}}).getAttribute('src');});};
              var f=document.querySelector('iframe[src$="01-fixture-demo.html"]'), inner=null;
              try{inner=f&&f.contentDocument?f.contentDocument.body.innerText:null;}catch(e){inner='(cross-origin)';}
              return {iframes:a('iframe','src'),imgs:a('img','src'),videos:a('video','src'),
                opens:Array.prototype.filter.call(document.querySelectorAll('a'),function(e){return /open/i.test(e.textContent);}).map(function(e){return e.getAttribute('href');}),
                inner:inner};})()""")
            self.note("embed probe: %r" % probe)
        ends = lambda items, suffix: any(i and i.endswith(suffix) for i in items)
        self.assertTrue(ends(probe["iframes"], "01-fixture-demo.html"), ".html demo not embedded in an iframe")
        self.assertIn("FIXTURE DEMO PAGE", probe["inner"] or "", "embedded demo did not load")
        self.assertTrue(ends(probe["opens"], "01-fixture-demo.html"), "embedded demo has no 'open' link")
        for image in ("02-fixture-image.png", "03-fixture-anim.gif", "04-fixture-drawing.svg"):
            self.assertTrue(ends(probe["imgs"], image), "%s not shown as an image" % image)
        self.assertTrue(ends(probe["videos"], "05-fixture-video.webm"), ".webm not shown as a video")

    def test_refreshes_within_2_seconds_without_a_reload(self):
        server = self.serve()
        plan = os.path.join(self.project, "plan", "plan-9.md")
        with Browser() as browser:
            self.open_view(browser, server, "plan/plan-9.md")
            browser.eval("window.__crossCheckNoReload = 1")
            browser.screenshot(os.path.join(self.evidence_dir, "1-before-edit.png"))
            marker = "Refresh marker %d" % int(time.time())
            # The page stamps the moment the marker first appears, so the Check's own polling adds no delay.
            browser.eval("""(function(m){window.__seenAt=null;var o=new MutationObserver(function(){
              if(window.__seenAt===null && document.body.innerText.indexOf(m)>=0){window.__seenAt=Date.now();}});
              o.observe(document.documentElement,{childList:true,subtree:true,characterData:true});})(%r)""" % marker)
            with open(plan, encoding="utf-8") as handle:
                text = handle.read()
            edited = text.replace("## Goal\n", "## Goal\n%s.\n\n" % marker, 1)
            with open(plan, "w", encoding="utf-8") as handle:
                handle.write(edited)
            written = time.time()
            seen = None
            while time.time() - written < 6:
                stamp = browser.eval("window.__seenAt")
                if stamp is not None:
                    seen = stamp / 1000.0 - written
                    break
                time.sleep(0.05)
            kept = browser.eval("window.__crossCheckNoReload === 1")
            browser.screenshot(os.path.join(self.evidence_dir, "2-after-edit.png"))
            self.note("edit visible after: %s s; page kept its state (no reload): %s" % (seen, kept))
        self.assertIsNotNone(seen, "the edit never showed up in the view")
        self.assertLessEqual(seen, 2.0, "the edit took %.2f s to show (must be within 2 s)" % seen)
        self.assertTrue(kept, "the view reloaded the page instead of re-rendering")

    def test_renders_a_sub_plan(self):
        server = self.serve()
        with Browser() as browser:
            self.open_view(browser, server, "plan/plan-9/task-1.md")
            browser.screenshot(os.path.join(self.evidence_dir, "sub-plan.png"))
            h1 = browser.eval("Array.prototype.map.call(document.querySelectorAll('h1'),function(e){return e.textContent.trim();})")
            text = browser.text()
            self.note("h1: %r" % h1)
        self.assertIn("Sub-plan: Fixture sub-plan one", h1)
        self.assertIn("The Sub-plan body text that the view must show.", text)

    def test_shows_only_the_plan_file(self):
        server = self.serve()
        with open(os.path.join(self.project, "plan", "plan-9.md"), encoding="utf-8") as handle:
            wanted = [re.sub(r"^#+\s+", "", l).strip() for l in handle.read().splitlines() if re.match(r"^#{1,6}\s", l)]
        with Browser() as browser:
            self.open_view(browser, server, "plan/plan-9.md")
            shown = browser.eval("Array.prototype.map.call(document.querySelectorAll('h1,h2,h3,h4,h5,h6'),function(e){return e.textContent.trim();})")
            frames = browser.eval("Array.prototype.map.call(document.querySelectorAll('iframe'),function(e){return e.getAttribute('src');})")
            browser.screenshot(os.path.join(self.evidence_dir, "page.png"), full_page=True)
        self.note("headings in the plan: %r" % wanted)
        self.note("headings shown: %r" % shown)
        self.note("iframes: %r" % frames)
        self.assertEqual(len(shown), len(wanted), "the view shows a different set of headings than the plan file (a second pane?)")
        for want, got in zip(wanted, shown):
            self.assertIn(want, got, "heading %r of the plan is shown as %r" % (want, got))
        self.assertTrue(all(f and "plan/plan-9/demos/" in f for f in frames), "an iframe shows something other than a linked demo")

    def test_never_writes_the_plan_file(self):
        server = self.serve()
        plan = os.path.join(self.project, "plan", "plan-9.md")
        with open(plan, "rb") as handle:
            before = handle.read()
        mtime = os.stat(plan).st_mtime_ns
        with Browser() as browser:
            self.open_view(browser, server, "plan/plan-9.md", settle=5.0)
        statuses = {}
        for method in ("PUT", "POST", "DELETE"):
            status, _ = http_get(server.port, "/plan/plan-9.md", method=method, body=b"OVERWRITTEN")
            statuses[method] = status
        self.note("write attempts: %r" % statuses)
        with open(plan, "rb") as handle:
            after = handle.read()
        self.note("bytes unchanged: %s, mtime unchanged: %s" % (after == before, os.stat(plan).st_mtime_ns == mtime))
        self.assertEqual(after, before, "the plan file was changed")
        self.assertEqual(os.stat(plan).st_mtime_ns, mtime, "the plan file was rewritten")
        self.assertTrue(all(s >= 400 for s in statuses.values()), "the server accepts writes: %r" % statuses)


class PlainFile(Check):
    GROUP = "task-2"

    def test_opened_as_a_plain_file_says_a_server_is_needed_and_how_to_start_it(self):
        self.require(VIEW_REL)
        url = "file://%s?plan=plan/plan-2.md" % VIEW
        with Browser() as browser:
            browser.goto(url, settle=3.0)
            text = browser.text()
            browser.screenshot(os.path.join(self.evidence_dir, "file-url.png"))
        self.note("url: %s" % url)
        self.save("page-text.txt", text)
        self.assertRegex(text, r"(?i)server", "the page does not say a server is needed")
        self.assertIn("serve-plan.py", text, "the page does not say how to start the server")


class RealPlanVisual(ViewCheck):
    """Visual Check for demo 02: the real plan/plan-2.md through the real view, captured at the demo's points."""

    def test_visual_real_plan_rendered_like_demo_02(self):
        # plan/plan-2.md and its demos were deleted in 4e91c8f; RESTORED holds them as they were at 4e91c8f^.
        server = self.serve(root=RESTORED)
        demo = os.path.join(RESTORED, "plan", "plan-2", "demos", "02-rendered-plan.html")
        with Browser() as browser:
            browser.goto("file://" + demo, settle=2.0)
            browser.screenshot(os.path.join(self.evidence_dir, "demo-02-intended.png"), full_page=True)
            self.open_view(browser, server, "plan/plan-2.md", settle=3.0)
            browser.screenshot(os.path.join(self.evidence_dir, "1-top-real.png"))
            browser.scroll_to("Array.prototype.find.call(document.querySelectorAll('h3'),function(e){return /Final Verification/.test(e.textContent);})")
            browser.screenshot(os.path.join(self.evidence_dir, "2-final-verification-real.png"))
            browser.scroll_to("document.querySelector('table')")
            browser.screenshot(os.path.join(self.evidence_dir, "3-road-map-real.png"))
            browser.screenshot(os.path.join(self.evidence_dir, "4-full-page-real.png"), full_page=True)
            probe = browser.eval("""(function(){
              var h=Array.prototype.find.call(document.querySelectorAll('h2'),function(e){return /Road Map/.test(e.textContent);}), last=null;
              for(var n=h?h.nextElementSibling:null;n&&!/^H[12]$/.test(n.tagName);n=n.nextElementSibling){if(n.tagName==='TABLE'){last=n;break;} var t=n.querySelector&&n.querySelector('table'); if(t){last=t;break;}}
              return {h1:(document.querySelector('h1')||{}).textContent,
                iframes:Array.prototype.map.call(document.querySelectorAll('iframe'),function(e){return e.getAttribute('src');}),
                roadRows:last?last.querySelectorAll('tbody tr').length:0};})()""")
            self.note("real view probe: %r" % probe)
        self.assertEqual((probe["h1"] or "").strip(), "Plan: Improve cross-plan's what")
        for demo_name in ("01-mock-cross-plan-run.html", "02-rendered-plan.html", "03-docs-principles-page.html"):
            self.assertTrue(any(f and f.endswith(demo_name) for f in probe["iframes"]), "%s not embedded" % demo_name)
        self.assertEqual(probe["roadRows"], 5, "the Road Map table must show its 5 Tasks")


if __name__ == "__main__":
    unittest.main()
