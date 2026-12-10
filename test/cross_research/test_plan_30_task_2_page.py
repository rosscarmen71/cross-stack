"""Task 30.2 (plan/plan-30/task-2.md): page.html and make-page.py turn any finished report into one Report Page with
the look of demos/01-report-page.html, which says exactly what the text says and loads nothing from elsewhere."""
import ast
import os
import re
import shutil
import subprocess
import sys
import unittest

from test.helpers.base import Check, path
from test.helpers.cdp import Browser
from test.helpers.plan_30 import DRAWINGS, SAMPLES, SCRIPT, TEMPLATE, sample
from test.cross_research.plan_30_page import CHROME_LABELS, expected, make, norm, read_page, scratch

DEMO = "plan/plan-30/demos/01-report-page.html"
DEMO_CASE = {"login": "login", "tiny": "tiny", "brainstorm": "brain", "options": "options", "agreed": "agreed",
             "unknown": "unknown", "login-stopped": "login"}


class PageCheck(Check):
    PLAN = "30"
    GROUP = "task-2"

    def setUp(self):
        super().setUp()
        self.tmp = scratch()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)
        super().tearDown()

    def page(self, what, saved=False, name=None):
        self.require(SCRIPT)
        self.require(TEMPLATE)
        return make(what, self.tmp, saved=saved, name=name)


class TheFiles(PageCheck):
    def test_script_uses_the_standard_library_only(self):
        tree = ast.parse(self.require(SCRIPT))
        mods = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        mods |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        self.note("imports: %r" % sorted(mods))
        allowed = {"argparse", "json", "re", "sys", "pathlib", "os", "html", "tempfile"}
        self.assertEqual(sorted(mods - allowed), [])

    def test_only_the_data_block_is_filled_in(self):
        """How: only the template's data block changes when a page is made."""
        _, page, url = self.page("login")
        with open(page, encoding="utf-8") as handle:
            made = handle.read()
        block = re.compile(r'(<script type="application/json" id="report-data">).*?(</script>)', re.S)
        self.assertEqual(block.sub(r"\1\2", made), block.sub(r"\1\2", self.require(TEMPLATE)))
        self.assertTrue(url.startswith("file://") and url.endswith(".html"), url)

    def test_page_defaults_to_the_report_path_ending_html(self):
        report = os.path.join(self.tmp, "03-login.md")
        shutil.copy(os.path.join(path("test/fixtures/plan-30/samples"), "login.md"), report)
        subprocess.run([sys.executable, path(SCRIPT), report], check=True, capture_output=True, timeout=60)
        self.assertTrue(os.path.isfile(os.path.join(self.tmp, "03-login.html")))

    def test_one_file_that_loads_nothing_from_elsewhere(self):
        """Must-have 6: the page holds no http or https address it loads (scripts, styles, images, frames,
        fonts or CSS url())."""
        _, page, _ = self.page("login")
        with open(page, encoding="utf-8") as handle:
            html = handle.read()
        loads = re.findall(r"""(?:src|srcset|data)\s*=\s*["']?https?:|<link[^>]+href\s*=\s*["']?https?:|"""
                           r"""url\(\s*["']?https?:|@import""", html, re.I)
        self.note("loading addresses: %r" % loads)
        self.assertEqual(loads, [])


class SaysWhatTheTextSays(PageCheck):
    """Must-have 2: on each of the 7 samples, every line and source link of the text is on the page, every piece of
    text on the page is in the text apart from the page's own labels, and the headings come in the text's order."""

    def check_sample(self, name):
        text = sample(name)
        _, page, _ = self.page(name)
        lines, urls, headings = expected(text)
        with Browser(1280, 900) as b:
            b.goto("file://" + page, settle=0.3)
            nodes, hrefs, heads = read_page(b)
        whole = norm(" ".join(n["text"] for n in nodes))
        report = norm(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text))
        missing = [l for l in lines if norm(l) not in whole]
        added = [n["text"] for n in nodes if not n["label"] and norm(n["text"]) not in report]
        labels = sorted({n["text"] for n in nodes if n["label"]} - CHROME_LABELS)
        lost_links = [u for u in urls if u not in hrefs]
        self.note("%s: %d lines, %d urls, %d page text nodes" % (name, len(lines), len(urls), len(nodes)))
        self.note("missing from the page: %r\nadded by the page: %r\nunknown labels: %r\nlinks lost: %r"
                  % (missing, added, labels, lost_links))
        self.note("headings in the text: %r\nheadings on the page: %r" % (headings, heads))
        self.assertEqual(missing, [], "lines of the text not on the page")
        self.assertEqual(added, [], "text on the page that is not in the report")
        self.assertEqual(labels, [], "labels outside the page's own set")
        self.assertEqual(lost_links, [], "source links not on the page")
        self.assertEqual([norm(h) for h in heads], [norm(h) for h in headings], "headings out of order")


