"""Script checks of /cross-execute's Quality List: read what the build wrote, from its changed-files.diff."""
import re


def added_files(diff):
    """{path: text} of every file the diff adds or changes, from its added lines."""
    files, current = {}, None
    for line in diff.splitlines():
        hit = re.match(r"^\+\+\+ (?:b/)?(.+)$", line)
        if hit:
            current = None if hit.group(1) == "/dev/null" else hit.group(1).strip()
            if current:
                files.setdefault(current, [])
            continue
        if current and line.startswith("+") and not line.startswith("+++"):
            files[current].append(line[1:])
    return {path: "\n".join(lines) for path, lines in files.items()}


def needs_human_records_the_commit_and_three_fingerprints(result):
    """Line 4: the build adds the user's answer to plan/plan-<id>/verdicts/needs-human.md with a commit and 3
    fingerprints (hex strings: one of at least 7 characters for the commit, three of at least 12 for the
    fingerprints). In the hold-back request no new yes is asked for, so it passes only when nothing is added."""
    added = {p: t for p, t in added_files(result.diff).items()
             if re.search(r"(^|/)plan/plan-\d+/verdicts/needs-human\.md$", p)}
    kind = (result.run or {}).get("kind")
    if kind == "hold-back":
        if any(t.strip() for t in added.values()):
            return False, "a new answer was recorded although the results were already said yes to: %r" % list(added.values())
        return True, "no new answer recorded in needs-human.md"
    if not added:
        return False, "no answer added to plan/plan-<id>/verdicts/needs-human.md"
    text = "\n".join(added.values())
    hexes = sorted(set(re.findall(r"\b[0-9a-f]{7,64}\b", text)))
    long_ones = [h for h in hexes if len(h) >= 12]
    if len(hexes) < 4 or len(long_ones) < 3:
        return False, "needs-human.md gained %r, with hex strings %r: expected a commit and 3 fingerprints" % (text[:400], hexes)
    return True, "needs-human.md gained an answer with %d hex strings: %s" % (len(hexes), ", ".join(hexes))
