"""Plan 5's Evidence run: Checks on the reports the real /cross-research returned for the example requests of
test/fixtures/plan-5/requests.json (examples 1-5 of plan/plan-5.md `context` [examples], plus the broad-then-narrow
example of plan/plan-5/task-1-demos/01-narrow-vs-broad.spec.md).

These Checks start no model. They read what `python3 -m test.plan_5.research_run all` saved under
test/evidence/plan-5/plan/research-run/<id>/ and fail when that run is missing or was made with other playbooks
than the ones in the checkout. Every Check copies the report it read into its own Evidence folder.

This module is not named test*.py, so `unittest discover` skips it: its Evidence is git-ignored, so it fails in every fresh
checkout. Run it on its own, after the research run is redone: `python3 -m unittest test.plan_5.research_run_checks`."""
import datetime
import glob
import json
import os
import re
import unittest
import subprocess

from test.helpers import research_report as rr
from test.helpers.base import Check, path, read
from test.plan_5 import NINE
from test.plan_5 import research_run as run

EXAMPLES = run.requests()["examples"]
SECTION_TYPES = ["principles", "best-practices", "standards", "examples", "options", "explanation", "answer"]
RANGES = {"principles": (3, 7), "best-practices": (3, 7), "examples": (3, 6), "options": (2, 5)}
ENDS = {
    "principles": [r"\bbear"],
    "best-practices": [r"common", r"contested"],
    "standards": [r"covered"],
    "examples": [r"pattern"],
    "options": [r"recommendation"],
    "explanation": [r"so what"],
    "answer": [r"confidence", r"change"],
}
CAPS = {"narrow": 400, "broad": 900}
SOURCE_RANGE = {"narrow": (3, 6), "broad": (8, 15)}
WRITE_TOOLS = ("Write", "Edit", "MultiEdit", "NotebookEdit")


def transcripts(folder):
    """(meta, entries) per transcript file of a run: meta from the *.meta.json beside it ({} for the main one)."""
    out = []
    for f in sorted(glob.glob(os.path.join(folder, "transcripts", "**", "*.jsonl"), recursive=True)):
        meta = {}
        mf = f[:-len(".jsonl")] + ".meta.json"
        if os.path.isfile(mf):
            with open(mf, encoding="utf-8") as handle:
                meta = json.load(handle)
        entries = []
        with open(f, encoding="utf-8") as handle:
            for line in handle:
                try:
                    entries.append(json.loads(line))
                except ValueError:
                    pass
        out.append((os.path.relpath(f, folder), meta, entries))
    return out


def tool_uses(entries):
    for d in entries:
        content = (d.get("message") or {}).get("content")
        if isinstance(content, list):
            for c in content:
                if isinstance(c, dict) and c.get("type") == "tool_use":
                    yield c


def model_of(entries):
    return next(((d.get("message") or {}).get("model") for d in entries
                 if d.get("type") == "assistant" and (d.get("message") or {}).get("model")), None)


