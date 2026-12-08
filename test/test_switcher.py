"""switcher: the one ready-made page that shows the versions of a "How should it look?" prototype (plan 19, task 19.2).

Each Check copies skills/cross-prototype/templates/switcher.html to a scratch folder, fills in versions the way
an agent does, opens it by file:// in headless Chrome and asserts what a person sees. Chrome runs without
--allow-file-access-from-files, so the page meets the same file:// limits a user's browser has.
"""
import contextlib
import html
import json
import os
import re
import shutil
import stat
import tempfile
import time
import unittest

from test.helpers.base import Check, ROOT
from test.helpers.cdp import Browser, find_chrome

TEMPLATE = os.path.join(ROOT, "skills", "cross-prototype", "templates", "switcher.html")
BLOCKS = re.compile(r"^<!-- version ([A-Z]) -->$.*?^<!-- end version \1 -->$\n", re.S | re.M)
REGION = re.compile(r"^<!-- version [A-Z] -->$.*^<!-- end version [A-Z] -->$\n", re.S | re.M)
STRICT = {}


def template_text():
    with open(TEMPLATE, encoding="utf-8") as handle:
        return handle.read()


def setUpModule():
    """A Chrome like the user's: the harness passes --allow-file-access-from-files, which this strips."""
    folder = tempfile.mkdtemp(prefix="switcher-chrome-")
    wrapper = os.path.join(folder, "chrome")
    with open(wrapper, "w") as handle:
        handle.write('#!/bin/sh\nn=$#\nwhile [ $n -gt 0 ]; do a="$1"; shift; n=$((n-1)); '
                     '[ "$a" = --allow-file-access-from-files ] || set -- "$@" "$a"; done\nexec "%s" "$@"\n' % find_chrome())
    os.chmod(wrapper, os.stat(wrapper).st_mode | stat.S_IXUSR)
    STRICT.update(folder=folder, old=os.environ.get("CHROME_PATH"), real=find_chrome(), wrapper=wrapper)
    os.environ["CHROME_PATH"] = wrapper


def tearDownModule():
    if STRICT["old"] is None:
        os.environ.pop("CHROME_PATH", None)
    else:
        os.environ["CHROME_PATH"] = STRICT["old"]
    shutil.rmtree(STRICT["folder"], ignore_errors=True)


@contextlib.contextmanager
def lenient():
    """Chrome with --allow-file-access-from-files, for the one Check that reads a frame loaded from another file."""
    os.environ["CHROME_PATH"] = STRICT["real"]
    try:
        with Browser() as browser:
            yield browser
    finally:
        os.environ["CHROME_PATH"] = STRICT["wrapper"]


def block(letter, name, fake, body, **extra):
    attrs = dict(letter=letter, name=name, fake=fake, **extra)
    shown = " ".join('data-%s="%s"' % (k, html.escape(v, quote=True)) for k, v in attrs.items())
    return "<!-- version %s -->\n<template %s>\n%s\n</template>\n<!-- end version %s -->\n" % (letter, shown, body, letter)


def fill(*blocks, template=None):
    text = template if template is not None else template_text()
    return REGION.sub(lambda m: "".join(blocks), text, count=1)


def only(text, letter):
    """What the program does to make a one-version page: cut every other block out by its delimiter lines."""
    return BLOCKS.sub(lambda m: m.group(0) if m.group(1) == letter else "", text)


def calendar(letter, name, fake, show, extra=""):
    body = """<style>:root{color-scheme:light dark}body{font:16px system-ui}</style>
<h1>%s</h1><form id="f"><input id="t" placeholder="Add an event"><button>Add</button></form><div id="out"></div>
<script>
const d = prototype.data; d.events ??= ['Dentist', 'Gym'];
prototype.watch(() => { out.innerHTML = %s });
f.onsubmit = e => { e.preventDefault(); d.events.push(t.value); t.value = ''; prototype.changed() };
%s</script>""" % (name, show, extra)
    return block(letter, name, fake, body)


MONTH = calendar("A", "Month", "The events are made up.", "'month: ' + d.events.join(' | ')")
LIST = calendar("B", "List", "The list is made up.", "'list: ' + d.events.join(' | ')")
NEXT = calendar("C", "Next thing only", "Only the first event is real-looking.", "'next: ' + d.events[0]")
BROKEN = block("C", "Next thing only", "Made up.", "<p>c</p><script>null.boom()</script>")
CALENDAR = (MONTH, LIST, NEXT)