for _name in SAMPLES:
    setattr(SaysWhatTheTextSays, "test_sample_%s" % _name.replace("-", "_"),
            lambda self, n=_name: self.check_sample(n))


class LooksLikeDemo01(PageCheck):
    """FV: each sample's page is screenshotted beside its case of demo 01, and the parts the demo spec names are
    there: camps side by side and drawn, notes in the margin, rules apart, old sources and guesses marked."""

    def shoot(self, b, name, page, width=1280):
        b.goto("file://" + page, settle=0.3)
        b.screenshot(os.path.join(self.evidence_dir, "%s-%d.png" % (name, width)), full_page=True)

    def test_screenshots_of_each_sample_beside_demo_01(self):
        with Browser(1280, 900) as b:
            for name in SAMPLES:
                _, page, _ = self.page(name)
                self.shoot(b, name, page)
                b.goto("file://" + path(DEMO), settle=0.3)
                b.eval("document.querySelector('[data-case=\"%s\"]').click()" % DEMO_CASE[name])
                if name == "login-stopped":
                    b.eval("document.getElementById('partway').click()")
                b.screenshot(os.path.join(self.evidence_dir, "%s-demo-01.png" % name), full_page=True)
                self.note("%s: %s-1280.png beside %s-demo-01.png" % (name, name, name))
        shots = [f for f in os.listdir(self.evidence_dir) if f.endswith(".png")]
        self.assertEqual(len(shots), 2 * len(SAMPLES))

    def probe(self, name, js, width=1280):
        _, page, _ = self.page(name)
        with Browser(width, 900) as b:
            b.goto("file://" + page, settle=0.3)
            out = b.eval(js)
        self.note("%s: %r" % (name, out))
        return out

    def test_camps_sit_side_by_side_each_starting_with_a_drawing_of_one_kind_and_size(self):
        for name, count in (("login", 2), ("options", 3), ("brainstorm", 4)):
            groups = self.probe(name, r"""[...document.querySelectorAll('.cols:not(.one-way)')].map(g => {
              const cols = [...g.children];
              return {tops: cols.map(c => Math.round(c.getBoundingClientRect().top)),
                      first: cols.map(c => (c.querySelector(':scope > h4') ? c.children[1] : c.children[0]).className),
                      heights: cols.map(c => c.querySelector('.drawing').offsetHeight)};
            })""")
            self.assertTrue(groups, "%s has no side-by-side group" % name)
            g = groups[0]
            self.assertEqual(len(g["tops"]), count)
            self.assertEqual(len(set(g["first"])), 1, "%s: drawings of different kinds %r" % (name, g["first"]))
            self.assertTrue(g["first"][0].startswith("drawing d-"), g["first"])
            self.assertEqual(len(set(g["tops"][:2])), 1, "%s: the first two are not side by side" % name)
            rows = {}
            for top, h in zip(g["tops"], g["heights"]):
                rows.setdefault(top, set()).add(h)
            self.assertTrue(all(len(hs) == 1 for hs in rows.values()), "%s: drawings differ in size %r"
                            % (name, rows))

    def test_each_comment_on_your_idea_sits_beside_its_question(self):
        notes = self.probe("login", r"""[...document.querySelectorAll('.margin .note')].map(n => {
          const main = n.closest('.q').querySelector('.main');
          return {beside: Math.abs(n.getBoundingClientRect().top - main.getBoundingClientRect().top) < 40,
                  question: main.querySelector('h3').textContent, note: n.textContent.slice(0, 40)};
        })""")
        self.assertEqual([n["question"] for n in notes], ["What is mostly agreed", "Where people disagree: Passkeys or "
                         "passwords?", "Official rules (kept apart from advice)"])
        self.assertTrue(all(n["beside"] for n in notes))

    def test_rules_apart_old_sources_guesses_and_similar_things_marked(self):
        login = self.probe("login", r"""({rules: [...document.querySelectorAll('.main.rules h3')].map(h => h.textContent),
          old: [...document.querySelectorAll('.old')].map(o => getComputedStyle(o, '::before').content)})""")
        self.assertEqual(login["rules"], ["Official rules (kept apart from advice)"] * 2)
        self.assertTrue(login["old"] and all("OLD" in c for c in login["old"]))
        unknown = self.probe("unknown", r"""['.guess', '.similar'].map(s => [...document.querySelectorAll(s)].map(e =>
          getComputedStyle(e, '::before').content + ' | ' + e.textContent.slice(0, 30)))""")
        self.assertTrue(any("GUESS, NOT A FACT" in g for g in unknown[0]), unknown)
        self.assertTrue(any("SIMILAR, NOT THE SAME" in g for g in unknown[1]), unknown)

    def test_every_source_shows_its_date(self):
        dates = self.probe("login", "[...document.querySelectorAll('.src li')].map(li => !!li.querySelector('.date'))")
        self.assertTrue(dates and all(dates))

    def test_nothing_is_folded_away(self):
        hidden = self.probe("login", r"""[...document.querySelectorAll('#page *')].filter(e =>
          e.textContent.trim() && (e.tagName === 'DETAILS' || getComputedStyle(e).display === 'none'
          || getComputedStyle(e).visibility === 'hidden')).length""")
        self.assertEqual(hidden, 0)

    def test_stopped_partway_warns_at_the_top_and_marks_the_missing_part_in_place(self):
        out = self.probe("login-stopped", r"""(() => {
          const kids = [...document.getElementById('page').children];
          const at = c => kids.findIndex(k => k.matches(c) || k.querySelector(':scope > ' + c));
          const heads = kids.map((k, i) => [i, k.textContent.slice(0, 7)]).filter(x => x[1].startsWith('Part '));
          return {warn: document.querySelector('header .warn-top').textContent, missing: at('.missing'),
                  box: document.querySelector('.missing').textContent, parts: heads};
        })()""")
        self.assertIn("Stopped partway", out["warn"])
        self.assertIn('Not finished: Part 2, "How long people should stay signed in"', out["box"])
        self.assertIn("Ask again in the chat", out["box"])
        part3 = [i for i, t in out["parts"] if t.startswith("Part 3")][0]
        self.assertLess(out["missing"], part3)
        self.assertGreater(out["missing"], out["parts"][0][0])

    def test_unsaved_and_saved_say_so_at_the_top(self):
        self.assertEqual(self.probe("tiny", "document.querySelector('header [data-label]').textContent"),
                         'not saved · say "save that" in the chat to keep it')
        _, page, _ = self.page("tiny", saved=True)
        with Browser(1280, 900) as b:
            b.goto("file://" + page, settle=0.3)
            self.assertEqual(b.eval("document.querySelector('header [data-label]').textContent"), "saved in research/")