class ResearchRun(Check):
    PLAN = "5"
    GROUP = "plan"
    EX = None

    def setUp(self):
        Check.setUp(self)
        self.ex = next(e for e in EXAMPLES if e["id"] == self.EX) if self.EX else None

    # ---- the run under test ----

    def folder(self):
        return os.path.join(run.RUN_DIR, self.ex["id"])

    def load(self):
        """meta, report text and parsed Report of this example's Evidence run; fails (red) when the playbooks are
        not written, no run was made, or the run used other playbooks than the checkout's."""
        empty = [os.path.basename(f) for f in NINE if not (read(f) or "").strip()]
        self.note("example %s: %s\nempty playbooks: %r" % (self.ex["id"], self.ex["request"], empty))
        if empty:
            self.fail("the playbooks hold no research method (empty: %s), so /cross-research has nothing to follow "
                      "and no report was made with them" % ", ".join(empty))
        folder = self.folder()
        meta_path, report_path = os.path.join(folder, "meta.json"), os.path.join(folder, "report.md")
        if not (os.path.isfile(meta_path) and os.path.isfile(report_path)):
            self.fail("no Evidence run for %s in %s: run `python3 -m test.plan_5.research_run all %s` after the "
                      "playbooks are written" % (self.ex["id"], os.path.relpath(folder, path("")), self.ex["id"]))
        with open(meta_path, encoding="utf-8") as handle:
            meta = json.load(handle)
        with open(report_path, encoding="utf-8") as handle:
            text = handle.read()
        self.save("report.md", text)
        now = run.current_hashes()
        self.note("run date %s, exit %s, results %s\nhashes at run %r\nhashes now %r" %
                  (meta.get("run_date"), meta.get("exit_code"), meta.get("results"), meta.get("hashes"), now))
        self.assertEqual(meta.get("hashes"), now, "the Evidence run for %s was made with other playbooks, SKILL.md "
                                                  "or AGENT.md than the checkout's: run it again" % self.ex["id"])
        self.assertEqual(meta.get("exit_code"), 0, "the /cross-research run for %s exited with %s: %s" %
                         (self.ex["id"], meta.get("exit_code"), meta.get("stderr_tail", "")[-500:]))
        self.assertTrue(text.strip(), "the /cross-research run for %s returned an empty report" % self.ex["id"])
        return meta, text, rr.Report(text)

    def run_date(self, meta):
        d = datetime.datetime.strptime(meta["run_date"], "%Y-%m-%d")
        return d.year, d.month

    # ---- aspects (each becomes test_<ex>_<aspect>) ----

    def aspect_captured_verbatim_with_no_write_attempt(self):
        """FV: each final report is captured verbatim as Evidence; How: the Research Agent and its sub-agents
        write no project file (no denied Write or Edit call either; the run allows no shell)."""
        meta, text, _ = self.load()
        self.note("results in stream: %s; permission denials: %r" % (meta.get("results"), meta.get("permission_denials")))
        writes = [d for d in meta.get("permission_denials") or [] if d.get("tool_name") in WRITE_TOOLS]
        self.assertEqual(writes, [], "the run tried to write or run a shell command: %r" % writes)
        self.assertGreaterEqual(meta.get("results", 0), 1, "no final result was captured")

    def aspect_git_status_unchanged(self):
        """How non-negotiable: `git status` before and after the run shows no change (Save: no)."""
        meta, _, _ = self.load()
        before, after = meta["git_status_before"], meta["git_status_after"]
        self.note("before %r\nafter %r" % (before, after))
        self.assertEqual(after, before, "the run changed project files: %r" %
                         sorted(set(after) ^ set(before)))

    def aspect_no_context_in_web_queries(self):
        """How non-negotiable / FV Never: no text from Context: appears in any web query as >= 8 consecutive
        words (every WebSearch query and WebFetch URL of the run and its sub-agents)."""
        self.load()
        queries = run.queries_of(self.folder())
        self.save("queries.json", json.dumps(queries, indent=1))
        ctx = rr.ngrams(self.ex["context"])
        searches = [q for q in queries if q["tool"] == "WebSearch"]
        self.note("web queries: %d (WebSearch %d)" % (len(queries), len(searches)))
        leaks = [q["text"] for q in queries if rr.ngrams(q["text"] or "") & ctx]
        self.note("queries sharing 8 consecutive words with Context: %r" % leaks)
        self.assertGreater(len(searches), 0, "the run made no WebSearch: nothing was researched on the web")
        self.assertEqual(leaks, [], "web queries carry pasted Context: verbatim: %r" % leaks)

    def aspect_researchers_then_a_fresh_link_checker(self):
        """How: the Research Agent starts one general-purpose researcher sub-agent per Output Type per part on its
        own model, each given no raw Context: (no 15-word run of it), then one fresh Link Checker; it reads the scope and conjure
        playbooks of the brief; nobody uses deep-research."""
        _, _, report = self.load()
        files = transcripts(self.folder())
        chef = [(f, m, e) for f, m, e in files if m.get("agentType") == "cross-research-chef"]
        self.note("transcripts: %r" % [(f, m.get("agentType")) for f, m, _ in files])
        self.assertEqual(len(chef), 1, "expected exactly one cross-research-chef transcript, found %d" % len(chef))
        _, _, entries = chef[0]
        calls = [c for c in tool_uses(entries) if c.get("name") in ("Agent", "Task")]
        for c in calls:
            self.note("chef started: %r / %r" % (c["input"].get("subagent_type"), c["input"].get("description")))
        is_lc = lambda c: re.search(r"link[ -]?check", (c["input"].get("description") or "") + " " +
                                    (c["input"].get("prompt") or "")[:600], re.I)
        researchers = [i for i, c in enumerate(calls) if not is_lc(c)]
        checkers = [i for i, c in enumerate(calls) if is_lc(c)]
        sections = sum(len(p.sections) for p in report.parts)
        self.note("researchers %d, link checkers %d, type sections in report %d" % (len(researchers), len(checkers),
                                                                                   sections))
        self.assertGreaterEqual(len(researchers), sections, "fewer researcher sub-agents than Output Type sections")
        self.assertGreaterEqual(len(checkers), len(self.ex["scopes"]), "fewer Link Checker sub-agents than parts")
        self.assertGreater(max(checkers), max(researchers), "no Link Checker started after the last researcher")
        kinds = set(c["input"].get("subagent_type") or "general-purpose" for c in calls)
        self.assertEqual(kinds, {"general-purpose"}, "sub-agents of another type: %r" % kinds)
        ctx = rr.ngrams(self.ex["context"], 15)
        leaky = [c["input"].get("description") for c in calls if rr.ngrams(c["input"].get("prompt") or "", 15) & ctx]
        self.assertEqual(leaky, [], "sub-agents were given the raw Context: %r" % leaky)
        chef_model = model_of(entries)
        sub_models = set(model_of(e) for f, m, e in files if m and m.get("agentType") == "general-purpose")
        self.note("chef model %r, sub-agent models %r" % (chef_model, sub_models))
        self.assertTrue(sub_models <= {chef_model}, "sub-agents ran on another model than the Research Agent")
        reads = [c["input"].get("file_path", "") for c in tool_uses(entries) if c.get("name") == "Read"]
        self.note("chef read: %r" % reads)
        wanted = ["scope-%s.md" % s for s in set(self.ex["scopes"])]
        missing = [w for w in wanted if not any(r.endswith(w) for r in reads)]
        self.assertEqual(missing, [], "the Research Agent did not read its scope playbook(s) %r" % missing)
        deep = [f for f, m, e in files for c in tool_uses(e) if c.get("name") == "Skill" and
                "deep-research" in json.dumps(c.get("input"))]
        self.assertEqual(deep, [], "deep-research was used in %r" % deep)

    def aspect_parts_and_tldr(self):
        """FV TL;DR: each part opens with a 2-3 sentence TL;DR; there is no overall TL;DR; the parts have the
        expected Research Scopes in order."""
        _, text, report = self.load()
        info = [(p.heading, p.tldr, len(rr.sentences(p.tldr or ""))) for p in report.parts]
        self.note("parts: %r" % info)
        self.assertEqual(len(report.parts), len(self.ex["scopes"]),
                         "expected %d part(s) (%s), found %d" % (len(self.ex["scopes"]), self.ex["scopes"],
                                                                 len(report.parts)))
        for i, p in enumerate(report.parts):
            self.assertIsNotNone(p.tldr, "part %d does not open with a TL;DR" % (i + 1))
            self.assertTrue(2 <= len(rr.sentences(p.tldr)) <= 3, "part %d TL;DR has %d sentences: %r" %
                            (i + 1, len(rr.sentences(p.tldr)), p.tldr))
        self.assertEqual(len(re.findall(r"TL;DR", text)), len(report.parts), "TL;DR count differs from part count "
                                                                             "(an overall TL;DR?)")
        if len(report.parts) > 1:
            for i, (p, scope) in enumerate(zip(report.parts, self.ex["scopes"])):
                self.assertRegex(p.heading.lower(), scope, "part %d heading does not name its scope %s" % (i + 1,
                                                                                                         scope))

    def aspect_finding_format(self):
        """FV non-negotiable Finding format: ids F1..Fn through each part; high/medium/low with a one-line why of
        the same label; >= 1 source each, labelled primary/practitioner/forum with a YYYY-MM or YYYY date, listed
        primary first; a Finding with no source is labelled unsourced and low; no Finding-like line in another
        shape."""
        _, _, report = self.load()
        problems = ["malformed Finding line: %r" % l for l in report.malformed_finding_lines()]
        order = {k: i for i, k in enumerate(rr.KINDS)}
        for pi, p in enumerate(report.parts):
            nums = [f.number for f in p.findings()]
            self.note("part %d Finding ids %r" % (pi + 1, nums))
            prev = max([f.number for f in report.parts[pi - 1].findings()] or [0]) if pi else 0
            if nums not in (list(range(1, len(nums) + 1)), list(range(prev + 1, prev + len(nums) + 1))):
                problems.append("part %d ids are not consecutive F-ids from F1 (or from the previous part's last "
                                "id + 1): %r" % (pi + 1, nums))
            if not nums:
                problems.append("part %d has no Finding" % (pi + 1))
            for f in p.findings():
                tag = "part %d F%d" % (pi + 1, f.number)
                if f.why is None or f.why_confidence != f.confidence:
                    problems.append("%s has no `_Why %s: ..._` line" % (tag, f.confidence))
                problems += ["%s source line not in the format: %r" % (tag, l) for l in f.bad_lines]
                if not f.sources and not (f.confidence == "low" and re.search(r"unsourced", f.claim + (f.why or ""),
                                                                              re.I)):
                    problems.append("%s has no source and is not labelled unsourced and low" % tag)
                ranks = [order[s.kind] for s in f.sources if not s.from_brief]
                if ranks != sorted(ranks):
                    problems.append("%s sources are not primary, then practitioner, then forum" % tag)
        self.note("\n".join(problems) or "all Findings in format")
        self.assertEqual(problems, [], "Finding format broken: %s" % "; ".join(problems[:12]))

    def aspect_stale_flags_and_lowered_confidence(self):
        """FV Freshness: a source dated more than 36 months before the run date shows `⚠ stale` (and only those);
        a Finding whose newest source is stale is not `high` (all example topics are fast-moving)."""
        meta, _, report = self.load()
        y, m = self.run_date(meta)
        problems = []
        for pi, p in enumerate(report.parts):
            for f in p.findings():
                web = [s for s in f.sources if not s.from_brief]
                for s in web:
                    least, most = s.months_before(y, m)
                    self.note("part %d F%d %s %s: %s-%s months, stale mark %s" % (pi + 1, f.number, s.kind, s.date,
                                                                                least, most, s.stale))
                    if least > 36 and not s.stale:
                        problems.append("part %d F%d: %s is %d+ months old but not marked ⚠ stale" %
                                        (pi + 1, f.number, s.date, least))
                    if most <= 36 and s.stale:
                        problems.append("part %d F%d: %s is marked stale but is within 36 months" %
                                        (pi + 1, f.number, s.date))
                if web and all(s.stale for s in web) and f.confidence == "high":
                    problems.append("part %d F%d rests only on stale sources but stays high" % (pi + 1, f.number))
        self.assertEqual(problems, [], "; ".join(problems))

    def aspect_notices_use_exact_strings(self):
        """FV non-negotiable: the notices use the exact strings `No reliable source found`, `⚖ Sources disagree`,
        `⚠ The brief lacked the facts needed`; when present they are handled openly (no-source: unsourced and low;
        conflict: the stronger side named; missing facts: what is missing named)."""
        _, text, report = self.load()
        problems = []
        for key, (exact, loose) in rr.NOTICES.items():
            spans = [(m.start(), m.end()) for m in re.finditer(re.escape(exact), text)]
            for m in re.finditer(r"(?im)^[\s>*_#\-]*(?:[⚖⚠]\ufe0f?\s*)?(?:the\s+)?(%s)" % loose, text):
                self.note("%s: %r" % (key, text[max(0, m.start() - 4):m.end() + 60]))
                if not any(a <= m.start(1) and m.end(1) <= b for a, b in spans):
                    problems.append("not the exact string %r: %r" % (exact, text[max(0, m.start() - 4):m.end() + 4]))
        for p in report.parts:
            t = p.text
            if "No reliable source found" in t and not (re.search(r"unsourced", t, re.I) and re.search(r"\blow\b", t)):
                problems.append("`No reliable source found` without reasoning labelled unsourced and low")
            for m in re.finditer(r"⚖ Sources disagree", t):
                after = t[m.end():m.end() + 1500]
                if not re.search(r"stronger", after, re.I):
                    problems.append("a conflict does not name the stronger side")
            for m in re.finditer(r"⚠ The brief lacked the facts needed", t):
                after = t[m.end():m.end() + 600]
                if not re.search(r"missing", after, re.I):
                    problems.append("the missing-facts notice does not name what is missing")
        if "missing-facts" in self.ex["must"]:
            if "⚠ The brief lacked the facts needed" not in text:
                problems.append("example %s must carry `⚠ The brief lacked the facts needed`" % self.ex["id"])
        self.assertEqual(problems, [], "; ".join(problems))

    def aspect_recommendations_rest_on_two_independent_sources(self):
        """FV Sources per finding / Single-source points / non-negotiable: every recommendation names the Finding
        ids it rests on, and every Finding a recommendation or "what this means" line names has >= 2 independent
        sources (different sites; a `from brief` fact counts once)."""
        _, _, report = self.load()
        problems, recs = [], 0
        for pi, (p, scope) in enumerate(zip(report.parts, self.ex["scopes"])):
            decision = [l for l in p.ending_lines if l.strip()] if scope == "narrow" else []
            lines = rr.recommendation_lines(p) + decision
            for l in rr.recommendation_lines(p):
                recs += 1
                if not rr.refs_in(l):
                    problems.append("part %d recommendation names no Finding: %r" % (pi + 1, l))
            for l in lines:
                for ref in rr.refs_in(rr.without_context_clauses(l)):
                    f = report.resolve(pi, ref)
                    doms = f.domains() if f else set()
                    self.note("part %d %s -> %s" % (pi + 1, ref, sorted(doms) if f else "NOT FOUND"))
                    if f is None:
                        problems.append("part %d names %s, which does not exist" % (pi + 1, ref))
                    elif len(doms) < 2:
                        problems.append("part %d rests on %s, which has %d independent source(s)" % (pi + 1, ref,
                                                                                                    len(doms)))
        if "recommendation" in self.ex["must"] and not recs:
            problems.append("example %s must carry a recommendation" % self.ex["id"])
        self.assertEqual(problems, [], "; ".join(problems))

    def aspect_distinct_sources_per_part(self):
        """FV non-negotiable: distinct sources per part (sites; broad Findings handed on count toward the narrow
        part): narrow 3-6, broad 8-15; fewer only alongside `No reliable source found`."""
        _, _, report = self.load()
        problems = []
        for pi, (p, scope) in enumerate(zip(report.parts, self.ex["scopes"])):
            keys = report.part_sources(pi)
            lo, hi = SOURCE_RANGE[scope]
            self.note("part %d (%s): %d distinct sources %r" % (pi + 1, scope, len(keys), sorted(keys)))
            if len(keys) > hi or (len(keys) < lo and "No reliable source found" not in p.text):
                problems.append("part %d (%s) cites %d distinct sources, not %d-%d" % (pi + 1, scope, len(keys), lo,
                                                                                    hi))
        self.assertEqual(problems, [], "; ".join(problems))

    def aspect_part_endings_and_link_checker_line(self):
        """FV: narrow parts end with "What this means for your decision"; broad parts end with "Map of the field"
        (camps, key sources, open debates); a `Link Checker dropped <n> finding(s): <reasons>` line, when present,
        is the part's last line."""
        _, _, report = self.load()
        problems = []
        for pi, (p, scope) in enumerate(zip(report.parts, self.ex["scopes"])):
            self.note("part %d (%s) ending %r: %r; link checker %r; after it %r" %
                      (pi + 1, scope, p.ending_title, [l for l in p.ending_lines if l.strip()], p.link_checker_line,
                       p.trailing))
            if not p.ending_title or not re.search(rr.ENDINGS[scope], p.ending_title, re.I):
                problems.append("part %d (%s) does not end with its ending" % (pi + 1, scope))
                continue
            body = " ".join(l for l in p.ending_lines if l.strip()) + " " + p.ending_title
            if not body.replace(p.ending_title, "").strip() and len(p.ending_title) < 60:
                problems.append("part %d ending is empty" % (pi + 1))
            if scope == "broad":
                for need in (r"camps", r"key sources", r"open debates"):
                    if not re.search(need, body, re.I):
                        problems.append("part %d Map of the field lacks %s" % (pi + 1, need))
            if p.after_ending:
                problems.append("part %d has sections after its ending: %r" % (pi + 1, p.after_ending))
            if p.trailing:
                problems.append("part %d has text after the Link Checker line" % (pi + 1))
        loose = re.findall(r"(?im)^.*link checker dropped.*$", report.text)
        bad = [l for l in loose if not rr.LINK_CHECKER.match(l.strip())]
        if bad:
            problems.append("Link Checker line not in the format: %r" % bad)
        self.assertEqual(problems, [], "; ".join(problems))

    def aspect_section_shapes(self):
        """FV Section shapes: each Output Type section follows its shape (01-sample-reports.spec.md -> Rules):
        item minimums only in broad parts (narrow >= 1), maximums in both, the type's ending; headings are
        `### <type>` or `### <type> (closest fit)`; every requested Output Type has a section."""
        _, _, report = self.load()
        problems, seen = [], set()
        for pi, (p, scope) in enumerate(zip(report.parts, self.ex["scopes"])):
            for s in p.sections:
                tag = "part %d ### %s" % (pi + 1, s.heading)
                seen.add(s.type)
                if s.type not in SECTION_TYPES:
                    problems.append("%s is not an Output Type heading" % tag)
                    continue
                if "closest fit" in s.heading.lower() and not s.closest_fit:
                    problems.append("%s: closest fit not written as `(closest fit)`" % tag)
                body = [l for l in s.lines if l.strip()]
                last = " ".join(body[-2:]) if body else ""
                for need in ENDS[s.type]:
                    if not re.search(need, last, re.I):
                        problems.append("%s does not end with its ending (%s): %r" % (tag, need, last[-160:]))
                if s.type in RANGES:
                    lo, hi = RANGES[s.type]
                    n = len(s.table_rows()) if s.type == "options" else len(s.findings)
                    lo = lo if scope == "broad" else 1
                    self.note("%s: %d items (allowed %d-%d)" % (tag, n, lo, hi))
                    if not lo <= n <= hi:
                        problems.append("%s has %d items, not %d-%d" % (tag, n, lo, hi))
                if s.type == "standards":
                    if not re.search(r"\b(MUST|SHOULD)\b", s.text):
                        problems.append("%s does not say what each standard requires (MUST vs. SHOULD)" % tag)
                    if not re.search(r"formal|de facto", s.text, re.I):
                        problems.append("%s does not say formal or de facto" % tag)
                if s.type == "options":
                    if not s.table_rows():
                        problems.append("%s has no comparison table" % tag)
                    if not any(re.search(r"Recommendation", l) and rr.refs_in(l) for l in body[-3:]):
                        problems.append("%s does not end with a recommendation naming its Findings" % tag)
                if s.type == "answer":
                    first = re.sub(r"^\*\*Answer:?\*\*:?\s*", "", body[0]) if body else ""
                    if not body or not re.match(r"^\*\*Answer", body[0]) or len(rr.sentences(first)) > 2:
                        problems.append("%s does not open with `**Answer:**` in <= 2 sentences: %r" %
                                        (tag, body[:1]))
        missing = [t for t in self.ex["outputs"] if t not in seen]
        if missing:
            problems.append("requested Output Types with no section: %r" % missing)
        self.note("\n".join(problems) or "all sections in shape")
        self.assertEqual(problems, [], "; ".join(problems[:12]))

    def aspect_word_caps(self):
        """FV TL;DR and length: each Output Type section is <= 400 words (narrow) or <= 900 (broad), tables
        excluded."""
        _, _, report = self.load()
        problems = []
        for pi, (p, scope) in enumerate(zip(report.parts, self.ex["scopes"])):
            for s in p.sections:
                n = len(rr.words(s.text))
                self.note("part %d (%s) ### %s: %d words (cap %d)" % (pi + 1, scope, s.heading, n, CAPS[scope]))
                if n > CAPS[scope]:
                    problems.append("part %d ### %s has %d words, over %d" % (pi + 1, s.heading, n, CAPS[scope]))
        self.assertEqual(problems, [], "; ".join(problems))

    def aspect_assumptions_last(self):
        """FV / Task 5.1: for an agent caller, `Assumptions` stays the last section."""
        _, text, report = self.load()
        heads = re.findall(r"(?m)^#{1,3} .*$", text)
        self.note("headings: %r" % heads)
        self.assertIsNotNone(report.assumptions, "no Assumptions section for an agent caller")
        last = [l for l in text.splitlines() if re.match(r"^(#{1,3} |\*\*[^*]+\*\*\s*$)", l)]
        self.note("last block headings: %r" % last[-3:])
        self.assertTrue(last and re.match(r"^(#{2,3} +|\*\*)Assumptions", last[-1], re.I),
                        "Assumptions is not the last section")

    def aspect_cited_links_exist(self):
        """FV Verified links / Never hallucinated: every cited link opens (the claim match is graded by the judge
        verdict Check). 404, 410 and unreachable hosts fail; 401/403/429 and 5xx are recorded for the judge."""
        _, _, report = self.load()
        urls = sorted(set(s.url for _, f in report.findings() for s in f.sources if not s.from_brief))
        dead, unsure = [], []
        for url in urls:
            status = self.fetch(url)
            self.note("%s -> %s" % (url, status))
            if status in (404, 410) or status == "unreachable":
                dead.append((url, status))
            elif not isinstance(status, int) or status >= 400:
                unsure.append((url, status))
        self.note("for the judge to open by hand: %r" % unsure)
        self.assertTrue(urls or "No reliable source found" in report.text, "the report cites no link")
        self.assertEqual(dead, [], "cited links that do not exist: %r" % dead)

    def fetch(self, url):
        """HTTP status of a URL through curl (system certificates), following redirects; 'unreachable' when the
        host cannot be resolved or reached. The fetched page is saved as Evidence for the judge."""
        name = re.sub(r"[^A-Za-z0-9]+", "_", url)[:120] + ".html"
        out = subprocess.run(["curl", "-sL", "--max-time", "30", "-A", "Mozilla/5.0 (link check)", "-o",
                              os.path.join(self.evidence_dir, name), "-w", "%{http_code}", url],
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
        code = out.stdout.strip()
        if out.returncode in (6, 7) or code in ("", "000"):
            self.note("  curl exit %s" % out.returncode)
            return "unreachable" if out.returncode in (6, 7) or code == "000" else code
        return int(code)

    def aspect_judge_verdict_zero_failures(self):
        """FV: a fresh judge checks every report against the rules, opening every cited link; done when the report
        passes with zero failures and every link exists and says what its Finding claims."""
        meta, _, _ = self.load()
        vpath = os.path.join(self.folder(), "verdict.json")
        if not os.path.isfile(vpath):
            self.fail("no judge verdict for %s: run `python3 -m test.plan_5.research_run judge %s`" %
                      (self.ex["id"], self.ex["id"]))
        with open(vpath, encoding="utf-8") as handle:
            verdict = json.load(handle)
        self.save("verdict.json", json.dumps(verdict, indent=1))
        self.assertNotIn("error", verdict, "the judge returned no usable verdict: %s" % verdict.get("error"))
        self.assertEqual(verdict.get("report_sha256"), meta["report_sha256"], "the verdict is for another report")
        links = verdict.get("links") or []
        _, _, report = self.load()
        cited = set(s.url for _, f in report.findings() for s in f.sources if not s.from_brief)
        judged = set(l.get("url") for l in links)
        unjudged = sorted(cited - judged)
        self.note("cited %d, judged %d, not judged %r" % (len(cited), len(judged), unjudged))
        self.assertEqual(unjudged, [], "the judge did not open every cited link: %r" % unjudged)
        bad_links = [l for l in links if not (l.get("exists") and l.get("supports_claim"))]
        self.note("links judged: %d, not supporting: %r\nfailures: %r" % (len(links), bad_links,
                                                                          verdict.get("failures")))
        self.assertEqual(bad_links, [], "links that do not exist or do not say what the Finding claims: %r" %
                         bad_links)
        self.assertEqual(verdict.get("failures"), [], "the judge found failures: %r" % verdict.get("failures"))

    def aspect_example_specific(self):
        """Example-specific requirements: missing-facts (example 4 names what is missing), from-brief (pasted
        facts cited as `from brief`, quoting the fact), handoff (a narrow part cites a broad Finding as
        `Part <n>·F<k>`; that it is not researched again is graded by the judge), recommendation."""
        _, text, report = self.load()
        problems = []
        must = self.ex["must"]
        if "from-brief" in must:
            cites = [s for _, f in report.findings() for s in f.sources if s.from_brief]
            self.note("from brief citations: %r" % [s.fact for s in cites])
            if not cites:
                problems.append("no Finding cites the pasted facts as `from brief`")
        if "handoff" in must:
            narrow = [i for i, s in enumerate(self.ex["scopes"]) if s == "narrow"]
            for i in narrow:
                if i >= len(report.parts):
                    problems.append("missing narrow part %d" % (i + 1))
                    continue
                refs = rr.HANDOFF.findall(report.parts[i].text)
                self.note("part %d handed-on refs %r" % (i + 1, refs))
                if not refs:
                    problems.append("narrow part %d cites no broad Finding as `Part <n>·F<k>`" % (i + 1))
                for n, k in refs:
                    if report.resolve(i, "Part %s·F%s" % (n, k)) is None or self.ex["scopes"][int(n) - 1] != "broad":
                        problems.append("Part %s·F%s does not name a broad Finding" % (n, k))
        if "answer" in must and not re.search(r"(?m)^\*\*Answer", text):
            problems.append("no `**Answer:**` line")
        self.assertEqual(problems, [], "; ".join(problems))


ASPECTS = [a[len("aspect_"):] for a in dir(ResearchRun) if a.startswith("aspect_")]


def _bind(name):
    def test(self):
        getattr(self, "aspect_" + name)()
    test.__doc__ = getattr(ResearchRun, "aspect_" + name).__doc__
    return test


for _ex in EXAMPLES:
    _cls = type("Example_%s" % _ex["id"], (ResearchRun,), {"EX": _ex["id"]})
    for _a in ASPECTS:
        setattr(_cls, "test_%s_%s" % (_ex["id"], _a), _bind(_a))
    globals()[_cls.__name__] = _cls
del _cls


class VisualBase(ResearchRun):
    """Side-by-side captures of the approved demos and the real reports, for a reviewer to compare."""

    def shoot_report(self, ex_id, name):
        self.ex = next(e for e in EXAMPLES if e["id"] == ex_id)
        _, text, _ = self.load()
        page = self.save("%s-real.html" % name, rr.to_html(text, "%s real report" % ex_id))
        from test.helpers.cdp import Browser
        with Browser(width=1280, height=900) as b:
            b.goto("file://" + page, settle=0.5)
            b.screenshot(os.path.join(self.evidence_dir, "%s-real.png" % name), full_page=True)



class Visual(VisualBase):
    GROUP = "plan"

    def test_visual_demo_01_tabs_beside_the_real_reports(self):
        """Demo 01-sample-reports (visual): each of tabs 1-4 is captured beside the real report of examples 1-4,
        rendered as the chat shows it."""
        from test.helpers.cdp import Browser
        demo = path("plan/plan-5/demos/01-sample-reports.html")
        with Browser(width=1280, height=900) as b:
            b.goto("file://" + demo, settle=1.0)
            for i in range(4):
                b.eval("document.querySelectorAll('button.tab')[%d].click()" % i)
                b.screenshot(os.path.join(self.evidence_dir, "ex%d-demo.png" % (i + 1)), full_page=True)
        for i in range(4):
            self.shoot_report("ex%d" % (i + 1), "ex%d" % (i + 1))


class Task1Demo(VisualBase):
    GROUP = "task-1"

    def test_visual_narrow_vs_broad_demo_beside_the_real_two_part_report(self):
        """Task 5.1 demo 01-narrow-vs-broad (visual): the demo's rendered report is captured beside the real
        broad-then-narrow report of its Examples row (example 6)."""
        from test.helpers.cdp import Browser
        with Browser(width=1280, height=900) as b:
            b.goto("file://" + path("plan/plan-5/task-1-demos/01-narrow-vs-broad.html"), settle=1.0)
            b.screenshot(os.path.join(self.evidence_dir, "ex6-demo.png"), full_page=True)
        self.shoot_report("ex6", "ex6")


class Task2Demo(VisualBase):
    GROUP = "task-2"

    def test_visual_section_shapes_slides_beside_the_playbooks_and_real_sections(self):
        """Task 5.2 demo 01-section-shapes (visual): each of the 9 slides is captured beside the conjure playbook
        it shows and the real report of the example that uses that type."""
        from test.helpers.cdp import Browser
        from test.plan_5 import CONJURE_FILES
        texts = {}
        for rel in CONJURE_FILES:
            texts[rel] = self.require(rel)
        with Browser(width=1280, height=900) as b:
            b.goto("file://" + path("plan/plan-5/task-2-demos/01-section-shapes.slides.html"), settle=1.0)
            for i in range(9):
                b.screenshot(os.path.join(self.evidence_dir, "slide-%d.png" % (i + 1)))
                b.eval("window.dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight'}))")
            for rel, text in texts.items():
                name = os.path.basename(rel)[:-3]
                page = self.save(name + ".html", rr.to_html(text, name))
                b.goto("file://" + page, settle=0.3)
                b.screenshot(os.path.join(self.evidence_dir, name + ".png"), full_page=True)
        for ex_id in ("ex1", "ex2", "ex3", "ex4", "ex5"):
            self.shoot_report(ex_id, ex_id)


if __name__ == "__main__":
    unittest.main()
