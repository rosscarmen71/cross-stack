"""Task 2.5: docs and glossary (plan/plan-2/task-5.md, task-5-demos/01-docs.spec.md, demos/03-docs-principles-page.spec.md)."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from test.helpers.base import FIXTURES, Check, baseline, missing_in_order, path, read, section, run_scoped
from test.helpers.cdp import Browser

PAGE = "docs/principles.md"
CROSS_PLAN = "skills/cross-plan/SKILL.md"
PARTS = ["What it does", "Why it matters", "What it asks of the agent", "How it gets that across", "Related"]
EXPECTED = ["get-specific", "get-sharp", "get-measurable", "clarify-first", "prefer-visual-explanation",
            "demonstrate-understanding", "exhaust-the-design-space", "experience-first", "prefer-visual-verification",
            "test-behavior-not-implementation", "decompose-tasks"]


INTERVIEWS = ["skills/grill-what/SKILL.md", "skills/grill-how/SKILL.md", "skills/grill-non-negotiables/SKILL.md"]


def cross_plan_principles(text):
    """Every principle cross-plan applies: its ## Principles list, and (altered for plan 26, whose new
    principle-ask-only-real-choices reaches cross-plan only through its interviews) every principle named on the
    **Principles:** line of an interview it runs."""
    end = section(text, r"^Principles$", level=2) or ""
    names = re.findall(r"^\s*\*\s+\*\*`(principle-[a-z0-9-]+)`\*\*", end, re.M)
    for rel in INTERVIEWS:
        for line in (read(rel) or "").splitlines():
            if line.startswith("**Principles:**"):
                names += [n for n in re.findall(r"`(principle-[a-z0-9-]+)`", line) if n not in names]
    return names


def entries(page):
    """{principle-name: entry text} for every '## principle-<name>' heading."""
    out = {}
    parts = re.split(r"^##\s+(?=\S)", page, flags=re.M)
    for chunk in parts[1:]:
        head, _, body = chunk.partition("\n")
        m = re.match(r"`?(principle-[a-z0-9-]+)`?\s*$", head.strip())
        if m:
            out[m.group(1)] = body
    return out


def normalize(text):
    text = re.sub(r"[`*_]", "", text).strip().strip('"').strip("'")
    return re.sub(r"\s+", " ", text).strip()


def description(name):
    text = read("skills/%s/SKILL.md" % name) or ""
    m = re.search(r"^description:\s*(.+)$", text, re.M)
    return normalize(m.group(1)) if m else None


def build_scratch():
    """Copy docs/images to a scratch folder without its SVGs, run its build.py there, return the folder.
    Every SVG in the folder afterwards was drawn by build.py."""
    folder = tempfile.mkdtemp(prefix="cross-check-build-")
    shutil.copytree(path("docs/images"), os.path.join(folder, "images"), ignore=shutil.ignore_patterns("*.svg"))
    run = subprocess.run([sys.executable, os.path.join(folder, "images", "build.py")],
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
    return folder, run


def sha(file):
    with open(file, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


class Docs(Check):
    GROUP = "task-5"

    def page(self):
        return self.require(PAGE)

    def test_catalogue_principles_part_links_the_principles_page(self):
        text = self.require("docs/skill-catalogue.md")
        start = text.find("**Principles**")
        part = text[start:] if start >= 0 else text
        part = part[:part.find("</details>")] if "</details>" in part else part
        links = re.findall(r"\]\((\./)?principles\.md(#[^)]*)?\)", part)
        self.note("Principles part links to principles.md: %r" % links)
        self.assertTrue(links, "the Principles part of skill-catalogue.md does not link docs/principles.md")

    def test_page_has_intro_and_index_table(self):
        page = self.page()
        cut = re.search(r"^##\s+`?principle-", page, re.M)
        head = page[:cut.start()] if cut else page
        self.save("head.md", head)
        lines = head.splitlines()
        first_row = next((i for i, l in enumerate(lines) if l.startswith("|")), len(lines))
        prose = [l for l in lines[:first_row] if l.strip() and not l.startswith(("#", "|", ">"))]
        rows = [l for l in lines if l.startswith("|")]
        self.note("intro lines: %d, table lines: %d" % (len(prose), len(rows)))
        self.assertTrue(prose, "no intro before the entries")
        self.assertTrue(rows, "no index table before the entries")
        self.assertRegex(rows[0], r"(?i)principle.*one line.*used by", "index header is not principle | one line | used by")
        body = [r for r in rows[2:]]
        names = cross_plan_principles(self.require(CROSS_PLAN))
        self.assertEqual(len(body), len(names), "index has %d rows, cross-plan applies %d principles" % (len(body), len(names)))
        for row in body:
            self.assertRegex(row, r"\]\(#[a-z0-9-]+\)", "index row has no link to its entry: %r" % row)
        spec = [r for r in body if "get-specific" in r]
        self.note("get-specific row: %r" % spec)
        self.assertTrue(spec and "cross-plan" in spec[0] and "grill-what" in spec[0],
                        "get-specific's index row must say it is used by cross-plan and grill-what")

    def test_one_entry_per_principle_cross_plan_applies(self):
        found = sorted(entries(self.page()))
        applied = sorted(cross_plan_principles(self.require(CROSS_PLAN)))
        self.note("entries: %s" % found)
        self.note("cross-plan ## Principles: %s" % applied)
        self.assertEqual(found, applied, "## principle- entries must equal cross-plan's ## Principles list")
        missing = [n for n in EXPECTED if "principle-" + n not in found]
        self.assertEqual(missing, [], "entries missing for principles the plan names: %s" % missing)

    def test_every_entry_has_the_six_parts_in_order(self):
        all_entries = entries(self.page())
        self.assertTrue(all_entries, "no ## principle- entries")
        bad = {}
        for name, body in all_entries.items():
            first = next((l for l in body.splitlines() if l.strip()), "")
            positions = [body.find(p) for p in PARTS]
            self.note("%s: blockquote first=%s, part positions=%s" % (name, first.startswith(">"), positions))
            if not first.startswith(">") or -1 in positions or positions != sorted(positions):
                bad[name] = (first[:40], positions)
        self.assertEqual(bad, {}, "entries without blockquote + %s in order: %s" % (PARTS, bad))

    def test_every_entry_shows_its_svg_and_a_bad_good_pair(self):
        bad = {}
        for name, body in entries(self.page()).items():
            how = body[body.find("How it gets that across"):body.find("Related")] if "Related" in body else ""
            svg = re.search(r"\]\((\./)?images/%s\.svg\)" % re.escape(name), how)
            pair = re.search(r"\bBad\b", how) and re.search(r"\bGood\b", how)
            self.note("%s: svg=%s bad/good=%s" % (name, bool(svg), bool(pair)))
            if not svg or not pair:
                bad[name] = {"svg": bool(svg), "bad/good": bool(pair)}
        self.assertTrue(entries(self.page()), "no ## principle- entries")
        self.assertEqual(bad, {}, "entries missing images/<name>.svg or a Bad/Good pair: %s" % bad)

    def test_every_svg_exists_and_build_py_regenerates_it_unchanged(self):
        names = sorted(entries(self.page()))
        self.assertTrue(names, "no ## principle- entries")
        self.require("docs/images/build.py")
        folder, run = build_scratch()
        try:
            self.save("build-output.txt", run.stdout.decode("utf-8", "replace"))
            self.assertEqual(run.returncode, 0, "build.py failed")
            problems = {}
            for name in names:
                committed = path("docs/images/%s.svg" % name)
                built = os.path.join(folder, "images", "%s.svg" % name)
                state = ("missing" if not os.path.exists(committed) else
                         "not built" if not os.path.exists(built) else
                         "differs" if sha(committed) != sha(built) else "ok")
                self.note("%s.svg: %s" % (name, state))
                if state != "ok":
                    problems[name] = state
            self.assertEqual(problems, {}, "principle SVGs not produced unchanged by build.py: %s" % problems)
        finally:
            shutil.rmtree(folder, ignore_errors=True)

    def test_svgs_use_build_py_palette(self):
        names = sorted(entries(self.page()))
        self.assertTrue(names, "no ## principle- entries")
        palette = set(c.lower() for c in re.findall(r"#[0-9a-fA-F]{6}\b", self.require("docs/images/build.py")))
        kinds = {"#d97706", "#2563eb", "#7c3aed", "#16a34a", "#dc2626", "#15803d"}
        bad = {}
        for name in names:
            svg = read("docs/images/%s.svg" % name) or ""
            colors = set(c.lower() for c in re.findall(r"#[0-9a-fA-F]{6}\b", svg))
            self.note("%s: colors %s" % (name, sorted(colors)))
            if not svg or not colors <= palette or not colors & kinds:
                bad[name] = sorted(colors - palette) or "no node-kind color"
        self.assertEqual(bad, {}, "SVGs off the build.py palette: %s" % bad)

    def test_each_one_line_rule_matches_the_principle_description(self):
        all_entries = entries(self.page())
        self.assertTrue(all_entries, "no ## principle- entries")
        bad = {}
        for name, body in all_entries.items():
            quote = []
            for line in body.splitlines():
                if line.startswith(">"):
                    quote.append(line.lstrip(">").strip())
                elif quote:
                    break
            rule, want = normalize(" ".join(quote)), description(name)
            self.note("%s\n  rule: %r\n  desc: %r" % (name, rule, want))
            if rule != want:
                bad[name] = rule
        self.assertEqual(bad, {}, "one-line rules that differ from the SKILL.md description: %s" % list(bad))

    def test_entries_explain_rather_than_copy_the_skill_file(self):
        page = normalize(self.page())
        copied = []
        for name in entries(self.page()):
            text = read("skills/%s/SKILL.md" % name) or ""
            body = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
            for sentence in re.split(r"(?<=[.!?])\s+", normalize(body)):
                if len(sentence.split()) >= 12 and sentence in page:
                    copied.append((name, sentence))
        self.note("sentences copied verbatim: %r" % copied)
        self.assertTrue(entries(self.page()), "no ## principle- entries")
        self.assertEqual(copied, [], "entries restate their SKILL.md verbatim")

    def test_get_specific_entry_matches_demo_03(self):
        body = entries(self.page()).get("principle-get-specific")
        self.assertIsNotNone(body, "no principle-get-specific entry")
        self.assertContainsAll(body, [r"load faster", r"under 2 ?s on a 4G phone"], "get-specific bad/good pair")
        svg = read("docs/images/principle-get-specific.svg") or ""
        labels = " ".join(re.findall(r">([^<>]+)<", svg))
        self.save("svg-labels.txt", labels)
        self.assertContainsAll(labels, [r"vague", r"concrete", r"fine"], "get-specific loop diagram labels")

    def test_plan_files_table_has_a_context_row(self):
        text = self.require("docs/plan-files.md")
        table = section(text, r"^Reading the plan file$") or ""
        rows = [l for l in table.splitlines() if l.startswith("|")]
        self.note("\n".join(rows))
        self.assertTrue(any(re.match(r"^\|\s*Context\s*\|", r) for r in rows), "no Context row")

    def test_workflow_and_readme_mention_the_plan_view(self):
        for rel in ("docs/workflow.md", "README.md"):
            text = self.require(rel)
            hits = [p for p in re.split(r"\n\s*\n", text) if "Plan View" in p
                    and re.search(r"(step 0|cross-plan)", p, re.I)]
            self.note("%s: %r" % (rel, hits))
            self.assertTrue(hits, "%s does not mention the Plan View where step 0 / cross-plan is described" % rel)

    def test_glossary_defines_the_five_terms(self):
        lines = self.require("GLOSSARY.md").splitlines()
        bad = {}
        for term in ("Context", "Plan View", "Accepted As Given", "Demo Menu", "Sketch"):
            head = "**%s**:" % term
            if head not in lines:
                bad[term] = "missing"
                self.note("%s: missing" % term)
                continue
            i = lines.index(head)
            definition = lines[i + 1] if i + 1 < len(lines) else ""
            avoid = lines[i + 2] if i + 2 < len(lines) else ""
            self.note("%s:\n  %s\n  %s" % (term, definition, avoid))
            if not definition.strip() or not avoid.startswith("_Avoid_:"):
                bad[term] = "not in **Term**: / definition / _Avoid_: format"
            elif re.search(r"\.py\b|\.html\b|https?://|serve-plan|\bport\b", definition):
                bad[term] = "implementation detail in definition"
            if term == "Context" and not definition.startswith(
                    "The section of a plan or Sub-plan that holds facts the user gave which fit no other field"):
                bad[term] = "Context definition does not match the spec wording"
        self.assertEqual(bad, {}, "glossary terms: %s" % bad)

    @run_scoped
    def test_guard_build_py_leaves_existing_svgs_byte_identical(self):
        """Guard (plan Permissions): running build.py leaves every existing SVG byte-identical.

        Altered for plan 1 (plan/plan-1/task-4.md Final Verification): plan 1 redraws exactly agents.svg and
        pick-a-skill.svg to add the Research Agent and /cross-research. Those two must now carry their plan-1
        nodes instead of their plan-2 bytes; every other SVG stays byte-identical."""
        with open(os.path.join(FIXTURES, "plan-2", "baseline", "snapshot.json")) as handle:
            hashes = json.load(handle)["svg_sha256"]
        from test.helpers.svg import norm, parse
        redrawn = {"agents.svg": ["Research Agent answers a Research Request"],
                   "pick-a-skill.svg": ["Need findings with sources?", "/cross-research"]}
        folder, run = build_scratch()
        try:
            self.save("build-output.txt", run.stdout.decode("utf-8", "replace"))
            self.assertEqual(run.returncode, 0, "build.py failed")
            changed = {}
            for name, digest in sorted(hashes.items()):
                built = os.path.join(folder, "images", name)
                if name in redrawn:
                    shown = []
                    if os.path.exists(built):
                        with open(built, encoding="utf-8") as handle:
                            shown = [norm(n.text) for n in parse(handle.read())[0]]
                    lacks = [t for t in redrawn[name] if not any(s == t or s.startswith(t + " ") for s in shown)]
                    self.note("%s: redrawn by plan 1, lacks %r" % (name, lacks))
                    if lacks:
                        changed[name] = "lacks the plan-1 nodes %r" % lacks
                    continue
                got = sha(built) if os.path.exists(built) else None
                self.note("%s: %s" % (name, "identical" if got == digest else "CHANGED"))
                if got != digest:
                    changed[name] = got
            self.assertEqual(changed, {}, "build.py changed existing SVGs: %s" % sorted(changed))
        finally:
            shutil.rmtree(folder, ignore_errors=True)

    @run_scoped
    def test_guard_readme_and_glossary_only_gain_lines(self):
        """Guard (plan Permissions): in README.md and GLOSSARY.md lines are only added."""
        for rel in ("README.md", "GLOSSARY.md"):
            missing = missing_in_order(baseline("2", rel).splitlines(), self.require(rel).splitlines())
            self.note("%s: missing or reworded lines %r" % (rel, missing))
            self.assertEqual(missing, [], "%s lost or reworded lines" % rel)


class DocsVisual(Check):
    GROUP = "task-5"

    def test_visual_principle_svgs_rendered(self):
        """Visual Check for demo 03: every entry's SVG rendered in Chrome next to the demo page."""
        page = self.require(PAGE)
        names = sorted(entries(page))
        self.assertTrue(names, "no ## principle- entries")
        demo = path("plan/plan-2/demos/03-docs-principles-page.html")
        failures = []
        with Browser(width=900, height=700) as browser:
            browser.goto("file://" + demo, settle=1.5)
            browser.screenshot(os.path.join(self.evidence_dir, "demo-03-intended.png"), full_page=True)
            for name in names:
                svg = path("docs/images/%s.svg" % name)
                if not os.path.exists(svg):
                    failures.append(name)
                    self.note("%s: missing" % name)
                    continue
                browser.goto("file://" + svg, settle=0.5)
                size = browser.eval("(function(){var s=document.querySelector('svg');if(!s)return null;var r=s.getBoundingClientRect();return [r.width,r.height];})()")
                browser.screenshot(os.path.join(self.evidence_dir, "%s.png" % name))
                self.note("%s: rendered size %r" % (name, size))
                if not size or size[0] < 50 or size[1] < 30:
                    failures.append(name)
        self.assertEqual(failures, [], "principle SVGs missing or not rendering: %s" % failures)


if __name__ == "__main__":
    unittest.main()
