"""Task 2.4: rewire cross-plan (plan/plan-2/task-4.md, task-4-demos/01-cross-plan-text.spec.md).

cross-plan is a skill file: its observable surface is the instruction text an agent follows.
"""
import os
import re
import unittest

from test.helpers.base import Check, added_lines, baseline, missing_in_order, path, section, run_scoped
from test.plan_28 import REPLACED as PLAN_28_REPLACED, other_specs as plan_28_specs

FILE = "skills/cross-plan/SKILL.md"
PRINCIPLES_LINE = re.compile(r"^\s*(\*\*Principles:\*\*|\*\*Principles\*\*:|Principles:)\s*(.*)$")
STEP_HEADING = re.compile(r"^(##|###)\s+(\d)(?:\.(\d))?\.?\s")


def steps(text):
    """[(step id, heading line, body up to the next heading)] for every '## n.' and '### n.n' in sections 0-6."""
    lines = text.splitlines()
    found = []
    for i, line in enumerate(lines):
        m = STEP_HEADING.match(line)
        if m and 0 <= int(m.group(2)) <= 6:
            sid = m.group(2) if m.group(3) is None else "%s.%s" % (m.group(2), m.group(3))
            body = []
            for nxt in lines[i + 1:]:
                if re.match(r"^#{1,6}\s", nxt):
                    break
                body.append(nxt)
            found.append((sid, line, body))
    return found


def named(line):
    return re.findall(r"principle-[a-z0-9-]+[a-z0-9]", line)


def step_principles(text):
    out = {}
    for sid, _, body in steps(text):
        out[sid] = [l for l in body if PRINCIPLES_LINE.match(l)]
    return out


def bullets(block):
    """Top-level bullets only (indented sub-points belong to their bullet)."""
    return [l for l in block.splitlines() if re.match(r"^[*-]\s", l)]


def step_ids(text, all_ids=()):
    """Step ids named in a text: '1', '1.2', ranges such as '1.1-1.4', and 'every step', 'sections 0-6',
    'section 3' expanded against all_ids."""
    ids = set()
    if re.search(r"\b(every|all|each) steps?\b", text, re.I):
        ids |= set(all_ids)
    for a, b in re.findall(r"\bsections?\s+(\d)\s*(?:–|-|to)\s*(\d)\b", text):
        ids |= {s for s in all_ids if int(a) <= int(s.split(".")[0]) <= int(b)}
    for a in re.findall(r"\bsection\s+(\d)\b(?!\s*(?:–|-|to)\s*\d)", text):
        ids |= {s for s in all_ids if s.split(".")[0] == a}
    for a, b, c, d in re.findall(r"(\d)\.(\d)\s*(?:–|-|to)\s*(\d)\.(\d)", text):
        if a == c:
            ids |= {"%s.%d" % (a, n) for n in range(int(b), int(d) + 1)}
    for major, minor in re.findall(r"(?<![\d.])(\d)(?:\.(\d))?(?!\.?\d)", text):
        ids.add(major if not minor else "%s.%s" % (major, minor))
    return ids



def machinery(line):
    """True when a clause of the line asks for a to-do list, checklist or hook (a clause that negates
    the keyword itself, such as "no hook" or "without a to-do tool", does not count)."""
    for clause in re.split(r"[.;:,!?]", line):
        if re.search(r"to-?do|check-?list|\bhooks?\b", clause, re.I) and not re.search(
                r"(\b(no|not|never|without)\b|n[’']t\b)[^.;:,]*?(to-?do|check-?list|\bhooks?\b)", clause, re.I):
            return True
    return False