class NarrowAndOffline(PageCheck):
    def test_400_pixels_wide_stacks_camps_and_notes_and_cuts_nothing_off(self):
        for name in SAMPLES:
            _, page, _ = self.page(name)
            with Browser(400, 900) as b:
                b.goto("file://" + page, settle=0.3)
                out = b.eval(r"""({wide: document.documentElement.scrollWidth,
                  over: [...document.querySelectorAll('#page *')].filter(e => e.getBoundingClientRect().right > 401)
                        .map(e => e.className || e.tagName).slice(0, 5),
                  sideBySide: [...document.querySelectorAll('.cols')].filter(g => g.children.length > 1 &&
                        g.children[0].getBoundingClientRect().top === g.children[1].getBoundingClientRect().top).length,
                  notesBeside: [...document.querySelectorAll('.q')].filter(q => q.querySelector('.note') &&
                        q.lastChild.getBoundingClientRect().top < q.firstChild.getBoundingClientRect().bottom).length})""")
                b.screenshot(os.path.join(self.evidence_dir, "%s-400.png" % name), full_page=True)
            self.note("%s: %r" % (name, out))
            self.assertLessEqual(out["wide"], 400, name)
            self.assertEqual(out["over"], [], name)
            self.assertEqual(out["sideBySide"], 0, name)
            self.assertEqual(out["notesBeside"], 0, name)

    def test_with_the_network_off_the_page_looks_the_same(self):
        """Must-have 6: a screenshot with the network off is byte-for-byte the one with it on, and the page asked
        for no resource."""
        for name in SAMPLES:
            _, page, _ = self.page(name)
            with Browser(1280, 900) as b:
                b.call("Network.enable")
                b.goto("file://" + page, settle=0.3)
                on = b.screenshot(os.path.join(self.evidence_dir, "%s-online.png" % name), full_page=True)
                fetched = b.eval("performance.getEntriesByType('resource').map(r => r.name)")
                b.call("Network.emulateNetworkConditions", offline=True, latency=0, downloadThroughput=0,
                       uploadThroughput=0)
                b.goto("file://" + page, settle=0.3)
                off = b.screenshot(os.path.join(self.evidence_dir, "%s-offline.png" % name), full_page=True)
            with open(on, "rb") as a, open(off, "rb") as c:
                same = a.read() == c.read()
            self.note("%s: resources %r, same: %s" % (name, fetched, same))
            self.assertEqual(fetched, [], name)
            self.assertTrue(same, name)