FRAME = "[].find.call(document.querySelectorAll('#stage iframe'),function(f){return f.title.charAt(0)==%s})"
CUR = "document.querySelector('.slot.cur iframe')"


def has_text(frame_js, needle):
    """A JS expression that is true once the frame (a JS expression) shows the text; false while it is loading."""
    return "(function(){try{return %s.contentDocument.body.innerText.indexOf(%s)>=0}catch(e){return false}})()" % (frame_js, json.dumps(needle))


def contrast(a, b):
    def lum(css):
        r, g, bl = [int(float(x)) for x in re.findall(r"[\d.]+", css)[:3]]
        c = [(v / 255 / 12.92) if v / 255 <= 0.03928 else (((v / 255) + 0.055) / 1.055) ** 2.4 for v in (r, g, bl)]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


class SwitcherCheck(Check):
    PLAN = "19"
    GROUP = "task-2"

    def setUp(self):
        super().setUp()
        self.scratch = tempfile.mkdtemp(prefix="switcher-")
        self.path = os.path.join(self.scratch, "index.html")

    def tearDown(self):
        shutil.rmtree(self.scratch, ignore_errors=True)
        super().tearDown()

    def write(self, text, name="index.html"):
        full = os.path.join(self.scratch, name)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as handle:
            handle.write(text)

    def open(self, browser, *blocks, text=None):
        self.write(text if text is not None else fill(*blocks))
        browser.goto("file://" + self.path, settle=0.2)
        self.ready(browser)

    def ready(self, browser):
        self.until(browser, """[].every.call(document.querySelectorAll('#stage iframe'),function(f){
            try{return f.contentDocument.readyState=='complete'&&!!f.contentDocument.body}catch(e){return false}})
            && document.querySelectorAll('#stage iframe').length>0""", "the versions to load")

    def until(self, browser, expression, what, timeout=9.0):
        deadline = time.time() + timeout
        value = None
        while time.time() < deadline:
            value = browser.eval(expression)
            if value:
                return value
            time.sleep(0.15)
        self.fail("timed out waiting for %s (last value %r)" % (what, value))

    def buttons(self, b):
        return b.eval("[].map.call(document.querySelectorAll('#bar button'),function(x){return x.textContent})")

    def pressed(self, b):
        return b.eval("[].filter.call(document.querySelectorAll('#bar button'),function(x){return x.getAttribute('aria-pressed')=='true'})"
                      ".map(function(x){return x.textContent})")

    def shown(self, b):
        """Text of the version a person sees, or '' when the stage shows nothing."""
        return b.eval("""(function(){var f=%s; if(!f||getComputedStyle(f).visibility=='hidden') return '';
            try{return f.contentDocument.body.innerText}catch(e){return ''}})()""" % CUR)

    def visible_versions(self, b):
        return b.eval("[].filter.call(document.querySelectorAll('.slot'),function(s){return getComputedStyle(s).visibility=='visible'}).length")

    def inside(self, b, letter, js):
        return b.eval("(function(){var f=%s; return f && (function(w,document){return %s})(f.contentWindow,f.contentDocument)})()"
                      % (FRAME % json.dumps(letter), js))

    def click_button(self, b, label):
        pos = b.eval("""(function(){var x=[].find.call(document.querySelectorAll('#bar button'),function(y){return y.textContent==%s});
            if(!x) return null; var r=x.getBoundingClientRect(); return [r.left+r.width/2, r.top+r.height/2]})()""" % json.dumps(label))
        self.assertTrue(pos, "no button %r" % label)
        for kind in ("mousePressed", "mouseReleased"):
            b.call("Input.dispatchMouseEvent", type=kind, x=pos[0], y=pos[1], button="left", clickCount=1)
        time.sleep(0.2)

    def press(self, b, name):
        code = {"ArrowRight": 39, "ArrowLeft": 37}[name]
        for kind in ("rawKeyDown", "keyUp"):
            b.call("Input.dispatchKeyEvent", type=kind, key=name, code=name, windowsVirtualKeyCode=code, nativeVirtualKeyCode=code)
        time.sleep(0.2)

    def focus_in(self, b, letter, selector):
        self.assertTrue(self.inside(b, letter, "(w.focus(), document.querySelector(%s).focus(), document.activeElement==document.querySelector(%s))"
                                    % (json.dumps(selector), json.dumps(selector))), "could not focus %s" % selector)

    def flip(self, b, letter):
        self.click_button(b, next(x for x in self.buttons(b) if x.startswith(letter + ":")))

    def add_event(self, b, letter, text):
        self.focus_in(b, letter, "#t")
        b.call("Input.insertText", text=text)
        self.inside(b, letter, "document.querySelector('form button').click()")
        time.sleep(0.2)