class CrossPlan(Check):
    GROUP = "task-4"

    def test_every_step_in_sections_0_to_6_has_a_principles_line(self):
        text = self.require(FILE)
        table = step_principles(text)
        for sid, lines in table.items():
            self.note("%-4s %s" % (sid, lines or "NO Principles: line"))
        lacking = [sid for sid, lines in table.items() if len(lines) != 1]
        self.assertEqual(len(table), 27, "expected the 27 step headings of sections 0-6 (plan 28 adds 3.0), found %d" % len(table))
        self.assertEqual(lacking, [], "steps without exactly one Principles: line: %s" % lacking)

    def test_every_named_principle_has_a_skill_file(self):
        text = self.require(FILE)
        names = sorted({n for lines in step_principles(text).values() for l in lines for n in named(l)})
        self.note("principles named in steps: %s" % names)
        self.assertTrue(names, "no step names a principle")
        missing = []
        for name in names:
            full = path("skills/%s/SKILL.md" % name)
            ok = os.path.isfile(full) and open(full, encoding="utf-8").read().strip()
            self.note("%s: %s" % (name, "ok" if ok else "MISSING or empty"))
            if not ok:
                missing.append(name)
        self.assertEqual(missing, [], "named principles with no readable SKILL.md: %s" % missing)

    def test_principles_end_section_lists_every_named_principle_with_its_steps(self):
        text = self.require(FILE)
        end = section(text, r"^Principles$", level=2)
        self.assertIsNotNone(end, "%s has no '## Principles' section" % FILE)
        self.note("## Principles:\n" + end)
        last_step = max(i for i, l in enumerate(text.splitlines()) if STEP_HEADING.match(l))
        end_at = text.splitlines().index("## Principles")
        self.assertGreater(end_at, last_step, "## Principles must come after section 6")
        self.assertIn("Read the leaf skill in full whenever you apply one.", end, "not in cross-execute's format")
        entries = {}
        for b in bullets(end):
            m = re.match(r"^\s*\*\s+\*\*`(principle-[a-z0-9-]+)`\*\*:\s+(.+)$", b)
            self.assertIsNotNone(m, "bullet not in cross-execute's '* **`principle-x`**: ...' format: %r" % b)
            entries[m.group(1)] = m.group(2)
        uses = {}
        for sid, lines in step_principles(text).items():
            for l in lines:
                for n in named(l):
                    uses.setdefault(n, []).append(sid)
        self.note("named in steps: %r" % uses)
        self.assertEqual(sorted(entries), sorted(uses), "## Principles must list exactly the principles named in steps")
        for name, sids in uses.items():
            listed = step_ids(entries[name], [sid for sid, _, _ in steps(text)])
            self.note("%s lists steps %s; named in %s" % (name, sorted(listed), sids))
            for sid in sids:
                self.assertIn(sid, listed, "the %s entry does not name step %s" % (name, sid))

    def test_non_negotiables_gain_exactly_three_bullets(self):
        text = self.require(FILE)
        old = bullets(section(baseline("2", FILE), r"^Non-Negotiables$"))
        new = bullets(section(text, r"^Non-Negotiables$") or "")
        extra = [b for b in new if b not in old and not b.startswith("* **Running a skill.**")]
        self.note("new Non-Negotiables:\n" + "\n".join(extra))
        self.assertEqual(missing_in_order(old, new), [], "an existing Non-Negotiable was changed or removed")
        self.assertEqual(len(extra), 3, "Non-Negotiables must gain exactly three bullets, gained %d" % len(extra))
        joined = "\n".join(extra)
        self.assertContainsAll(joined, [r"📖 Applying principle-<name>", r"\bread\b"], "the read-and-announce bullet")
        self.assertContainsAll(joined, [r"table", r"\bpoint", r"\bask"], "the extraction-table bullet")
        self.assertContainsAll(joined, [r"principle-clarify-first", r"principle-prefer-visual-explanation",
                                        r"explain", r"elaborate", r"options"], "the explain/elaborate bullet")

    def test_step_0_opens_the_plan_view_once_with_show_plan(self):
        text = self.require(FILE)
        setup = section(text, r"^0\. Setup", level=2) or ""
        self.note(setup)
        self.assertContainsAll(setup, [r"python3 [^\n]*tools/show-plan <id>", r"once per plan", r"never open [^\n]*own tab"],
                               "step 0")

    def test_step_1_1_extracts_multi_point_messages_into_context(self):
        text = self.require(FILE)
        step = section(text, r"^1\.1\.", level=3) or ""
        self.note(step)
        self.assertContainsAll(step, [r"table", r"\bpoint", r"Context", r"- \[tag\] text"], "step 1.1")

    def test_step_1_2_shows_a_demo_menu(self):
        text = self.require(FILE)
        step = section(text, r"^1\.2\.", level=3) or ""
        self.note(step)
        self.assertContainsAll(step, [r"good, clearly different demo ideas, 1 to 4", r"playbook", r"which it will start with",
                                      r"which other"], "step 1.2")

    def test_step_1_3_loops_until_an_explicit_enough(self):
        text = self.require(FILE)
        step = section(text, r"^1\.3\.", level=3) or ""
        self.note(step)
        self.assertContainsAll(step, [r"good new demo ideas, 1 to 4", r"I have no other demo that would show you something new",
                                      r"another, or enough", r"explicit", r"enough"], "step 1.3")
        both = (section(text, r"^1\.2\.", level=3) or "") + "\n" + step
        self.assertContainsAll(both, [r"1 to 4", r"which it will start with", r"another, or enough"],
                               "steps 1.2 and 1.3 (spec example row 'Step 1.2 text')")

    def test_accepted_as_given_items_are_marked_yellow_in_the_plan(self):
        """Plan rule: an "ok" answer is marked 🟡 in the read-back and the plan."""
        text = self.require(FILE)
        lines = [l for l in text.splitlines() if "🟡" in l and re.search(r"\bplan\b", l, re.I)
                 and re.search(r"(accepted as given|\bok\b|good enough)", l, re.I)]
        self.note("lines putting 🟡 into the plan: %r" % lines)
        self.assertTrue(lines, "cross-plan never says to mark accepted-as-given answers 🟡 in the plan")

    def test_sketch_files_are_never_in_final_verification(self):
        text = self.require(FILE)
        lines = [l for l in text.splitlines() if "sketch-<nn>-<slug>.html" in l]
        self.note("lines naming sketch files: %r" % lines)
        self.assertTrue(any(re.search(r"\b(never|not)\b", l, re.I) and re.search(r"final verification", l, re.I)
                            for l in lines), "no line says sketch-<nn>-<slug>.html files stay out of Final Verification")

    def test_templates_have_a_context_section_with_its_note(self):
        for rel in ("skills/cross-plan/templates/plan.md", "skills/cross-plan/templates/sub-plan.md"):
            text = self.require(rel)
            ctx = section(text, r"^Context\s*$", level=2)
            self.note("%s ## Context:\n%s" % (rel, ctx))
            self.assertIsNotNone(ctx, "%s has no ## Context" % rel)
            self.assertContainsAll(ctx, [r"- \[tag\] text", r"one[ -](tagged )?line", r"tag", r"affect", r"scratch[ -]?pad"],
                                   "%s ## Context note" % rel)

    @run_scoped
    def test_guard_step_numbering_kept_and_lines_only_added(self):
        """Guard: step numbering 0-6 unchanged; in SKILL.md lines are only added (plan Permissions). Altered for
        plan 28 (plan/plan-28.md What Changes From Before): its new step 3.0 and the lines it replaces are allowed."""
        old = baseline("2", FILE).splitlines()
        new = self.require(FILE).splitlines()
        old_steps = [l for l in old if STEP_HEADING.match(l)]
        new_steps = [l for l in new if STEP_HEADING.match(l) and l != "### 3.0. Design First?"]
        self.note("old step headings: %d, new: %d" % (len(old_steps), len(new_steps)))
        self.assertEqual(new_steps, old_steps, "a step heading was added, removed, renamed or renumbered")
        missing = [l for l in missing_in_order(old, new) if not any(l.startswith(r) for r in PLAN_28_REPLACED[FILE])]
        self.note("existing lines missing or reordered: %r" % missing)
        self.assertEqual(missing, [], "existing lines of %s were deleted or reworded" % FILE)

    @run_scoped
    def test_guard_no_todo_checklist_or_hook_text_added(self):
        """Guard: no to-do, checklist or hook text is added; step 0.0 stays as is."""
        offenders = []
        for rel in (FILE, "skills/cross-plan/templates/plan.md", "skills/cross-plan/templates/sub-plan.md"):
            extra = added_lines(baseline("2", rel).splitlines(), self.require(rel).splitlines())
            hits = [l for l in extra if machinery(l)]
            self.note("%s: %d added lines, offending: %r" % (rel, len(extra), hits))
            offenders += hits
        step00 = "0. **Copy steps 0–6 of this skill into the to-do list tool** before doing anything else, and keep it updated as you go."
        self.assertIn(step00, self.require(FILE).splitlines(), "step 0.0 was changed")
        self.assertEqual(offenders, [], "to-do / checklist / hook text was added")

    @run_scoped
    def test_guard_section_4_gains_only_principles_lines(self):
        """Guard: section 4's breakdown logic is unchanged; only Principles: lines are added. Altered for plan 28
        (plan/plan-28.md What Changes From Before): the lines its Sub-plans' Other Specs add or replace are allowed."""
        old = (section(baseline("2", FILE), r"^4\. Create The Roadmap", level=2) or "").splitlines()
        new = (section(self.require(FILE), r"^4\. Create The Roadmap", level=2) or "").splitlines()
        plan_28 = {l for task in (3, 4) for p in plan_28_specs(task) for l in p.text.splitlines()}
        missing = [l for l in missing_in_order(old, new) if not any(l.startswith(r) for r in PLAN_28_REPLACED[FILE])]
        extra = [l for l in added_lines(old, new) if l.strip() and not PRINCIPLES_LINE.match(l) and l not in plan_28]
        self.note("section 4: missing %r, added non-Principles lines %r" % (missing, extra))
        self.assertEqual(missing, [], "section 4 lost or changed lines")
        self.assertEqual(extra, [], "section 4 gained lines other than Principles: lines")


if __name__ == "__main__":
    unittest.main()
