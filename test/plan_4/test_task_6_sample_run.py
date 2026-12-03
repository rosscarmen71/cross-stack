"""Task 4.6: a worked sample run (plan/plan-4/task-6.md, task-6-demos/01-sample-run.spec.md, the plan's demo 03 as the
shape of the run, and N1-N7, N13, N15, N16 for this run).

The Checks read what the run leaves behind: plan/plan-4/prototypes/01-plan-view-refresh/ and the lines appended to
plan-4.md's how list. Each option is run from its one-line command in a scratch copy of the project (see
test/helpers/prototype_option.py), and an option with a page is opened in headless Chrome. What only the live run
shows (the transcript: nothing in $TMPDIR/cross-prototype/ before the yes, the ask-first message, the save question,
the user's approval) and Safari are not checkable afterwards; see the Coverage Map."""
import json
import os
import re
import shutil
import tempfile
import unittest

from test.helpers import prototype_option as po
from test.helpers.base import ROOT, Check, path, read
from test.plan_4 import PLAN_FILE, SAMPLE, baseline_text, body_under, flat, headings, table_rows

SUFFIX = re.compile(r"\(from prototype plan/plan-4/prototypes/01-plan-view-refresh, option ([A-Za-z])\)\s*$")
OPTION_DIR = re.compile(r"^option-([a-z])-[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_LINES, MAX_FILES = 300, 5       # task-6-demos/01-sample-run.spec.md behavior 3 (stricter than plan N7's 600)
CATCH = ("window.__errs=[];addEventListener('error',function(e){__errs.push(String(e.message||e))});"
         "addEventListener('unhandledrejection',function(e){__errs.push(String(e.reason))});")


def open_page(browser, url, shot):
    """Open url in headless Chrome, screenshot it, and return (page errors, visible text)."""
    browser.call("Page.addScriptToEvaluateOnNewDocument", source=CATCH)
    browser.goto(url, settle=2.0)
    browser.screenshot(shot, full_page=True)
    return browser.eval("(window.__errs||[])"), browser.text()


class SampleRun(Check):
    PLAN = "4"
    GROUP = "task-6"

    # ---- readers ------------------------------------------------------------------------------------------------
    def readme(self):
        return self.require(SAMPLE + "/README.md")

    def option_dirs(self):
        folder = path(SAMPLE)
        if not os.path.isdir(folder):
            self.fail("%s does not exist: the sample run has not been saved" % SAMPLE)
        return sorted(d for d in os.listdir(folder) if os.path.isdir(os.path.join(folder, d)))

    def options_table(self):
        rows = table_rows(body_under(self.readme(), r"^Options$", 2))
        self.assertTrue(rows, "the README has no ## Options table")
        return rows[0], rows[1:]

    def option_rows(self):
        """{folder name: {column: cell}} from the README's Options table."""
        header, rows = self.options_table()
        keys = [flat(c).lower() for c in header]
        out = {}
        for r in rows:
            cells = dict(zip(keys, r))
            cell = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cells.get("folder", ""))     # a link -> its text
            folder = re.sub(r"[`\s]", "", cell).rstrip("/").split("/")[-1]
            out[folder] = cells
        return out

    def run_command(self, cell):
        m = re.findall(r"`([^`]+)`", cell or "")
        return m[0].strip() if len(m) == 1 else None

    def added_how_lines(self):
        old = body_under(baseline_text(PLAN_FILE), r"^How\s*$", 2).splitlines()
        new = (body_under(self.require(PLAN_FILE), r"^How\s*$", 2) or "").splitlines()
        return old, new

    # ---- the saved folder -------------------------------------------------------------------------------------
    def test_saved_folder_holds_readme_and_lettered_option_folders(self):
        """Spec behavior 4 / Task Final State / N13: plan/plan-4/prototypes/01-plan-view-refresh/ holds README.md plus
        one option-<letter>-<slug>/ per built option, lettered a, b, c ... in ask-first order, and nothing else."""
        dirs = self.option_dirs()
        files = sorted(f for f in os.listdir(path(SAMPLE)) if os.path.isfile(os.path.join(path(SAMPLE), f))
                       and f != ".DS_Store")
        self.note("folders %r\nfiles %r" % (dirs, files))
        self.assertEqual(files, ["README.md"], "the saved folder holds files other than README.md: %r" % files)
        self.assertTrue(dirs, "no option folders")
        bad = [d for d in dirs if not OPTION_DIR.match(d)]
        self.assertEqual(bad, [], "folders not named option-<letter>-<slug>: %r" % bad)
        letters = [OPTION_DIR.match(d).group(1) for d in dirs]
        self.assertEqual(letters, [chr(ord("a") + i) for i in range(len(letters))], "option letters are not a, b, c ...")
        empty = [d for d in dirs if not os.listdir(os.path.join(path(SAMPLE), d))]
        self.assertEqual(empty, [], "empty option folders: %r" % empty)

    def test_readme_follows_the_template(self):
        """Spec Rules / plan rule Saved folder: the README follows skills/cross-prototype/templates/prototype-readme.md:
        the same headings in order, the Question:, Demo: and Called by: lines, the Approaches considered and Options
        tables with the template's columns, and a Verdict with Picked, Why and Plan link."""
        text = self.readme()
        tpl = self.require("skills/cross-prototype/templates/prototype-readme.md")
        h_tpl = [re.sub(r"\s*\(.*\)$", "", t) for lvl, t in headings(tpl, 2)]
        h_now = [t for lvl, t in headings(text, 2)]
        demo = re.search(r"^Demo:\s*(.*)$", text, re.M)
        no_demo = bool(demo) and re.match(r"(?i)none", demo.group(1).strip())
        want = [h for h in h_tpl if not (h == "What" and not no_demo)]
        self.note("template sections %r\nREADME sections %r\nDemo: %r" % (h_tpl, h_now, demo and demo.group(1)))
        self.assertTrue(headings(text, 1) and headings(text, 1)[0][1].startswith("Prototype:"),
                        "the README does not start with '# Prototype: <how question>'")
        self.assertEqual(h_now, want, "the README's sections differ from the template's")
        self.assertContainsAll(text.split("\n## ")[0], [r"^Question:\s*\S", r"^Demo:\s*\S", r"^Called by:\s*\S"],
                               "the README's header lines", flags=re.M)
        for title in ("Approaches considered", "Options"):
            got = table_rows(body_under(text, r"^%s$" % title, 2))
            ref = table_rows(body_under(tpl, r"^%s" % title, 2))
            self.assertTrue(got and len(got) > 1, "## %s has no filled table" % title)
            self.assertEqual([flat(c).lower() for c in got[0]], [flat(c).lower() for c in ref[0]],
                             "## %s columns differ from the template" % title)
        verdict = flat(body_under(text, r"^Verdict$", 2))
        self.assertRegex(verdict, r"Picked:\s*(option\s*)?[A-Za-z]\b|Picked:\s*option-[a-z]-", "the Verdict names no picked option")
        self.assertRegex(verdict, r"Why:\s*\S", "the Verdict gives no reason")
        self.assertRegex(verdict, r"Plan link:\s*(link|specs)\b", "the Verdict's Plan link is not link or specs")

    def test_no_demo_so_grill_what_result_is_in_the_readme(self):
        """Spec behavior 1 / Task how (no Demo:, so /grill-what runs first) / plan rule What: with no demo the
        /grill-what result is written into the README's ## What. If the user picked a demo at the start instead, the
        README names that demo and the demo file is unchanged (N6, held by the plan-level demo guard)."""
        text = self.readme()
        demo = re.search(r"^Demo:\s*(.*)$", text, re.M)
        self.assertIsNotNone(demo, "the README has no Demo: line")
        self.note("Demo: %r" % demo.group(1))
        if re.match(r"(?i)none", demo.group(1).strip()):
            what = (body_under(text, r"^What", 2) or "").strip()
            self.note("## What: %r" % what)
            self.assertTrue(len(flat(what)) > 40, "no demo, but ## What holds no /grill-what result")
        else:
            paths = re.findall(r"plan/[\w./-]+\.html", demo.group(1))
            self.assertTrue(paths and all(os.path.isfile(path(p)) for p in paths), "the named demo does not exist")

    def test_approaches_considered_lists_sources(self):
        """Plan how Q4 / plan rule Approaches: the usual approaches were looked up first and their sources are listed
        under "Approaches considered"."""
        body = body_under(self.readme(), r"^Approaches considered$", 2) or ""
        urls = re.findall(r"https?://[^\s)>\]]+", body)
        self.note("sources: %r" % urls)
        self.assertTrue(urls, "Approaches considered lists no sources")

    def test_options_table_has_a_row_per_option_with_run_real_dummy_and_size(self):
        """Plan rule Real code and Output / N5: every option folder has a row with a one-line run command, its REAL parts
        (never empty: the decided part is real), its DUMMY parts and its lines / files; every row names a folder that
        exists."""
        rows, dirs = self.option_rows(), self.option_dirs()
        self.note("rows %r\nfolders %r" % (rows, dirs))
        self.assertEqual(sorted(rows), dirs, "the Options rows do not match the option folders one to one")
        problems = []
        for d, cells in rows.items():
            if not self.run_command(cells.get("run")):
                problems.append("%s: Run is not one `command`" % d)
            if not flat(cells.get("real", "")).strip() or re.match(r"(?i)^(none|-|n/a)$", flat(cells.get("real", "")).strip()):
                problems.append("%s: nothing is marked REAL" % d)
            if not flat(cells.get("dummy", "")).strip():
                problems.append("%s: DUMMY is empty (write 'none' when nothing is dummy)" % d)
            if not re.search(r"\d+.*\d+", cells.get("lines / files", "")):
                problems.append("%s: no lines / files size" % d)
        self.assertEqual(problems, [], "; ".join(problems))

    def test_every_built_option_is_kept_the_unpicked_ones_too(self):
        """Plan rule Saved folder / demo 02 and 03 Rules: every option built is kept, the unpicked ones too: the option
        folders are as many as the approaches marked built in ## Approaches considered, and each folder other than the
        picked one is still there."""
        rows = table_rows(body_under(self.readme(), r"^Approaches considered$", 2))
        built = [r for r in rows[1:] if len(r) > 2 and re.match(r"(?i)^\W*(yes|y|built|✓|✔)", flat(r[2]).strip())]
        dirs = self.option_dirs()
        self.note("approaches marked built %d: %r\noption folders %r" % (len(built), built, dirs))
        self.assertEqual(len(dirs), len(built), "%d option folders, but %d approaches marked built" % (len(dirs), len(built)))

    def test_n7_each_option_at_most_300_non_blank_code_lines_and_5_files(self):
        """Spec behavior 3 / N7: each option's size is at most 300 non-blank code lines and at most 5 files, counted
        across its code files without README.md and sample data (how Q16)."""
        sizes, over = {}, []
        for d in self.option_dirs():
            lines, files, detail = po.size(os.path.join(path(SAMPLE), d))
            sizes[d] = {"lines": lines, "files": files, "detail": detail}
            if lines > MAX_LINES or files > MAX_FILES:
                over.append("%s: %d lines, %d files" % (d, lines, files))
        self.save("sizes.json", json.dumps(sizes, indent=1))
        self.note("sizes: %r" % sizes)
        self.assertEqual(over, [], "options over %d lines or %d files: %r" % (MAX_LINES, MAX_FILES, over))

    def test_n5_n15_n16_every_option_runs_from_its_command_writes_nothing_and_its_page_opens_in_chrome(self):
        """Spec behavior 3 / N5 / N15 / N16 (Chrome): each option runs from its one-line command (tried from the README's
        folder, then the project root, then the option's folder) in a scratch copy of the project, produces output, and
        writes no file of the project; a server option listens on its own port, never one of an already-running
        serve-plan.py; an option with a page opens in headless Chrome without page errors (screenshot per option)."""
        from test.helpers.cdp import Browser
        rows = self.option_rows()
        busy = po.serve_plan_ports()
        self.note("ports of running serve-plan.py: %r" % sorted(busy))
        copy = po.project_copy(ROOT)
        tmp = tempfile.mkdtemp(prefix="cross-check-tmpdir-")
        problems = []
        try:
            for d in self.option_dirs():
                command = self.run_command(rows.get(d, {}).get("run"))
                if not command:
                    problems.append("%s: no run command" % d)
                    continue
                def look(result, d=d):
                    for url in result.urls[:1]:
                        port = re.search(r":(\d+)", url[8:])
                        if port and int(port.group(1)) in busy:
                            problems.append("%s binds the port of a running serve-plan.py: %s" % (d, url))
                        with Browser(width=1280, height=900) as b:
                            errors, text = open_page(b, url, self.save("%s-page.png" % d, b""))
                        self.note("%s page %s: errors %r, text %r" % (d, url, errors, text[:500]))
                        if errors or not text.strip():
                            problems.append("%s: its page %s shows nothing or has page errors %r" % (d, url, errors))
                attempts = []
                for cwd in (os.path.join(copy, SAMPLE), copy, os.path.join(copy, SAMPLE, d)):
                    before, real_before = po.hashes(copy), po.hashes(ROOT)
                    result = po.run(command, cwd, tmp, on_running=look)
                    wrote = po.writes(before, po.hashes(copy))
                    # An option that writes by absolute path would miss the copy: the real checkout is hashed too.
                    wrote += ["(real checkout) " + f for f in po.writes(real_before, po.hashes(ROOT))]
                    attempts.append((result, wrote))
                    self.note("%s: %r\n  output: %s\n  wrote: %r" % (d, result, result.output[-1500:], wrote))
                    if result.ok:
                        break
                result, wrote = attempts[-1]
                wrote = sorted({f for _, w in attempts for f in w})     # writes by a failed try count too
                if result.running and not result.urls and not result.page:
                    problems.append("%s: `%s` keeps running but names no page or URL to open" % (d, command))
                self.save("%s-output.txt" % d, "$ %s  (cwd %s)\n%s" % (command, result.cwd, result.output))
                if not result.ok:
                    problems.append("%s: `%s` did not run (exit %r, %d chars output)" % (d, command, result.returncode,
                                                                                       len(result.output)))
                if wrote:
                    problems.append("%s wrote project files: %r" % (d, wrote))
                if result.page and not result.urls:
                    with Browser(width=1280, height=900) as b:
                        errors, text = open_page(b, "file://" + result.page, self.save("%s-page.png" % d, b""))
                    self.note("%s page %s: errors %r, text %r" % (d, result.page, errors, text[:500]))
                    if errors or not text.strip():
                        problems.append("%s: its page %s shows nothing or has page errors %r" % (d, result.page, errors))
        finally:
            shutil.rmtree(os.path.dirname(copy), ignore_errors=True)
            shutil.rmtree(tmp, ignore_errors=True)
        self.assertEqual(problems, [], "; ".join(problems))

    # ---- the plan edit ------------------------------------------------------------------------------------------
    def test_n4_plan_4_how_gets_appended_lines_citing_the_folder_and_option(self):
        """Spec behavior 4 and example / plan rule Plan link / how Q18 / N4: plan-4.md's how list gets the link line
        (exactly one, pointing to the folder) or the spec lines (one or more), appended after the last existing how
        bullet, each ending `(from prototype plan/plan-4/prototypes/01-plan-view-refresh, option <X>)` with X an option
        that exists; the README's Plan link says which."""
        old, new = self.added_how_lines()
        old_bullets = [l for l in old if l.startswith("- ")]
        new_bullets = [l for l in new if l.startswith("- ")]
        self.note("baseline how bullets %d, now %d" % (len(old_bullets), len(new_bullets)))
        self.assertEqual(new_bullets[:len(old_bullets)], old_bullets, "existing how bullets changed or moved")
        added = new_bullets[len(old_bullets):]
        self.note("appended: %r" % added)
        self.assertTrue(added, "nothing appended to plan-4.md's how list")
        letters = {OPTION_DIR.match(d).group(1).upper() for d in self.option_dirs() if OPTION_DIR.match(d)}
        bad = [l for l in added if not SUFFIX.search(l) or SUFFIX.search(l).group(1).upper() not in letters]
        self.assertEqual(bad, [], "appended how lines without the prototype/option suffix: %r" % bad)
        kind = re.search(r"Plan link:\s*\**\s*(link|specs)", self.readme())
        self.assertIsNotNone(kind, "the README's Verdict does not say link or specs")
        if kind.group(1) == "link":
            self.assertEqual(len(added), 1, "link adds exactly one how line")

    def test_n4_plan_4_md_changes_only_by_the_how_append(self):
        """Task permission / N4: plan/plan-4.md changes only by appending to its how list (its Status line and its
        Road map evolution, which the Execution Agent keeps, aside); the how section's existing text is unchanged."""
        def parts(text):
            head, _, rme = text.partition("### Road map evolution")
            head = re.sub(r"\*\*Status:\*\*[^\n]*", "**Status:** _", head)
            how = body_under(head, r"^How\s*$", 2) or ""
            return head.replace(how, "<how>"), how
        old_rest, old_how = parts(baseline_text(PLAN_FILE))
        new_rest, new_how = parts(self.require(PLAN_FILE))
        self.assertEqual(new_rest, old_rest, "plan-4.md changed outside its how list")
        old_l, new_l = old_how.rstrip("\n").splitlines(), new_how.rstrip("\n").splitlines()
        last = max(i for i, l in enumerate(old_l) if l.startswith("- "))
        new_last = max(i for i, l in enumerate(new_l) if l.startswith("- "))
        appended = new_l[last + 1:new_last + 1]
        self.note("appended how lines: %r" % appended)
        self.assertEqual(new_l[:last + 1], old_l[:last + 1], "the existing how list changed")
        self.assertEqual(new_l[new_last + 1:], old_l[last + 1:], "the how section's closing text changed")
        self.assertTrue(appended and all(l.startswith("- ") for l in appended), "nothing (or not a list item) appended")


if __name__ == "__main__":
    unittest.main()