class Opening(SwitcherCheck):
    def test_three_versions_show_a_with_a_button_for_each(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.assertEqual(self.buttons(b), ["A: Month", "B: List", "C: Next thing only"])
            self.assertEqual(self.pressed(b), ["A: Month"])
            self.assertIn("month: Dentist | Gym", self.shown(b))
            self.assertEqual(self.visible_versions(b), 1)
            self.assertEqual(b.eval("document.getElementById('fake').innerText"), "Fake: The events are made up.")

    def test_buttons_are_real_buttons_and_the_current_one_is_marked_for_screen_readers(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.assertEqual(b.eval("[].every.call(document.querySelectorAll('#bar button'),function(x){return x.tagName=='BUTTON'&&x.type=='button'})"), True)
            self.assertEqual(b.eval("[].map.call(document.querySelectorAll('#bar button'),function(x){return x.getAttribute('aria-pressed')})"),
                             ["true", "false", "false"])
            self.assertEqual(b.eval("document.getElementById('bar').getAttribute('role')+'/'+document.getElementById('bar').getAttribute('aria-label')"), "group/Versions")
            self.flip(b, "B")
            self.assertEqual(b.eval("[].map.call(document.querySelectorAll('#bar button'),function(x){return x.getAttribute('aria-pressed')})"),
                             ["false", "true", "false"])

    def test_the_shipped_template_opens_with_its_three_placeholder_versions(self):
        with Browser() as b:
            self.open(b, text=template_text())
            self.assertEqual(self.buttons(b), ["A: First idea", "B: Second idea", "C: Third idea"])
            self.assertIn("Replace this with the first version", self.shown(b))
            self.assertIn("Fake: Replace this with what is made up in version A.", b.eval("document.getElementById('fake').innerText"))

    def test_names_with_quotes_and_ampersands_show_as_typed(self):
        with Browser() as b:
            self.open(b, block("A", 'Tom & "Jerry" <b>', 'It says "hi" & more.', "<p>a</p>"), block("B", "Plain", "x", "<p>b</p>"))
            self.assertEqual(self.buttons(b), ['A: Tom & "Jerry" <b>', "B: Plain"])
            self.assertEqual(b.eval("document.getElementById('fake').innerText"), 'Fake: It says "hi" & more.')

    def test_version_content_may_hold_its_own_template_script_and_comments(self):
        body = """<!-- a comment: not shown -->
<template id="row"><li class="row">from the inner template</li></template><ul id="u"></ul>
<script>u.append(row.content.cloneNode(true)); u.append(Object.assign(document.createElement('li'), {textContent: 'script ran'}))</script>"""
        with Browser() as b:
            self.open(b, block("A", "Rich", "x", body), block("B", "Other", "x", "<p>b</p>"))
            text = self.shown(b)
            self.assertIn("from the inner template", text)
            self.assertIn("script ran", text)
            self.assertNotIn("a comment", text)

    def test_nothing_needs_the_internet(self):
        text = template_text()
        self.assertEqual(re.findall(r"""(?:src|href)=["']?(?:https?:)?//|url\(\s*["']?(?:https?:)?//|@import""", text), [])


class Flipping(SwitcherCheck):
    def test_clicking_a_button_shows_that_version_in_place_of_the_other(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.flip(b, "B")
            self.assertEqual(self.pressed(b), ["B: List"])
            self.assertIn("list: Dentist | Gym", self.shown(b))
            self.assertEqual(self.visible_versions(b), 1)
            self.assertFalse(b.eval("document.body.innerText").count("month:"))
            self.flip(b, "C")
            self.assertIn("next: Dentist", self.shown(b))

    def test_arrow_keys_flip_and_wrap_around(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.press(b, "ArrowRight")
            self.assertEqual(self.pressed(b), ["B: List"])
            self.press(b, "ArrowRight")
            self.press(b, "ArrowRight")
            self.assertEqual(self.pressed(b), ["A: Month"])
            self.press(b, "ArrowLeft")
            self.assertEqual(self.pressed(b), ["C: Next thing only"])
            self.assertIn("next: Dentist", self.shown(b))

    def test_arrow_keys_flip_when_focus_is_inside_a_version(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.focus_in(b, "A", "form button")
            self.press(b, "ArrowRight")
            self.assertEqual(self.pressed(b), ["B: List"])
            self.focus_in(b, "B", "form button")
            self.press(b, "ArrowLeft")
            self.assertEqual(self.pressed(b), ["A: Month"])

    def test_arrow_keys_do_nothing_while_something_is_being_typed_in(self):
        fields = {"text box": '<input id="x">', "select": '<select id="x"><option>one<option>two</select>',
                  "textarea": '<textarea id="x"></textarea>', "editable element": '<div id="x" contenteditable>edit me</div>',
                  "search box": '<input id="x" type="search">'}
        for name, markup in fields.items():
            with self.subTest(name), Browser() as b:
                self.open(b, block("A", "One", "x", markup), block("B", "Two", "x", "<p>b</p>"))
                self.focus_in(b, "A", "#x")
                self.press(b, "ArrowRight")
                self.assertEqual(self.pressed(b), ["A: One"], "an arrow key flipped while the %s was in use" % name)
                self.assertTrue(self.inside(b, "A", "document.activeElement.id=='x'"))
                self.inside(b, "A", "document.activeElement.blur()")
                self.press(b, "ArrowRight")
                self.assertEqual(self.pressed(b), ["B: Two"], "arrows should flip again once the %s is left" % name)

    def test_arrow_keys_do_nothing_in_the_page_when_a_text_box_has_focus_after_typing(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.add_event(b, "A", "Haircut")
            self.focus_in(b, "A", "#t")
            b.call("Input.insertText", text="abc")
            self.press(b, "ArrowLeft")
            self.assertEqual(self.pressed(b), ["A: Month"])
            self.assertEqual(self.inside(b, "A", "document.getElementById('t').value"), "abc")

    def test_a_version_that_handles_the_arrow_key_itself_keeps_the_page_where_it_is(self):
        body = '<button id="k">k</button><script>addEventListener("keydown", e => { if (e.key == "ArrowRight") e.preventDefault() })</script>'
        with Browser() as b:
            self.open(b, block("A", "One", "x", body), block("B", "Two", "x", "<p>b</p>"))
            self.focus_in(b, "A", "#k")
            self.press(b, "ArrowRight")
            self.assertEqual(self.pressed(b), ["A: One"])
            self.press(b, "ArrowLeft")
            self.assertEqual(self.pressed(b), ["B: Two"])

    def test_keys_with_modifiers_do_not_flip(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            for kind in ("rawKeyDown", "keyUp"):
                b.call("Input.dispatchKeyEvent", type=kind, key="ArrowRight", code="ArrowRight", modifiers=1,
                       windowsVirtualKeyCode=39, nativeVirtualKeyCode=39)
            time.sleep(0.2)
            self.assertEqual(self.pressed(b), ["A: Month"])


class SharedData(SwitcherCheck):
    def test_an_event_added_in_one_version_is_there_in_another(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.add_event(b, "A", "Haircut")
            self.assertIn("month: Dentist | Gym | Haircut", self.shown(b))
            self.flip(b, "B")
            self.assertIn("list: Dentist | Gym | Haircut", self.shown(b))
            self.add_event(b, "B", "Piano")
            self.flip(b, "A")
            self.assertIn("month: Dentist | Gym | Haircut | Piano", self.shown(b))

    def test_the_data_survives_a_live_update_of_a_version(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.add_event(b, "A", "Haircut")
            self.write(fill(MONTH, calendar("B", "List", "The list is made up.", "'LIST v2: ' + d.events.join(' | ')"), NEXT))
            self.until(b, has_text((FRAME % '"B"'), 'LIST v2'), "B to update")
            self.flip(b, "B")
            self.assertIn("LIST v2: Dentist | Gym | Haircut", self.shown(b))
            self.add_event(b, "B", "Piano")
            self.flip(b, "A")
            self.assertIn("Piano", self.shown(b))

    def test_it_works_when_only_one_version_is_left(self):
        with Browser() as b:
            self.open(b, text=only(fill(*CALENDAR), "B"))
            self.assertIn("list: Dentist | Gym", self.shown(b))
            self.add_event(b, "B", "Haircut")
            self.assertIn("list: Dentist | Gym | Haircut", self.shown(b))
            self.write(fill(calendar("B", "List", "x", "'LIST v2: ' + d.events.join(' | ')")))
            self.until(b, has_text((FRAME % '"B"'), 'LIST v2: Dentist | Gym | Haircut'), "B to update")

    def test_watchers_of_a_version_that_was_replaced_are_not_called_again(self):
        probe = "window.top.__calls = (window.top.__calls || 0) + 1;"
        with Browser() as b:
            self.open(b, calendar("A", "Month", "x", "'a'", extra="prototype.watch(() => {%s});" % probe), MONTH.replace('"A"', '"B"').replace(">Month<", ">List<"))
            self.until(b, "window.__calls==1", "A's watcher to run once")
            self.write(fill(calendar("A", "Month", "x", "'a2'"), MONTH.replace('"A"', '"B"').replace(">Month<", ">List<")))
            self.until(b, has_text((FRAME % '"A"'), 'a2'), "A to update")
            self.add_event(b, "A", "Haircut")
            self.assertEqual(b.eval("window.__calls"), 1)

    def test_versions_do_not_leak_styles_scripts_or_globals_into_each_other(self):
        a = block("A", "One", "x", "<style>body{background:rgb(255,0,0)}p{color:rgb(0,0,255)}</style><p>a</p><script>var leak = 1</script>")
        c = block("B", "Two", "x", "<p id='p'>b</p><script>window.sawLeak = typeof leak</script>")
        with Browser() as b:
            self.open(b, a, c)
            self.assertEqual(self.inside(b, "B", "w.sawLeak"), "undefined")
            self.assertEqual(self.inside(b, "B", "getComputedStyle(document.body).backgroundColor"), "rgba(0, 0, 0, 0)")
            self.assertEqual(self.inside(b, "B", "getComputedStyle(document.getElementById('p')).color"), "rgb(0, 0, 0)")
            self.assertNotEqual(b.eval("getComputedStyle(document.body).backgroundColor"), "rgb(255, 0, 0)")


class LiveUpdate(SwitcherCheck):
    def mark_all(self, b):
        for letter in "ABC":
            self.inside(b, letter, "(w.__m = 1)")

    def marked(self, b, letter):
        return self.inside(b, letter, "!!w.__m")

    def test_a_changed_version_shows_without_reload_and_the_others_keep_their_state(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.mark_all(b)
            self.add_event(b, "A", "Haircut")
            b.eval("window.__page = 1")
            self.write(fill(MONTH, calendar("B", "List", "x", "'LIST v2'"), NEXT))
            self.until(b, has_text((FRAME % '"B"'), 'LIST v2'), "B to update")
            self.assertEqual(b.eval("window.__page"), 1, "the page itself was reloaded")
            self.assertEqual(self.pressed(b), ["A: Month"], "the page left the version the user was on")
            self.assertTrue(self.marked(b, "A") and self.marked(b, "C"), "unchanged versions were reloaded")
            self.assertFalse(self.marked(b, "B"))
            self.assertIn("Haircut", self.shown(b))
            self.flip(b, "B")
            self.assertIn("LIST v2", self.shown(b))

    def test_the_page_stays_on_the_version_being_looked_at_when_that_one_changes(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.flip(b, "B")
            self.write(fill(MONTH, calendar("B", "List", "x", "'LIST v2'"), NEXT))
            self.until(b, has_text(CUR, 'LIST v2'), "B to update")
            self.assertEqual(self.pressed(b), ["B: List"])

    def test_a_renamed_version_gets_its_new_name_and_keeps_its_state(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.mark_all(b)
            self.write(fill(MONTH, LIST.replace('data-name="List"', 'data-name="Agenda"').replace('data-fake="The list is made up."', 'data-fake="New fake."'), NEXT))
            self.until(b, "[].some.call(document.querySelectorAll('#bar button'),function(x){return x.textContent=='B: Agenda'})", "the rename")
            self.assertTrue(self.marked(b, "B"), "a rename alone must not reload the version")
            self.flip(b, "B")
            self.assertEqual(b.eval("document.getElementById('fake').innerText"), "Fake: New fake.")

    def test_added_and_removed_versions_show_up(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.mark_all(b)
            self.write(fill(MONTH, LIST, NEXT, calendar("D", "Two weeks", "x", "'two weeks'")))
            self.until(b, "document.querySelectorAll('#bar button').length==4", "version D to appear")
            self.assertEqual(self.buttons(b)[-1], "D: Two weeks")
            self.assertTrue(self.marked(b, "A") and self.marked(b, "B") and self.marked(b, "C"))
            self.flip(b, "D")
            self.assertIn("two weeks", self.shown(b))
            self.write(fill(MONTH, NEXT))
            self.until(b, "document.querySelectorAll('#bar button').length==2", "B and D to go")
            self.assertEqual(self.buttons(b), ["A: Month", "C: Next thing only"])
            self.assertEqual(self.pressed(b), ["C: Next thing only"], "the removed current version should hand over to the nearest one left")
            self.assertIn("next:", self.shown(b))
            self.assertFalse(b.eval("!!(%s)" % (FRAME % '"B"')), "a removed version still has a frame")
            self.assertFalse(b.eval("!!(%s)" % (FRAME % '"D"')))

    def test_going_down_to_one_version_hides_the_buttons_and_coming_back_shows_them(self):
        with Browser() as b:
            self.open(b, *CALENDAR)
            self.write(fill(LIST))
            self.until(b, "document.getElementById('bar').getBoundingClientRect().height==0", "the buttons to go")
            self.assertIn("list:", self.shown(b))
            self.write(fill(MONTH, LIST))
            self.until(b, "document.querySelectorAll('#bar button').length==2", "the buttons to return")

    def test_a_file_caught_halfway_through_a_write_does_not_blank_the_page(self):
        full = fill(*CALENDAR)
        cuts = {"inside a block": full.index("<h1>List</h1>") + 6, "between blocks": full.index("<!-- version C -->"),
                "inside the script": full.index("const read") + 40, "empty": 0}
        with Browser() as b:
            self.open(b, text=full)
            self.inside(b, "A", "(w.__m = 1)")
            for name, at in cuts.items():
                self.write(full[:at])
                time.sleep(3.2)
                self.assertEqual(self.buttons(b), ["A: Month", "B: List", "C: Next thing only"], "buttons changed with a file cut %s" % name)
                self.assertIn("month:", self.shown(b))
                self.assertTrue(self.inside(b, "A", "!!w.__m"), "A reloaded with a file cut %s" % name)
            self.write(fill(MONTH, calendar("B", "List", "x", "'LIST v2'"), NEXT))
            self.until(b, has_text((FRAME % '"B"'), 'LIST v2'), "the finished file to show")

    def test_a_data_src_version_reloads_when_its_rev_changes(self):
        self.write("<p>one v1</p>", "b/index.html")
        src = block("B", "Own page", "Its own data.", "<p>never shown</p>", src="b/index.html", rev="1")
        with lenient() as b:
            self.open(b, MONTH, src)
            self.flip(b, "B")
            self.assertEqual(b.eval("(%s).getAttribute('src')" % CUR), "b/index.html")
            self.assertEqual(b.eval("(%s).hasAttribute('srcdoc')" % CUR), False)
            self.write("<p>one v2</p>", "b/index.html")
            time.sleep(2.2)
            self.assertIn("one v1", self.shown(b), "the file changed but data-rev did not, so the version must stay as it was")
            self.write(fill(MONTH, block("B", "Own page", "Its own data.", "<p>never shown</p>", src="b/index.html", rev="2")))
            self.until(b, has_text(CUR, 'one v2'), "the new file to show")


class Broken(SwitcherCheck):
    def test_a_version_that_throws_says_so_and_the_others_still_work(self):
        with Browser() as b:
            self.open(b, MONTH, LIST, BROKEN)
            self.flip(b, "C")
            text = b.eval("document.querySelector('.slot.cur').innerText")
            self.assertIn("Version C has stopped working.", text)
            self.assertEqual(self.shown(b), "", "the broken version's own content is still visible")
            self.assertEqual(b.eval("""(function(){var m=document.querySelector('.slot.cur .broken').getBoundingClientRect(),
                s=document.getElementById('stage').getBoundingClientRect(), hit=document.elementFromPoint(m.left+20,m.top+20);
                return m.top>=s.top&&m.bottom<=s.bottom&&!!hit&&hit.closest('.broken')!=null})()"""), True,
                "the message is not on screen inside the stage")
            self.flip(b, "A")
            self.assertIn("month: Dentist | Gym", self.shown(b))
            self.assertNotIn("stopped working", b.eval("document.querySelector('.slot.cur').innerText"))
            self.add_event(b, "A", "Haircut")
            self.flip(b, "B")
            self.assertIn("list: Dentist | Gym | Haircut", self.shown(b))
            self.assertEqual(self.buttons(b), ["A: Month", "B: List", "C: Next thing only"])

    def test_an_unhandled_promise_rejection_and_a_later_error_also_stop_a_version(self):
        rejects = block("B", "Rejects", "x", "<p>b</p><script>Promise.reject(new Error('nope'))</script>")
        later = block("C", "Later", "x", "<p>c</p><script>setTimeout(() => { throw new Error('late') }, 300)</script>")
        with Browser() as b:
            self.open(b, MONTH, rejects, later)
            time.sleep(0.6)
            self.flip(b, "B")
            self.assertIn("Version B has stopped working.", b.eval("document.querySelector('.slot.cur').innerText"))
            self.flip(b, "C")
            self.assertIn("Version C has stopped working.", b.eval("document.querySelector('.slot.cur').innerText"))
            self.flip(b, "A")
            self.assertIn("month:", self.shown(b))

    def test_a_syntax_error_and_a_throwing_watcher_stop_only_their_version(self):
        syntax = block("B", "Syntax", "x", "<p>b</p><script>let = = 1</script>")
        watcher = block("C", "Watcher", "x", "<p>c</p><script>prototype.watch(() => { if (prototype.data.go) throw new Error('bad') })</script>")
        with Browser() as b:
            self.open(b, MONTH, syntax, watcher)
            self.flip(b, "B")
            self.assertIn("Version B has stopped working.", b.eval("document.querySelector('.slot.cur').innerText"))
            self.flip(b, "C")
            self.assertNotIn("stopped working", b.eval("document.querySelector('.slot.cur').innerText"))
            b.eval("window.__switcher.api(3).data.go = 1; window.__switcher.api(3).changed()")
            self.assertIn("Version C has stopped working.", b.eval("document.querySelector('.slot.cur').innerText"))

    def test_once_the_agent_fixes_it_the_live_update_brings_it_back(self):
        with Browser() as b:
            self.open(b, MONTH, LIST, BROKEN)
            self.flip(b, "C")
            self.assertIn("stopped working", b.eval("document.querySelector('.slot.cur').innerText"))
            self.inside(b, "A", "(w.__m = 1)")
            self.write(fill(MONTH, LIST, NEXT))
            self.until(b, has_text(CUR, 'next: Dentist'), "C to come back")
            self.assertNotIn("stopped working", b.eval("document.querySelector('.slot.cur').innerText"))
            self.assertTrue(self.inside(b, "A", "!!w.__m"))
            self.assertEqual(self.pressed(b), ["C: Next thing only"])


class OneVersion(SwitcherCheck):
    def test_one_version_has_no_buttons_and_still_says_what_is_fake(self):
        with Browser() as b:
            self.open(b, block("A", "Only", "The one thing is made up.", "<p>just me</p>"))
            self.assertEqual(b.eval("document.querySelectorAll('#bar button').length"), 0)
            self.assertEqual(b.eval("document.getElementById('bar').getBoundingClientRect().height"), 0)
            self.assertEqual(b.eval("document.getElementById('bar').offsetParent"), None)
            self.assertIn("just me", self.shown(b))
            self.assertEqual(b.eval("document.getElementById('fake').innerText"), "Fake: The one thing is made up.")
            self.press(b, "ArrowRight")
            self.assertIn("just me", self.shown(b))

    def test_cutting_the_other_blocks_out_leaves_a_working_page_with_only_that_version(self):
        full = fill(*CALENDAR)
        for letter, name, fake in (("A", "Month", "The events are made up."), ("B", "List", "The list is made up."),
                                   ("C", "Next thing only", "Only the first event is real-looking.")):
            with self.subTest(letter), Browser() as b:
                cut = only(full, letter)
                for other in (m for m in "ABC" if m != letter):
                    self.assertNotIn("<!-- version %s -->" % other, cut)
                self.assertNotIn("data-letter=\"%s\"" % next(m for m in "ABC" if m != letter), cut)
                for other_name, other_fake in (("Month", "The events are made up."), ("List", "The list is made up."), ("Next thing only", "Only the first event")):
                    if other_name != name:
                        self.assertNotIn('data-name="%s"' % other_name, cut)
                        self.assertNotIn("<h1>%s</h1>" % other_name, cut)
                        self.assertNotIn(other_fake, cut)
                self.open(b, text=cut)
                self.assertEqual(b.eval("document.querySelectorAll('#stage iframe').length"), 1)
                self.assertEqual(b.eval("document.querySelectorAll('#bar button').length"), 0)
                self.assertEqual(b.eval("document.getElementById('fake').innerText"), "Fake: " + fake)
                self.assertIn(name, self.shown(b))

    def test_the_shipped_template_keeps_each_version_only_inside_its_block(self):
        text = template_text()
        found = BLOCKS.findall(text)
        self.assertEqual(found, ["A", "B", "C"])
        for letter, name, fake in (("A", "First idea", "version A."), ("B", "Second idea", "version B."), ("C", "Third idea", "version C.")):
            cut = only(text, letter)
            for other, other_name, other_fake in (("A", "First idea", "version A."), ("B", "Second idea", "version B."), ("C", "Third idea", "version C.")):
                if other != letter:
                    self.assertNotIn(other_name, cut)
                    self.assertNotIn("Replace this with the %s" % {"A": "first", "B": "second", "C": "third"}[other], cut)
                    self.assertNotIn(other_fake, cut)

    def test_the_marked_part_tells_the_agent_what_to_fill_in_and_the_shared_data_interface(self):
        text = template_text()
        self.assertContainsAll(text, [r"HOW TO FILL IN", r"ONLY the version blocks", r"data-letter", r"data-name", r"data-fake",
                                      r"data-src", r"data-rev", r"prototype\.data", r"prototype\.changed\(\)", r"prototype\.watch\(",
                                      r"Never change the HTML"], "the template's instructions")


class Layout(SwitcherCheck):
    LONG = ["A very long name that keeps going and going " + "Supercalifragilisticexpialidocious" * 2 + " number %d" % n for n in range(5)]

    def five(self):
        return [block(chr(65 + i), self.LONG[i], "Everything here is made up, including a very long fake sentence " + "that goes on " * 8,
                      "<style>html,body{margin:0;height:100%%}footer{position:fixed;bottom:0;left:0;right:0;background:rgb(0,160,0);height:30px}</style>"
                      "<p>version %d</p><footer id=f>bottom of the version</footer>" % i) for i in range(5)]

    def check_layout(self, b, width, height):
        r = b.eval("""(function(){function box(e){var r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom}}
            var f=document.querySelector('.slot.cur iframe'), bar=document.getElementById('bar'), fake=document.getElementById('fake');
            var hit=document.elementFromPoint(innerWidth/2, box(f).b-2);
            return {frame:box(f), bar:box(bar), fake:box(fake), hit:hit&&hit.tagName, scrollW:document.documentElement.scrollWidth,
              scrollH:document.documentElement.scrollHeight, barOverflowX:bar.scrollWidth>bar.clientWidth,
              buttons:[].map.call(bar.querySelectorAll('button'),box)}})()""")
        self.note(json.dumps(r))
        self.assertGreater(r["frame"]["b"] - r["frame"]["t"], 60, "the version has no room")
        self.assertLessEqual(r["frame"]["b"], r["bar"]["t"] + 0.5, "the buttons cover the version")
        self.assertLessEqual(r["bar"]["b"], r["fake"]["t"] + 0.5, "the fake line covers the buttons")
        self.assertLessEqual(r["fake"]["b"], height + 0.5, "the fake line runs off the window")
        self.assertEqual(r["hit"], "IFRAME", "something sits on the bottom of the version")
        self.assertLessEqual(r["scrollW"], width, "the page scrolls sideways")
        self.assertFalse(r["barOverflowX"])
        for box in r["buttons"]:
            self.assertGreaterEqual(box["l"], 0)
            self.assertLessEqual(box["r"], width + 0.5)

    def test_long_names_in_a_narrow_window_never_cover_the_version(self):
        for width, height in ((320, 480), (360, 300), (900, 700)):
            with self.subTest("%dx%d" % (width, height)), Browser(width, height) as b:
                self.open(b, *self.five())
                self.check_layout(b, width, height)
                self.flip(b, "E") if height > 400 else b.eval("document.querySelector('#bar button:last-child').click()")
                self.check_layout(b, width, height)

    def test_light_and_dark_both_stay_readable(self):
        seen = {}
        for scheme in ("light", "dark"):
            with Browser() as b:
                b.call("Emulation.setEmulatedMedia", features=[{"name": "prefers-color-scheme", "value": scheme}])
                self.open(b, *CALENDAR)
                r = b.eval("""(function(){var s=getComputedStyle, bar=document.querySelector('#bar button[aria-pressed=true]'),
                    off=document.querySelector('#bar button[aria-pressed=false]'), fake=document.getElementById('fake');
                    return {on:[s(bar).color,s(bar).backgroundColor], off:[s(off).color,s(off).backgroundColor],
                      fake:[s(fake).color,s(fake).backgroundColor], page:s(document.body).backgroundColor}})()""")
                seen[scheme] = r
                for part in ("on", "off", "fake"):
                    self.assertGreaterEqual(contrast(*r[part]), 4.5, "%s %s: %s" % (scheme, part, r[part]))
                b.screenshot(os.path.join(self.evidence_dir, scheme + ".png"))
        self.assertNotEqual(seen["light"]["page"], seen["dark"]["page"])


if __name__ == "__main__":
    unittest.main()