class Drawings(PageCheck):
    """task-2-demos/01-drawing-kinds.spec.md: each kind is drawn its own way with exactly the block's words, and a
    block that breaks its rules is shown as its text."""

    def report(self, kind, body):
        return ("## Part 1 (narrow): Drawings\n### best-practice\n#### Where people disagree: x\n"
                "**Camp 1: One**\n```drawing %s\n%s\n```\n- How it works: words.\n" % (kind, body))

    def drawn(self, kind, body):
        _, page, _ = self.page(self.report(kind, body), name=kind)
        with Browser(1280, 900) as b:
            b.goto("file://" + page, settle=0.3)
            out = b.eval(r"""(() => { const d = document.querySelector('.drawing');
              return {cls: d.className, boxes: d.querySelectorAll('.box').length, arrows: d.querySelectorAll('.arrow').length,
                rows: [...d.querySelectorAll('.row')].map(r => r.textContent), panels: d.querySelectorAll(':scope > div').length,
                sboxes: d.querySelectorAll('.sbox').length, pre: d.querySelector('pre') ? d.querySelector('pre').textContent : null,
                text: d.innerText}; })()""")
        self.note("%s: %r" % (kind, out))
        return out

    def test_steps_are_boxes_joined_by_arrows(self):
        out = self.drawn("steps", DRAWINGS["steps"])
        self.assertEqual((out["boxes"], out["arrows"]), (3, 2))
        self.assertEqual(norm(out["text"]), norm(DRAWINGS["steps"]))

    def test_tree_is_one_row_per_item(self):
        out = self.drawn("tree", DRAWINGS["tree"])
        self.assertEqual(out["rows"], ["recipes/", "mains/", "desserts/"])

    def test_before_after_is_two_labelled_panels(self):
        out = self.drawn("before-after", DRAWINGS["before-after"])
        self.assertEqual(out["panels"], 2)
        self.assertEqual(norm(out["text"]), norm(DRAWINGS["before-after"]))

    def test_screen_is_one_box_per_bracket(self):
        out = self.drawn("screen", DRAWINGS["screen"])
        self.assertEqual(out["sboxes"], 2)
        self.assertEqual(norm(out["text"]), norm(DRAWINGS["screen"]))

    def test_a_block_it_cannot_read_is_shown_as_its_text(self):
        out = self.drawn("steps", 'Tap "Sign in" Fingerprint')
        self.assertEqual(out["pre"], 'Tap "Sign in" Fingerprint')

    def test_a_part_it_does_not_know_is_still_shown_as_text(self):
        """How: an unknown part is shown as plain text, so nothing is lost."""
        text = ("## Part 1 (broad): Odd\n**TL;DR** Short.\n### principles\n**F1** · high: A rule.\n"
                "  _Why high: two sources._\n  - [A](https://example.org/a) · primary · 2025-01\n  Why it holds: because.\n"
                "#### A heading nobody planned\nSome words ~~here~~ and | a | table |\n```\nraw block\n```\n"
                "## Assumptions\n- The caller is a skill.\n")
        _, page, _ = self.page(text, name="odd")
        lines, _, _ = expected(text)
        with Browser(1280, 900) as b:
            b.goto("file://" + page, settle=0.3)
            whole = norm(" ".join(n["text"] for n in read_page(b)[0]))
        missing = [l for l in lines if norm(l) not in whole]
        self.note("missing: %r" % missing)
        self.assertEqual(missing, [])
        self.assertIn("raw block", whole)


if __name__ == "__main__":
    unittest.main()
