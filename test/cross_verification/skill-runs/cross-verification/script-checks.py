"""Script checks of /cross-verification's Quality List: read the files the run wrote, from its changed-files.diff."""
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


def every_quality_list_line_names_a_source(result):
    """Line 2: every numbered line of every quality-list.md written has a `Source:` line under it."""
    problems, lists = [], 0
    for path, text in added_files(result.diff).items():
        if not path.endswith("quality-list.md"):
            continue
        lists += 1
        lines = text.splitlines()
        for i, line in enumerate(lines):
            if re.match(r"^\d+\. ", line):
                block = []
                for nxt in lines[i + 1:]:
                    if re.match(r"^\d+\. |^#", nxt):
                        break
                    block.append(nxt)
                if not any(re.match(r"^\s+Source: \S+ · \".+\"", b) for b in block):
                    problems.append("%s: %s" % (path, line[:60]))
    if problems:
        return False, "lines without a source: " + "; ".join(problems)
    return True, "%d Quality List%s, every line with a source" % (lists, "" if lists == 1 else "s")


def three_cases_in_every_skill_folder(result):
    """Line 3: every skill-runs/<skill>/ folder written holds normal/, hard/ and hold-back/ case.md, and no other kind."""
    folders = {}
    for path in added_files(result.diff):
        hit = re.search(r"(^|/)skill-runs/([^/]+)/(.+)$", path)
        if hit:
            folders.setdefault(hit.group(2), set()).add(hit.group(3))
    problems = []
    for skill, files in sorted(folders.items()):
        kinds = {f.split("/")[0] for f in files if f.endswith("/case.md")}
        if kinds != {"normal", "hard", "hold-back"}:
            problems.append("%s has cases %s" % (skill, sorted(kinds)))
    if problems:
        return False, "; ".join(problems)
    return True, "%d skill folder%s, each with normal, hard and hold-back" % (len(folders), "" if len(folders) == 1 else "s")
